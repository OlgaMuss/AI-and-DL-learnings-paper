"""Table S8: curriculum as planned and as delivered, per week and wave (planned minutes by activity type)."""
import pandas as pd
s=pd.read_csv('data/raw/curriculum_by_slide.csv'); W=s.columns[0]
s=s[s['Teacher (1 or 2)']=='Teacher 1']   # both teachers used the same decks within a wave
t=s['Type of activity'].fillna('')
cls=pd.Series('Presentation',index=s.index)
cls[t.str.contains('hands-on|practice|game|programming')]='Hands-on'
cls[t.str.contains('discussion|student presentations|student research')&~t.str.contains('hands-on|practice')]='Discussion'
cls[t.str.contains('test/questionnaire|feedback questionnaire')]='Tests and questionnaires'
cls[t.str.contains('divider|title|agenda|logistics|annex|internal')]='Other'
s['cls']=cls
m=s.groupby([W,'Week','cls'])['Estimated duration (min)'].sum().unstack(fill_value=0).round(0).astype(int)
m.index.names=['wave','week']
m.to_csv('output/tables/curriculum_planned_minutes.csv')
print(m)
