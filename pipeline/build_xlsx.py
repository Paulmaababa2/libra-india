import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
D=json.load(open('/srv/libra/glpir-site/data/glpir.json'))
wb=Workbook(); H=Font(bold=True,color='FFFFFF'); F=PatternFill('solid',fgColor='0F3D47')
def sheet(name,head,rows,widths=None):
    ws=wb.create_sheet(name); ws.append(head)
    for c in ws[1]: c.font=H; c.fill=F; c.alignment=Alignment(wrap_text=True,vertical='top')
    for r in rows: ws.append(r)
    ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
    for i,h in enumerate(head,1): ws.column_dimensions[get_column_letter(i)].width=(widths or {}).get(h,min(45,max(10,len(str(h))+2)))
    return ws
ws=wb.active; ws.title='Read me'
for r in [['Granthalaya Shreni (ग्रन्थालय श्रेणी): Indian Government Library Service Ranking, 2026'],[],
 ['Scope','Libraries of institutions funded by the Government of India or a State Government: UGC Central and State universities, Institutes of National Importance (plus IISc), and national and state library bodies. Private and deemed-to-be universities are excluded.'],
 ['Capture date',D['captured']+' (UTC times per row)'],
 ['Method','Website Service Evidence Audit (WSEA) v2.0. 32 common checks in 7 areas (weights 20/15/10/20/15/10/10) and a module of checks for the kind of library. Service score = 0.6 x common-service score + 0.4 x module score. Bands: Exemplary 75+, Strong 60+, Developing 45+, Emerging below 45.'],
 ['What is not scored','User feedback, ratings, reputation, budgets and collection size. Holdings are shown as stated, for information only.'],
 ['Ranking','Competition ranking within the peer group only. Unscored institutions are listed in the Coverage register and are never treated as zero.'],
 ['Marks','1 = found on the library homepage, 0.5 = only a parent-body social account, 0 = not found. Every positive text mark has an evidence snippet (Evidence sheet).'],
 ['Licence','CC BY 4.0']]: ws.append(r)
ws.column_dimensions['A'].width=22; ws.column_dimensions['B'].width=120; ws['A1'].font=Font(bold=True,size=14)
core=[(d['id'],d['name']) for d in D['core']]
L=D['libraries']
sheet('Ranking',['Peer group','Place','Shared places','Of','Institution','Library','State','Funding','Module']+[f'{i} {n}' for i,n in core]+['Common services (CSI)','Module services (TMI)','Service score (TSC)','Band','Library page','Found by','Read at (UTC)','Characters read','NIRF 2025 (parent)'],
  [[l['type'],l['rank'],'' if l['rank_lo']==l['rank_hi'] else f"{l['rank_lo']}-{l['rank_hi']}",l['n'],l['name'],l['library'],l['state'],l['funding'],l['module']]+[l['dims'][i] for i,_ in core]+[l['CSI'],l['TMI'],l['TSC'],l['band'],l['url'],l['method'],l['captured'],l['chars'],'; '.join(f"{m['list']} {m['rank']} ({m['score']})" for m in l['nirf'])] for l in L],
  {'Institution':40,'Library':34,'Library page':45,'Found by':40,'Peer group':22,'State':16})
sheet('Group summary',['Peer group','Listed','Scored','Mean CSI','Mean TMI','Mean TSC','Median TSC','Max TSC'],[[t['type'],t['listed'],t['n'],t['mean_CSI'],t['mean_TMI'],t['mean_TSC'],t['median_TSC'],t['max_TSC']] for t in D['type_summary']])
ids=[i['id'] for d in D['core'] for i in d['items']]; mods=sorted({i['id'] for m in D['modules'].values() for i in m})
lab={i['id']:i['label'] for d in D['core'] for i in d['items']}; lab.update({i['id']:i['label'] for m in D['modules'].values() for i in m})
sheet('Item marks',['Key','Institution','Peer group','Module']+[f'{i} {lab[i]}' for i in ids+mods],[[l['key'],l['name'],l['type'],l['module']]+[l['marks'].get(i,'') for i in ids+mods] for l in L],{'Institution':40})
ev=[]
for l in L:
    for k,v in l['evidence'].items(): ev.append([l['key'],l['name'],k.split(':')[0],k.split(':')[1],lab.get(k.split(':')[1],''),v,l['url']])
sheet('Evidence',['Key','Institution','Set','Item','Check','Matched text','Library page'],ev,{'Institution':36,'Check':36,'Matched text':90,'Library page':40})
hl=[[l['key'],l['name'],l['type'],k,v['value'],v['text']] for l in L for k,v in (l['holdings'] or {}).items()]
sheet('Holdings (not scored)',['Key','Institution','Peer group','Category','Value as stated','Source text'],hl,{'Institution':40,'Source text':90})
sheet('Social media',['Key','Institution','Accounts found'],[[l['key'],l['name'],l['social']] for l in L if l['social']],{'Institution':40,'Accounts found':90})
sheet('Coverage register',['ID','Institution','State','Peer group','Funding','Status','Website','Library page','Checked (UTC)','Source'],[[r['id'],r['name'],r['state'],r['type'],r['funding'],r['status'],r['website'],r['library_url'],r['checked'],r['source']] for r in D['register']],
  {'Institution':42,'Status':40,'Website':32,'Library page':40,'Source':70})
sheet('Validation',['Library','Peer group','Hand audit TSC','Automatic TSC','Difference','Item agreement'],[[r['name'],r['type'],r['audited_TSC'],r['live_TSC'],r['diff'],r['item_agreement']] for r in D['live_rows']]+[[],['Summary',f"n = {D['live_check']['n']}",'','',f"mean |diff| = {D['live_check']['mean_abs_diff']}",f"agreement = {D['live_check']['overall_item_agreement']}; Spearman rho = {D['live_check']['spearman_rho']}"]],{'Library':44})
sheet('NIRF criterion',['NIRF 2025 list','n matched','Measure','Spearman rho','Permutation p (5,000)'],[[c['nirf_list'],c['n'],c['glpir_measure'],c['spearman_rho'],c['permutation_p']] for c in D['criterion']])
sheet('Item prevalence',['Item','Check','Area','Prevalence (all)','Corrected item-total r']+['p '+t for t in D['type_order']],[[c['item'],c['label'],c['dimension'],c['prevalence_all'],c['corrected_item_total_r']]+[c['p_'+t] for t in D['type_order']] for c in D['core_items']],{'Check':40})
sheet('Statistics',['Statistic','Value'],[[a,b] for a,b in D['stats']]+[[a,str(b)] for a,b in D['checks']],{'Statistic':60,'Value':60})
sheet('Sources',['Source','Use','Address','Accessed'],[
 ['University Grants Commission, university details API (type 1, Central Universities)','57 Central universities with websites','https://www.ugc.gov.in/universitydetails/Getuniversity_details?unitypeID=1','2026-12-23'],
 ['University Grants Commission, university details API (type 2, State Universities)','523 State (public) universities with websites','https://www.ugc.gov.in/universitydetails/Getuniversity_details?unitypeID=2','2026-12-23'],
 ['Wikipedia, List of Institutes of National Importance (follows Ministry of Education notifications); websites from Wikidata P856','INIs by field; the Ministry of Education page refused automated access (HTTP Access Denied)','https://en.wikipedia.org/wiki/Institutes_of_National_Importance','2026-12-23'],
 ['Wikipedia, Ministry of Culture (India), libraries and archives; Wikidata state central libraries','National and state library bodies; indiaculture.gov.in timed out','https://en.wikipedia.org/wiki/Ministry_of_Culture_(India)','2026-12-23'],
 ['National Institutional Ranking Framework 2025 (Overall, Engineering, Management, University)','Parent-institution scores for the criterion check; Medical list not retrieved','https://www.nirfindia.org/Rankings/2025/','2026-12-23'],
 ['Each institution homepage and library homepage','Evidence for every mark','see Ranking and Coverage register','2026-12-23']],{'Source':70,'Use':60,'Address':70})
p='/srv/libra/india/Granthalaya_Shreni_India_2026.xlsx'; wb.save(p)
import shutil; shutil.copy(p,'/srv/libra/glpir-site/data/Granthalaya_Shreni_India_2026.xlsx'); print('saved',len(ev),len(hl))
