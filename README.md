# AI and digital literacy learnings paper: learning outcomes of an AI and digital literacy curriculum

Analysis code and de-identified data for the paper on the AI and digital literacy curriculum (Muss & Leisten, in preparation): objective learning (knowledge test), subjective learning (MAILS), and the course as experienced by students and teachers.

All analyses are **exploratory**; they were not preregistered.

## Run it

```bash
pip install -r requirements.txt          # Python 3.13
# R >= 4.3 with the packages in R_packages.txt:
# install.packages(c("lme4", "lmerTest", "emmeans", "car", "mclogit", "MASS", "readr"))
cd analysis
for nb in 01_clean 02_descriptive 03_statistics 04_course_description 05_engagement_difficulty; do
  jupyter nbconvert --to notebook --execute --inplace $nb.ipynb
done
```

Run the notebooks in this order. `05_engagement_difficulty` rebuilds `output/paper_numbers.csv` with all tables, so run it last. `03_statistics` refits all Bayesian models on the first run (about an hour) and saves them in `models/`, each with a fingerprint of its data, formula and settings; a saved fit is reused only when all of these are unchanged.

## Contents

| Path | Content |
|---|---|
| `data/raw/` | De-identified data, read-only (see below) |
| `data/intermediate/` | Files passed between notebooks and from Python to R (recreated by running the notebooks; not in git) |
| `analysis/01_clean.ipynb` | Raw data → analysis files, with the participant flow (N at every step) and checks |
| `analysis/02_descriptive.ipynb` | Figures and descriptive tables of objective and subjective learning |
| `analysis/03_statistics.ipynb` | GLMMs, LMMs, Bayesian and multinomial models; effect sizes; reliability; `output/paper_numbers.csv` |
| `analysis/04_course_description.ipynb` | Course description per week: concepts taught, engagement, feedback |
| `analysis/05_engagement_difficulty.ipynb` | Engagement, satisfaction and difficulty (RQ8, RQ9): weekly mixed models, end-of-project ordinal models, teachers' ratings; Figure 7 |
| `output/figures/`, `output/tables/` | Figures (PNG + PDF, 300 dpi) and result tables |
| `manuscript/supplementary_v1.md`, `.docx` | Supplementary Material of the paper |
| `output/figures/paper/` | The paper's Figures 2–7, numbered as in the manuscript |
| `output/paper_numbers.csv` | Every value from `output/tables/` in one long table: the source for the numbers in the paper |
| `curriculum/` | The curriculum as taught: slides per week and condition (names blacked out) and the learning points |
| `scripts/00_deidentify.py` | Script that produced `data/raw/` from the original files |
| `requirements.txt`, `R_packages.txt` | Package versions used |

## Data

`data/raw/` holds de-identified copies of the study files, made with `scripts/00_deidentify.py` from the originals, which are kept outside this repository:

- the student-name column was removed, and the `participant` column holds the numeric student ID or "Teacher 1" / "Teacher 2";
- names of students, teachers and staff in free-text answers were replaced by `[name]`;
- teachers' names in `participants.csv` and in the curriculum slide file were removed or replaced by Teacher 1 / 2.

Students are identified only by a number. Age and gender are kept because the analyses use them.

| File | Content |
|---|---|
| `survey_dataset.csv` | All questionnaire answers, one row per person × occasion × question (knowledge test, MAILS, weekly student and teacher surveys) |
| `participants.csv` | One row per student: age, gender, teacher, cohort |
| `question_bank.csv` | Knowledge items with their domain |
| `concept_item_mapping.csv`, `curriculum_concepts.csv`, `curriculum_by_slide.csv` | Curriculum concepts, their link to the items, and the lessons slide by slide |

**Known limitation:** Wave 1's follow-up test (week 14) was taken without supervision. It is flagged (`supervised = 0` in `01_answers.csv`); the main results use pre- to post-test (weeks 1 to 7).

## Licence and citation

- **Code** (notebooks and scripts): MIT licence, see [`LICENSE`](LICENSE).
- **Data, figures, tables, curriculum and supplementary material**: [Creative Commons Attribution 4.0 (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may reuse them if you cite the paper.
- Third-party images in the curriculum slides (logos, screenshots, film and game stills) belong to their owners and are not covered by these licences.

Please cite: Muss, O., & Leisten, L. M. (in preparation). *AI and digital literacy curriculum development: learnings from implementation.*
