"""Figure 10: learning-point profiles (curriculum, test, outcomes per learning point)."""
import pandas as pd, matplotlib.pyplot as plt, numpy as np
from matplotlib.lines import Line2D
t=pd.read_csv('output/tables/learning_point_profile.csv')
ORDER=['Learned and retained','Learned, partly lost','Largely known before','Not learned','Not learned, misconception persists','Test problem: not interpretable']
t['o']=t.reading.map(ORDER.index); t=t.sort_values(['o','domain','week'],ascending=[True,True,True]).reset_index(drop=True)
def flags(r):
    f=[]
    if r['negatively worded']: f.append('n')
    if r['low discrimination T7']: f.append('d')
    if r.contestable_key: f.append('k')
    return ','.join(f)
FS=19
plt.rcParams.update({'font.size':FS,'font.family':'DejaVu Sans'})
fig,ax=plt.subplots(figsize=(3.6,17))
y=[];ypos=0;yl=[];heads=[]
for k,g in t.groupby('o',sort=True):
    heads.append((ypos,ORDER[k])); ypos+=1
    for i,r in g.iterrows(): y.append((i,ypos)); ypos+=1
    ypos+=0.4
Y=dict(y)
C={'AI literacy':'#2f6db5','Technical literacy':'#d0711e'}
for i,r in t.iterrows():
    yy=Y[i]; c=C[r.domain]
    ax.plot([r.correct_T1,r.correct_T7],[yy,yy],color=c,lw=2,alpha=.6,zorder=1)
    ax.scatter(r.correct_T1,yy,s=70,facecolor='white',edgecolor=c,lw=2,zorder=3)
    ax.scatter(r.correct_T7,yy,s=80,color=c,zorder=4)
    ax.scatter(r.correct_T8,yy,s=90,marker='|',color='k',lw=2.5,zorder=5)
    fl=flags(r); lab=f"{r.label} (W{r.week})"+(f" [{fl}]" if fl else '')
    ax.text(-3,yy,lab,ha='right',va='center',fontsize=FS-2)
    for xx,v in zip([108,160,208],[f"{r.minutes:.0f} ({100*r.hands_on_share:.0f}%)",f"{r.idk_T1:.0f}→{r.idk_T7:.0f}",f"{r.top_share:.0f}{'*' if r.misconception else ''}"]):
        ax.text(xx,yy,v,ha='left',va='center',fontsize=FS-3,color='#333',clip_on=False)
for xx,h in zip([108,160,208],['Minutes\n(hands-on)','IDK %\npre→post','Top\nwrong %']):
    ax.text(xx,-1.2,h,ha='left',va='bottom',fontsize=FS-3,fontweight='bold')
for yy,h in heads:
    ax.text(-3,yy,h,ha='right',va='center',fontsize=FS,fontweight='bold')
ax.set_xlim(0,100); ax.set_xticks([0,25,50,75,100]); ax.set_ylim(ypos-0.2,-0.8)
ax.set_yticks([]); ax.set_xlabel('% correct (of all answers)')
ax.grid(axis='x',color='#ddd'); ax.set_axisbelow(True)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
leg=[Line2D([],[],marker='o',ls='',mfc='white',mec='k',ms=9,label='Pre-test (W1)'),
     Line2D([],[],marker='o',ls='',color='k',ms=9,label='Post-test (W7)'),
     Line2D([],[],marker='|',ls='',color='k',ms=14,mew=2.5,label='Follow-up (≈W14)'),
     Line2D([],[],color=C['AI literacy'],lw=3,label='AI literacy'),Line2D([],[],color=C['Technical literacy'],lw=3,label='Technical literacy')]
ax.legend(handles=leg,loc='upper center',bbox_to_anchor=(0.3,-0.04),ncol=3,frameon=False,fontsize=FS-2)
plt.savefig('output/figures/paper/fig10_learning_point_profiles.png',dpi=200,bbox_inches='tight')
plt.savefig('output/figures/paper/fig10_learning_point_profiles.pdf',bbox_inches='tight')
