"""Learning-point profile (Table S7 / main-text table): curriculum, delivery, test and outcomes per item."""
import pandas as pd, re, numpy as np
i=pd.read_csv('data/intermediate/01_items.csv')
q=pd.read_csv('output/tables/supp_item_quality.csv')
at=pd.read_csv('output/tables/answer_types_per_question.csv').pivot(index='item',columns='time')
cl=pd.read_csv('output/tables/wrong_answer_clustering.csv')
cc=pd.read_csv('data/raw/curriculum_concepts.csv')
a=pd.read_csv('data/intermediate/03_answers_model.csv')
tr=pd.read_csv('output/tables/teacher_rating_vs_gain_per_week.csv')
s=pd.read_csv('data/raw/curriculum_by_slide.csv')
# curriculum: share of tagged slide time that was hands-on
s['hands']=s['Type of activity'].fillna('').str.contains('hands-on|practice|game|programming')
rows=[]
for _,r in s.iterrows():
    ids=sorted(set(re.findall(r'W\d_\d\d',str(r['Concepts']))))
    if ids and pd.notna(r['Estimated duration (min)']):
        rows+=[(c,r['Estimated duration (min)']/len(ids),r['hands']) for c in ids]
h=pd.DataFrame(rows,columns=['concept_id','min','hands']).groupby('concept_id').apply(lambda d:(d['min']*d.hands).sum()/d['min'].sum()).rename('hands_on_share')
t=i[['item','label','domain','category','concept_id','week','minutes_wave1','minutes_wave2']].merge(cc[['concept_id','weeks_revisited','misconception_addressed']],how='left').merge(h,left_on='concept_id',right_index=True,how='left')
t['minutes']=(t.minutes_wave1+t.minutes_wave2)/2
t['revisited']=t.weeks_revisited.notna()
t['misconception_addressed']=t.misconception_addressed.notna()
# delivery: teachers' rating of how much students learned in that week (mean over classes), and teacher gap in item gain
t['teacher_rating']=t.week.map(tr.groupby('week').rating.mean())
p=a[a.occasion.isin(['T1','T7'])&a.teacher.notna()].groupby(['item','teacher','occasion']).correct.mean().unstack()
g=(p['T7']-p['T1']).unstack()*100
t['gain_T1_minus_T2']=t.item.map(g['Teacher 1']-g['Teacher 2'])
# test
t=t.merge(q[['item','discrimination T7','negatively worded','low discrimination T7']],on='item')
t['contestable_key']=t.item.isin(['AI_DA09','GA16'])
# outcomes (% of all answers)
for o in ['T1','T7','T8']: t[f'correct_{o}']=t.item.map(at['correct'][o])
for o in ['T1','T7']: t[f'idk_{o}']=t.item.map(at['IDK'][o])
t['gain']=t.correct_T7-t.correct_T1; t['retention']=t.correct_T8-t.correct_T7
t=t.merge(cl[['item','top_share','clustered: freq (FDR < .05)','most chosen wrong option']].rename(columns={'clustered: freq (FDR < .05)':'misconception'}),on='item')
def verdict(r):
    if r['negatively worded'] or r['low discrimination T7'] or r.contestable_key: return 'Test problem: not interpretable'
    if r.correct_T1>=45 and r.gain<10: return 'Largely known before'
    if r.gain>=10: return 'Learned and retained' if r.retention>=-5 else 'Learned, partly lost'
    return 'Not learned, misconception persists' if r.misconception else 'Not learned'
t['reading']=t.apply(verdict,axis=1)
t.to_csv('output/tables/learning_point_profile.csv',index=False)
print(t[['item','label','week','minutes','hands_on_share','revisited','misconception_addressed','teacher_rating','gain_T1_minus_T2','discrimination T7','correct_T1','correct_T7','correct_T8','idk_T1','idk_T7','top_share','misconception','reading']].round(1).to_string())
print(t.reading.value_counts())
