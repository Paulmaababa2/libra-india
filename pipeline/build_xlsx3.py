import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
d=json.load(open('/srv/libra/glpir-site/data/libra.json'))
wb=Workbook();H=PatternFill('solid',fgColor='13294B');HF=Font(bold=True,color='FFFFFF');WR=Alignment(wrap_text=True,vertical='top')
def sheet(name,head,rows,widths=None,first=False):
    ws=wb.active if first else wb.create_sheet(name); ws.title=name
    ws.append(head)
    for c in ws[1]: c.fill=H; c.font=HF; c.alignment=WR
    for r in rows: ws.append(r)
    ws.freeze_panes='A2'
    if len(rows): ws.auto_filter.ref=ws.dimensions
    for i,w in enumerate(widths or [18]*len(head),1): ws.column_dimensions[get_column_letter(i)].width=w
    return ws
F=d['framework']
ws=sheet('About',['Field','Value'],[
 ['Name','LIBRA India: Library Index for Benchmarking, Ranking and Assessment'],['Hindi name','पुस्तकालय मानदंड, श्रेणीकरण एवं मूल्यांकन सूचकांक'],
 ['Version',F['version']],['Evidence captured',d['captured']],['Formula',F['formula']],
 ['Bands','Exemplary 75+; Strong 60–74.9; Developing 45–59.9; Emerging below 45'],
 ['Applicability','D4 Research support and D5 Research visibility apply to Academic and Special modules; otherwise excluded and remaining weights rescaled'],
 ['Scope','Government institutions only: UGC Central (57) and State (523) universities, Institutes of National Importance, IISc, national and state library bodies. Private and deemed universities excluded.'],
 ['Basis','Public evidence of services on the captured library web page. Not a measure of delivery, use or impact. Holdings reported, not scored. No user ratings.'],
 ['Places','Competition ranks within seven peer groups only. No all-India league table. Unscored institutions are listed with the reason and never scored as zero.'],
 ['Portal','https://YOUR-USERNAME.github.io/libra-india'],
 ['Map boundaries','DataMeet Indian state boundaries, CC BY 4.0 (pre-2019 boundaries)'],
 ['Geocoding','GeoNames postal codes (CC BY 4.0) by PIN; OpenStreetMap (Photon/Nominatim); Wikipedia; state-level fallback flagged'],
],[24,120],first=True)
for r in ws.iter_rows(min_row=2):
    for c in r: c.alignment=WR
rows=[]
for dm in d['core']:
    for it in dm['items']: rows.append([dm['id'],dm['name'],dm['hi'],dm['weight'],', '.join(dm.get('applies') or ['All']),it['id'],it['label'],it.get('hi',''),it.get('std') or dm['std'],it.get('rx','')])
for m,its in d['modules'].items():
    for it in its: rows.append(['M',m+' module','',25,m,it['id'],it['label'],it.get('hi',''),it.get('std',''),it.get('rx','')])
sheet('Framework',['Dimension','Dimension name','Hindi','Weight','Applies to','Item','Evidence check','Hindi label','Standard basis','Text pattern'],rows,[10,30,26,8,18,8,44,34,50,60])
sheet('Standards',['Dimension','Name','Weight','Standards and national requirements'],[[x['id'],x['name'],x['weight'],x['std']] for x in d['core']],[10,34,8,110])
dims=[x['id'] for x in d['core']]
L=sorted(d['libraries'],key=lambda l:(d['type_order'].index(l['type']),l['rank']))
sheet('Libraries',['Key','Institution','Library','State','Peer group','Module','Place in group','Of','Score (TSC)','Band','Core (CSI)','Module (TMI)',*[f"{x['id']} {x['name']}" for x in d['core']],'Library page','Captured','Characters','Latitude','Longitude','Position source'],
 [[l['key'],l['name'],l['library'],l['state'],l['type'],l['module'],l['rank'],l['n'],l['TSC'],l['band'],l['CSI'],l['TMI'],*[l['dims'][k] if l['dims'][k] is not None else 'N/A' for k in dims],l['url'],l['captured'],l['chars'],(l.get('geo') or {}).get('lat'),(l.get('geo') or {}).get('lon'),(l.get('geo') or {}).get('geo_src')] for l in L],[9,36,30,16,22,10,8,6,9,11,9,9]+[11]*10+[50,20,10,10,10,40])
ev=[]
for l in L:
    for dm in d['core']:
        for it in dm['items']: ev.append([l['key'],l['name'],dm['id'],it['id'],it['label'],(l['marks'].get(it['id']) if (not dm.get('applies') or l['module'] in dm['applies']) else 'N/A'),l['evidence'].get('Core:'+it['id'],'')])
    for it in d['modules'][l['module']]: ev.append([l['key'],l['name'],l['module'],it['id'],it['label'],l['marks'].get(it['id']),l['evidence'].get(l['module']+':'+it['id'],'')])
sheet('Evidence',['Key','Institution','Dimension or module','Item','Evidence check','Found (1/0)','Excerpt from the library page'],ev,[9,36,12,7,40,10,100])
sheet('Register',['ID','Institution','State','Peer group','Funding','Status','Score','Band','Official website','Library page','Checked','Latitude','Longitude','Position source','Approximate','State level only','Source list'],
 [[r['id'],r['name'],r['state'],r['type'],r['funding'],r['status'],next((l['TSC'] for l in L if l['key']==r['id']),None),next((l['band'] for l in L if l['key']==r['id']),None),r.get('website'),r.get('library_url'),r.get('checked'),r['geo'].get('lat'),r['geo'].get('lon'),r['geo'].get('geo_src'),bool(r['geo'].get('approx')),bool(r['geo'].get('state_only')),r.get('source')] for r in d['register']],[8,40,18,22,18,40,8,11,34,46,20,10,10,40,10,10,50])
v=[[s[0],s[1]] for s in d['stats']]+[['Hand audit: libraries',d['live_check']['n']],['Hand audit: item agreement',d['live_check']['overall_item_agreement']],['Hand audit: Spearman rho',d['live_check']['spearman_rho']],['Hand audit: mean absolute difference (v3 stricter than v2 audit)',d['live_check']['mean_abs_diff']],[],['NIRF 2025 list','n / measure / rho / permutation p']]
v+=[[c['nirf_list'],f"{c['n']} / {c['measure']} / {c['spearman_rho']} / {c['permutation_p']}"] for c in d['criterion']]
v+=[[],['Coverage status','Institutions']]+[[k,n] for k,n in d['coverage'].items()]
sheet('Validation',['Measure','Value'],v,[70,40])
ci=d['core_items'];gk=[k for k in ci[0] if k.startswith('p_')]
sheet('Item statistics',['Item','Label','Dimension','Prevalence (all scored)','Corrected item-total r',*[k[2:] for k in gk]],[[c['item'],c['label'],c['dimension'],c['prevalence_all'],c['corrected_item_total_r'],*[c[k] for k in gk]] for c in ci],[8,44,10,12,12]+[14]*len(gk))
B=[('A1','Diverse approaches','Met'),('A2','Clear purpose and target groups','Met'),('A3','Diversity of institutions and missions','Met'),('A4','Range of information sources','Partly'),('A5','Linguistic, cultural, economic and historical contexts','Met'),('B6','Transparent methodology','Met'),('B7','Relevance and validity of indicators','Partly'),('B8','Outcomes in preference to inputs','Partly'),('B9','Prominent and stable weights','Met'),('C10','Ethical standards','Met'),('C11','Audited and verifiable data','Partly'),('C12','Proper data collection procedures','Partly'),('C13','Quality assurance of the ranking process','Partly'),('C14','Organisational measures for credibility (advisory body)','Not yet'),('D15','Clear factors and user choice of weights','Met'),('D16','Error reduction and correction','Partly')]
NOTE={'A4':'Scoring rests on one source, the public library page; institutional returns not yet collected.','B7':'Items traced to standards; KR-20 0.873; independent expert validation pending.','B8':'Visible services measured, not use or impact; ISO 16439 methods proposed for next phase.','C11':'Every mark verifiable via URL, date and excerpt; not audited by institutions.','C12':'Complete register covered; unreadable institutions reported, not imputed.','C13':'Hand audit n=16, item agreement 0.901; no external review yet.','C14':'No advisory or supervisory body yet.','D16':'Re-measurement possible; formal corrections log not yet set up.'}
sheet('Berlin Principles',['Principle','Abridged','Status','Note'],[[a,b,c,NOTE.get(a,'')] for a,b,c in B],[10,52,10,90])
# self-check sheet with live formulas (Academic module)
ws=wb.create_sheet('Checklist');ws.append(['Section','Weight','Item','Evidence check','Standard basis','Ticked (enter 1)','Points if ticked','Points'])
for c in ws[1]: c.fill=H; c.font=HF; c.alignment=WR
r=2
for dm in d['core']:
    for it in dm['items']:
        ws.append([dm['name'],dm['weight'],it['id'],it['label'],it.get('std') or dm['std'],0,round(75*dm['weight']/100/len(dm['items']),4),f'=IF(F{r}=1,G{r},0)']);r+=1
for it in d['modules']['Academic']:
    ws.append(['Academic module',25,it['id'],it['label'],'',0,round(25/len(d['modules']['Academic']),4),f'=IF(F{r}=1,G{r},0)']);r+=1
ws.append([]);ws.append(['Self-check score (Academic library)','','','','','','',f'=ROUND(SUM(H2:H{r-1}),1)'])
ws.append(['Band','','','','','','',f'=IF(H{r+1}>=75,"Exemplary",IF(H{r+1}>=60,"Strong",IF(H{r+1}>=45,"Developing","Emerging")))'])
ws.cell(r+1,1).font=Font(bold=True);ws.cell(r+2,1).font=Font(bold=True)
for i,w in enumerate([30,8,7,46,60,14,12,10],1): ws.column_dimensions[get_column_letter(i)].width=w
ws.freeze_panes='A2'
wb.save('/srv/libra/india/LIBRA_India_2026.xlsx');print('saved',len(L),len(ev),len(d['register']))
