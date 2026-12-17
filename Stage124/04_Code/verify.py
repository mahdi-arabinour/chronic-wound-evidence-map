from pathlib import Path
import csv
from collections import Counter
D=Path(__file__).resolve().parents[1]/'01_Data'
def read(n):
 with (D/n).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
a=read('Stage124_1485_Study_Level_Coding_Values.csv'); b=read('Stage124_All_339_Recomputed_Counts.csv'); m=read('Stage43_Figure_Cohort_Membership.csv'); t=read('Stage43_SI_Table_Membership.csv')
assert len(a)==1485==len({(r['Figure'],r['Stable_ID'],r['Original_group'],r['Original_domain']) for r in a})
assert len({r['Stable_ID'] for r in a})==168
assert len(m)==352 and len(t)==168
assert {(r['Figure'],r['Stable_ID']) for r in a}=={(r['Figure'],r['Frozen_ID']) for r in m}
c=Counter()
for r in a:
 assert r['Code_0_1'] in ('0','1'); c[r['Figure'],r['Display_group'],r['Display_domain']]+=int(r['Code_0_1'])
keys={(r['Figure'],r['Group'],r['Domain']) for r in b};assert len(b)==len(keys)==339 and set(c)<=keys
assert all(c[r['Figure'],r['Group'],r['Domain']]==int(r['Count']) for r in b)
print('PASS: 1485 coding rows, 168 study IDs, 352 figure memberships, 339 aggregate counts.')
audit=list(csv.DictReader((D.parent/'Stage124_Audit.csv').open()))
assert len(audit)==510==len({(x['ID'],x['Figure'],x['Category']) for x in audit})
assert Counter(x['Candidate'] for x in audit)=={'':306,'0':7,'1':197}
assert {(x['ID'],x['Figure'],x['Category'],x['Candidate']) for x in audit if x['Candidate']}=={(x['Stable_ID'],x['Figure'],x['Display_group'],x['Code_0_1']) for x in a if x['Figure'] in ('S10','S11')}
assert all(sum(int(x['Code_0_1']) for x in a if x['Figure']==f)==n for f,n in [('S8',45),('S9',72),('S10',93),('S11',104)])
assert len({x['Stable_ID'] for x in a if x['Figure']=='S8' and x['Code_0_1']=='1'})==45
assert {x['Stable_ID'] for x in a if x['Figure']=='S9' and x['Display_group'].startswith('Sensing') and x['Display_domain']=='Molecular' and x['Code_0_1']=='1'}=={'R345'}
assert {(x['Table'],x['Frozen_ID']) for x in t}=={(x['Table'],x['Frozen_ID']) for x in m}
assert {x['Frozen_ID'] for x in t}<={x['Frozen ID'] for x in read('Stage43_356_Proposed_Publication_References.csv')}
print('PASS: S8/S9 task and molecular checks, S10/S11 510-pair audit, figure/table/registry joins.')
