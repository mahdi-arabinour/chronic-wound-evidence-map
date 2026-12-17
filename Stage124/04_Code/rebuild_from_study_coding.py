#!/usr/bin/env python3
"""Rebuild review-only plots directly from study-level coding with aggregate cross-checks."""
from pathlib import Path
import argparse, csv, json, textwrap
from collections import defaultdict, Counter
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import MaxNLocator
import numpy as np
BASE = Path(__file__).resolve().parents[1]

def wrap(s,n): return '\n'.join(textwrap.wrap(s,n,break_long_words=False,break_on_hyphens=False))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=BASE/'05_Aggregate_Rebuilds')
    args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    definitions=json.loads((BASE/'01_Data/Stage124_Recomputed_Figure_Definitions.json').read_text())
    with (BASE/'01_Data/Stage124_All_339_Recomputed_Counts.csv').open(encoding='utf-8-sig',newline='') as f:
        data=list(csv.DictReader(f))
    with (BASE/'01_Data/Stage124_1485_Study_Level_Coding_Values.csv').open(encoding='utf-8-sig',newline='') as f:
        coding=list(csv.DictReader(f))
    counts=Counter()
    for r in coding:
        counts[r['Figure'],r['Display_group'],r['Display_domain']]+=int(r['Code_0_1'])
    assert len(coding)==1485
    for r in data:
        n=counts[r['Figure'],r['Group'],r['Domain']]
        assert n==int(r['Count'])
        r['Count']=str(n)
    grouped=defaultdict(list)
    for row in data:grouped[row['Figure']].append(row)
    assert len(data)==339 and set(grouped)==set(definitions)
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none'})
    cmap=LinearSegmentedColormap.from_list('review_blue',['#EDF5F6','#B5D2DB','#6CA2B6','#2D6683','#163D5A'])
    for key,m in definitions.items():
        groups=m['groups'];domains=m['domains']; v=np.zeros((len(groups),len(domains)),dtype=int); seen=set()
        for r in grouped[key]:
            i,j=int(r['Row_index'])-1,int(r['Column_index'])-1
            assert (i,j) not in seen and groups[i]==r['Group'] and domains[j]==r['Domain']
            seen.add((i,j));v[i,j]=int(r['Count'])
        assert len(seen)==v.size and v.tolist()==m['values']
        fig,ax=plt.subplots(figsize=(11.5,max(4.4,1.8+0.62*len(groups))))
        if m['kind']=='heatmap':
            mx=max(1,v.max());im=ax.imshow(v,vmin=0,vmax=mx,aspect='auto',cmap=cmap)
            ax.set_xticks(range(len(domains)),[wrap(d,15) for d in domains],fontsize=9)
            ax.set_yticks(range(len(groups)),[wrap(g,42) for g in groups],fontsize=10)
            ax.tick_params(length=0,pad=7)
            ax.set_xticks(np.arange(-.5,len(domains),1),minor=True);ax.set_yticks(np.arange(-.5,len(groups),1),minor=True)
            ax.grid(which='minor',color='white',linewidth=1.1);ax.tick_params(which='minor',bottom=False,left=False)
            for i in range(v.shape[0]):
                for j in range(v.shape[1]):ax.text(j,i,str(v[i,j]),ha='center',va='center',color='white' if v[i,j]/mx>=.66 else '#153849',fontweight='bold')
            for sp in ax.spines.values():sp.set_visible(False)
            c=fig.colorbar(im,ax=ax,pad=.018,shrink=.86);c.set_label('Coded references');c.locator=MaxNLocator(integer=True);c.update_ticks()
        else:
            y=np.arange(len(groups)); ax.set_yticks(y,[wrap(g,48) for g in groups]);ax.invert_yaxis()
            if m['kind']=='bar':
                bars=ax.barh(y,v[:,0],color='#286681',height=.68)
                ax.bar_label(bars,padding=4,fontweight='bold',color='#17394B'); mx=int(v.max());ax.set_xlim(0,mx*1.18+1)
            else:
                left=np.zeros(len(groups)); colors=['#B9D9E2','#7DAFC1','#3E7E9B','#214F70']
                for j,label in enumerate(domains):
                    bar=ax.barh(y,v[:,j],left=left,color=colors[j],height=.68,label=wrap(label,26))
                    for i,a in enumerate(v[:,j]):
                        if a:ax.text(left[i]+a/2,i,str(a),ha='center',va='center',fontweight='bold',color='#17394B' if j<2 else 'white')
                    left+=v[:,j]
                ax.set_xlim(0,max(left)*1.1);fig.legend(ncol=2,loc='center',bbox_to_anchor=(.60,.12),frameon=False,fontsize=9)
            ax.set_xlabel('Coded references');ax.xaxis.set_major_locator(MaxNLocator(integer=True));ax.set_axisbelow(True);ax.grid(axis='x',color='#DDE8EB',linewidth=.6)
        fig.suptitle(f"Figure {key} | {m['title']}",fontsize=14,fontweight='bold',x=.5,y=.97,color='#16374A')
        fig.text(.5,.885,f"Table {m['table']} | {m['n']} distinct cited references",ha='center',color='#54717D',fontsize=10)
        if key=='S10':
            fig.set_size_inches(11.5,5.312)
            ax.set_yticks(y,['Limited wound-specific relevance','Human or clinical validation','Biological complexity','Manufacturing or scale-up','Data or model generalizability','Safety, delivery or dose','Device deployment','Mechanistic uncertainty'],fontsize=10)
        else: fig.text(.5,.018,'Review plot. Counts describe curated assignments.',ha='center',fontsize=9)
        if m['kind']=='stacked':
            fig.subplots_adjust(left=.29,right=.97,top=.81,bottom=.30)
        else:
            fig.tight_layout(rect=(.018,.07,.985,.85))
        for ext in ['png','svg']:
            fig.savefig(args.out/f'Figure_{key}_Aggregate_Review.{ext}',dpi=240,facecolor='white')
        plt.close(fig)
        print(f'{key}: {v.size} aggregate cells, cohort n={m["n"]}')
    print('PASS: 11 figures rebuilt from 339 study-level-derived aggregate values. Prior historical decisions and the R257, S9 and S10 updates are documented.')
if __name__=='__main__':main()
