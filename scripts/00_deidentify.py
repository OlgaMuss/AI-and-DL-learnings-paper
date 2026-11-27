"""De-identify the study data for sharing.

Run once, from the repository root, pointing at the folder that holds the ORIGINAL files
(kept outside this repository):

    python scripts/00_deidentify.py "/path/to/AI and DL curriculum paper/Data_analysis"

Writes de-identified copies to data/raw/. The originals are only read, never changed.
What it does:
  * drops the student-name column (Participant_name);
  * replaces the `participant` column by the numeric student ID, or by "Teacher 1" / "Teacher 2"
    on the teacher survey (same mapping as Teacher_ID in participants.csv), or NA;
  * drops the teacher-name column from participants.csv (Teacher_ID is kept);
  * removes all data of participants 37 (no consent), 65 and 66 (not in the study sample);
  * replaces every person name found in free text or answer options by "[name]"
    (names of students, teachers and staff, and any word following "Frau"/"Herr").
It prints counts only, never the names themselves.
"""
import re
import sys
from pathlib import Path

import pandas as pd

SRC = Path(sys.argv[1])
OUT = Path('data/raw')
FILES = {   # source (relative to SRC) -> name in data/raw
    'Data/buildbots_full_dataset_validated.csv': 'survey_dataset.csv',
    'Data/participants.csv': 'participants.csv',
    '2_Describing used assessment/question_bank_all_items__validated.csv': 'question_bank.csv',
    '3_Mapping curriculum to assessment/concept_item_mapping__validation_required.csv': 'concept_item_mapping.csv',
    '1_Describing developped curriculum/curriculum_concepts__validation_required.csv': 'curriculum_concepts.csv',
    '1_Describing developped curriculum/curriculum_implementation_by_slide__validation_required.csv': 'curriculum_by_slide.csv',
}
# Names of staff and teachers are kept in a local file outside git (scripts/names.local.json):
#   {"STAFF": [surnames named in students' comments], "TEACHER_ID": {first name: "Teacher 1" | "Teacher 2"}}
_LOCAL = __import__('json').loads(Path(__file__).with_name('names.local.json').read_text(encoding='utf-8'))
STAFF = [s.lower() for s in _LOCAL['STAFF']]
TEACHER_ID = _LOCAL['TEACHER_ID']    # as in participants.csv (Teacher -> Teacher_ID)
NOT_NAMES = {'test', 'consent'}               # placeholder values in the participant column, not names

raw = pd.read_csv(SRC / 'Data/buildbots_full_dataset_validated.csv', low_memory=False)
parts = pd.read_csv(SRC / 'Data/participants.csv')
assert set(parts.dropna(subset=['Teacher']).groupby('Teacher')['Teacher_ID'].first().str.replace('_', ' ').items()) \
    == set(TEACHER_ID.items()), 'teacher mapping differs from participants.csv'

# ---- name tokens (never printed) ----
name_values = list(raw['Participant_name'].dropna().unique()) + \
    [v for v in raw['participant'].dropna().astype(str).unique() if not v.isdigit()] + list(TEACHER_ID)
tokens = {t.lower() for v in name_values for t in re.split(r"[\s,;/._'-]+", str(v)) if len(t) >= 3 and t[0].isalpha()}
tokens |= set(STAFF)
# first names that occur only inside comments (found by reading them); kept in a local file outside git
extra = Path(__file__).with_name('extra_names.local.txt')
if extra.exists():
    tokens |= {l.strip().lower() for l in extra.read_text(encoding='utf-8').splitlines() if l.strip()}
tokens -= NOT_NAMES
# keep ordinary words: a token that occurs in the question wording is not treated as a name
q_words = set(re.findall(r'[a-zäöüß]+', ' '.join(raw['question_EN'].dropna().astype(str).str.lower().unique()) + ' ' +
                         ' '.join(raw['question_DE'].dropna().astype(str).str.lower().unique())))
common = tokens & q_words
tokens -= common
print(f'name tokens: {len(tokens)} (left out as ordinary words: {len(common)})')
NAME_RE = re.compile(r'\b(?:' + '|'.join(sorted(map(re.escape, tokens), key=len, reverse=True)) + r')\b', re.I)
TITLE_RE = re.compile(r'\b(Frau|Herr)\s+[A-ZÄÖÜa-zäöüß]+')

def redact(df, skip=()):
    counts = {}
    cols = [NAME_RE.sub('[name]', str(c)) for c in df.columns]   # names can also sit in column headers
    if cols != list(df.columns):
        counts['column names'] = sum(a != b for a, b in zip(cols, df.columns))
        df.columns = [c.replace('Teacher 1: [name], Teacher 2: [name]', '1 or 2') for c in cols]
    for c in df.columns:
        if c in skip or df[c].dtype != object:
            continue
        s = df[c]
        m = s.notna()
        new = s[m].astype(str).str.replace(TITLE_RE, r'\1 [name]', regex=True).str.replace(NAME_RE, '[name]', regex=True)
        changed = (new != s[m].astype(str)).sum()
        if changed:
            counts[c] = int(changed)
            df.loc[m, c] = new
    return counts

# ---- excluded participants (Olga, 18 Nov 2026) ----
# 37: no consent; 65 and 66: not part of the 61-student sample. All their rows are removed from every shared file,
# including rows without a participant ID that carry the same name.
EXCLUDE_IDS = {37: 'no consent', 65: 'not in the study sample', 66: 'not in the study sample'}
excl_names = set(raw.loc[raw['participant_ID'].isin(EXCLUDE_IDS), 'Participant_name'].dropna())
drop = raw['participant_ID'].isin(EXCLUDE_IDS) | (raw['participant_ID'].isna() & raw['Participant_name'].isin(excl_names))
print(f'excluded participants: {len(EXCLUDE_IDS)} IDs, {int(drop.sum())} rows removed '
      f'({int((drop & raw["participant_ID"].isna()).sum())} of them without an ID, matched by name)')
raw = raw[~drop].copy()
parts = parts[~parts['participant_ID'].isin(EXCLUDE_IDS)].copy()

# ---- main dataset ----
d = raw.drop(columns=['Participant_name'])
teacher_rows = d['questionnaire'] == 'engagement teachers'
d['participant'] = pd.Series(pd.NA, index=d.index, dtype='object')
d.loc[teacher_rows, 'participant'] = raw.loc[teacher_rows, 'participant'].map(TEACHER_ID)
has_id = ~teacher_rows & raw['participant_ID'].notna()
d.loc[has_id, 'participant'] = raw.loc[has_id, 'participant_ID'].astype(int).astype(str)
assert d.loc[teacher_rows, 'participant'].notna().all(), 'unknown teacher name'
print('survey_dataset.csv: replaced in', redact(d, skip=('participant',)))
OUT.mkdir(parents=True, exist_ok=True)
d.to_csv(OUT / 'survey_dataset.csv', index=False)
print(f'  rows {len(raw)} -> {len(d)}; columns {raw.shape[1]} -> {d.shape[1]}')

# ---- participants ----
p = parts.drop(columns=['Teacher'])
p.to_csv(OUT / 'participants.csv', index=False)
print('participants.csv: dropped teacher-name column;', len(p), 'rows')

# ---- curriculum and assessment files: only the teachers' names are replaced ----
# (the research team, who are the paper's authors, is named in the slide texts and kept)
NAME_RE_DATA = NAME_RE
NAME_RE = re.compile(r'\b(?:' + '|'.join(TEACHER_ID) + r')\b', re.I)
for src, dst in list(FILES.items())[2:]:
    f = pd.read_csv(SRC / src)
    print(f'{dst}: replaced in', redact(f))
    f.to_csv(OUT / dst, index=False)

# ---- final check: no token left anywhere in data/raw ----
for f in OUT.glob('*.csv'):
    txt = f.read_text(encoding='utf-8')
    rx = NAME_RE_DATA if f.name in ('survey_dataset.csv', 'participants.csv') else NAME_RE
    left = len(rx.findall(txt)) + len(re.findall(r'\b(?:Frau|Herr)\s+(?!\[name\])[A-ZÄÖÜa-zäöüß]+', txt))
    assert left == 0, f'{f.name}: {left} name(s) left'
    assert 'Participant_name' not in txt.splitlines()[0]
print('check passed: no names left in data/raw')
