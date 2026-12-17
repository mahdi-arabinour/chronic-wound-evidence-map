"""Render the three revised SI heatmaps from the Stage124 aggregate table."""
from pathlib import Path
import csv,json,textwrap,argparse
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import MaxNLocator
BASE=Path(__file__).resolve().parents[1]
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
 defs=json.loads((BASE/'01_Data/Stage124_Recomputed_Figure_Definitions.json').read_text())
 with (BASE/'01_Data/Stage124_All_339_Recomputed_Counts.csv').open(newline='',encoding='utf-8') as f:rows=list(csv.DictReader(f))
 plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'svg.fonttype':'none'})
 cmap=LinearSegmentedColormap.from_list('review_blue',['#EDF5F6','#B5CBD3','#78A4B4','#397F9A','#214F70'])
 for key,h,title in [('S6',5.67,'Outputs of responsive and staged-release materials'),('S9',5.67,'Data and measurement modalities by task or platform'),('S7',6.79,'Smart biomaterial descriptors and outcomes')]:
  m=defs[key];v=np.array(m['values']);group=m['groups'];domains=m['domains'];mx=int(v.max())
  for r in rows:
   if r['Figure']==key:assert int(r['Count'])==v[int(r['Row_index'])-1,int(r['Column_index'])-1]
  fig=plt.figure(figsize=(11,h),facecolor='white')
  ax=fig.add_axes([.32,.17 if key=='S6' else .17,.61,.65])
  im=ax.imshow(v,cmap=cmap,vmin=0,vmax=mx,aspect='auto')
  ax.set_xticks(range(len(domains)),[textwrap.fill(x,15) for x in domains],fontsize=8.5)
  ax.set_yticks(range(len(group)),[textwrap.fill(x,31) for x in group],fontsize=8.5)
  ax.tick_params(axis='both',which='both',length=0,pad=4)
  ax.set_xticks(np.arange(-.5,len(domains),1),minor=True)
  ax.set_yticks(np.arange(-.5,len(group),1),minor=True)
  ax.grid(which='minor',color='white',linewidth=.75)
  for s in ax.spines.values():s.set_visible(False)
  for i in range(v.shape[0]):
   for j in range(v.shape[1]):
    rgb=cmap(v[i,j]/mx)[:3]; lum=sum(w*(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4) for w,c in zip((.2126,.7152,.0722),rgb));ax.text(j,i,str(v[i,j]),ha='center',va='center',fontsize=10,fontweight='bold',color='white' if lum<.22 else '#153849')
  cax=fig.add_axes([.943,.17 if key=='S6' else .20,.017,.65 if key=='S6' else .59])
  cb=fig.colorbar(im,cax=cax);cb.set_label('Coded references',fontsize=9,labelpad=5);cb.ax.tick_params(labelsize=9);cb.locator=MaxNLocator(integer=True);cb.update_ticks()
  fig.text(.5,.955,'Figure '+key+' | '+title,ha='center',fontsize=14,fontweight='bold',color='#16374A')
  fig.text(.5,.90,('Table S4 | ' if key=='S9' else 'Table S3 | ')+str(m['n'])+' distinct cited references | descriptive evidence map',ha='center',fontsize=9.5,color='#526777')
  fig.text(.5,.028,'Selected-source coding; 0 = not established in curated evidence. No clinical ranking.',ha='center',fontsize=8,color='#526777')
  for ext in ['png','svg']:fig.savefig(a.out/f'Figure_{key}.{ext}',dpi=300,facecolor='white')
  plt.close(fig)
if __name__=='__main__':main()
