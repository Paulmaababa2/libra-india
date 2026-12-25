import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
d=json.load(open('/srv/libra/glpir-site/data/libra.json'))
wb=Workbook();H=PatternFill('solid',fgColor='1E4A44');HF=Font(bold=True,color='FFFFFF');WR=Alignment(wrap_text=True,vertical='top')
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
 ['Name','LIBRA India: Library Index for Benchmarking, Ranking and Assessment'],['Hindi name','पुस्तकालय मानदंड, श्रेणीकरण एवं मूल्यांकन सूचकांक'],['Descriptor',F['descriptor']],['Descriptor (Hindi)',F['descriptor_hi']],['Nature',F['nature']+'. Not a measure of user satisfaction, use or impact.'],['Corrections in this version',f"{len(d['data_corrections'])} logged (sheet Corrections): website addresses, display names, holdings and map positions. Scoring rules were not altered by any correction"],
 ['Version',F['version']],['Evidence captured',d['captured']+' (UTC); websites not reachable were checked again the same day ('+d['recheck']['second']+'), see sheet Re-check'],['Formula',F['formula']],
 ['Bands','Exemplary 75+; Strong 60–74.9; Developing 45–59.9; Emerging below 45'],
 ['Applicability','All eleven dimensions and the Academic module apply to every scored library'],
 ['Scope','Academic libraries of government institutions only: UGC Central (57) and State (523) universities, Institutes of National Importance and IISc. Private and deemed universities excluded. The national library, state central (public) libraries and special library bodies were removed in release 3.4.'],
 ['Basis','Public evidence of services on the library web page and on up to 12 of the library\'s own linked pages (staff, about, contact, services, research support, training, rules, reports, events), chosen by one rule for all libraries. A score shows what is published, not the skill of staff or the quality of service delivered. Holdings reported, not scored. No user ratings.'],
 ['Right of reply','A library may submit evidence or a statement through the portal (profile page, Correct or add evidence). Accepted evidence is applied at the next capture under the same rules for all libraries.'],
 ['Places','Competition ranks within six peer groups only. No all-India league table. Unscored institutions are listed with the reason and never scored as zero.'],
 ['Portal','https://YOUR-USERNAME.github.io/libra-india'],
 ['Map boundaries','DataMeet Indian state boundaries, CC BY 4.0 (pre-2019 boundaries)'],
 ['Geocoding','PIN code on the UGC record via GeoNames postal codes (CC BY 4.0) 531; OpenStreetMap place search (ODbL) 141; GeoNames place or town name 41; Wikipedia 5; state level only 24'],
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
RD={r['id']:r.get('name_display',r['name']) for r in d['register']}
L=sorted(d['libraries'],key=lambda l:(d['type_order'].index(l['type']),l['rank']))
sheet('Libraries',['Key','Institution','Library','State','Peer group','Module','Place in group','Of','Score (TSC)','Band','Core (CSI)','Module (TMI)',*[f"{x['id']} {x['name']}" for x in d['core']],'Library page','Captured','Characters','Latitude','Longitude','Position source','Books and volumes (as stated)','Journals (as stated)','e-Books (as stated)','Library social media'],
 [[l['key'],RD.get(l['key'],l['name']),l['library'],l['state'],l['type'],l['module'],l['rank'],l['n'],l['TSC'],l['band'],l['CSI'],l['TMI'],*[l['dims'][k] if l['dims'][k] is not None else 'N/A' for k in dims],l['url'],l['captured'],l['chars'],(l.get('geo') or {}).get('lat'),(l.get('geo') or {}).get('lon'),(l.get('geo') or {}).get('geo_src'),*[((l.get('holdings') or {}).get(h) or {}).get('value') for h in ['Books and volumes','Journals','e-Books']],l.get('social') or ''] for l in L],[9,36,30,16,22,10,8,6,9,11,9,9]+[11]*10+[50,20,10,10,10,40])
ev=[]
for l in L:
    for dm in d['core']:
        for it in dm['items']: ev.append([l['key'],RD.get(l['key'],l['name']),dm['id'],it['id'],it['label'],(l['marks'].get(it['id']) if (not dm.get('applies') or l['module'] in dm['applies']) else 'N/A'),l['evidence'].get('Core:'+it['id'],'')])
    for it in d['modules'][l['module']]: ev.append([l['key'],RD.get(l['key'],l['name']),l['module'],it['id'],it['label'],l['marks'].get(it['id']),l['evidence'].get(l['module']+':'+it['id'],'')])
sheet('Evidence',['Key','Institution','Dimension or module','Item','Evidence check','Found (1/0)','Excerpt from the library page'],ev,[9,36,12,7,40,10,100])
sheet('Register',['ID','Institution','State','Peer group','Funding','Status','Score','Band','Official website','Library page','Checked','Latitude','Longitude','Position source','Approximate','State level only','Source list','Record verification','Website as listed (if corrected)','Established','Established: source','UGC status','Contact details'],
 [[r['id'],r.get('name_display') or r['name'],r['state'],r['type'],r['funding'],r['status'],next((l['TSC'] for l in L if l['key']==r['id']),None),next((l['band'] for l in L if l['key']==r['id']),None),r.get('website'),r.get('library_url'),r.get('checked'),r['geo'].get('lat'),r['geo'].get('lon'),r['geo'].get('geo_src'),bool(r['geo'].get('approx')),bool(r['geo'].get('state_only')),r.get('source'),r.get('verification','Verification pending'),r.get('listed_website',''),r.get('established') or 'Not available',r.get('established_src',''),r.get('ugc_status',''),'Not available'] for r in d['register']],[8,40,18,22,18,40,8,11,34,46,20,10,10,40,10,10,50,20,30,12,50,14,14])
v=[[s[0],s[1]] for s in d['stats']]+[['Hand audit: libraries',d['live_check']['n']],['Hand audit: item agreement',d['live_check']['overall_item_agreement']],['Hand audit: Spearman rho',d['live_check']['spearman_rho']],['Hand audit: mean absolute difference (v3 stricter than v2 audit)',d['live_check']['mean_abs_diff']],[],['NIRF 2025 list','n / measure / rho / permutation p']]
v+=[[c['nirf_list'],f"{c['n']} / {c['measure']} / {c['spearman_rho']} / {c['permutation_p']}"] for c in d['criterion']]
v+=[[],['Coverage status','Institutions']]+[[k,n] for k,n in d['coverage'].items()]
sheet('Validation',['Measure','Value'],v,[70,40])
ci=d['core_items'];gk=[k for k in ci[0] if k.startswith('p_')]
sheet('Item statistics',['Item','Label','Dimension','Prevalence (all scored)','Corrected item-total r',*[k[2:] for k in gk]],[[c['item'],c['label'],c['dimension'],c['prevalence_all'],c['corrected_item_total_r'],*[c[k] for k in gk]] for c in ci],[8,44,10,12,12]+[14]*len(gk))
BR=json.load(open('/srv/libra/india/berlin_rows.json'))
codes=['A1','A2','A3','A4','A5','B6','B7','B8','B9','C10','C11','C12','C13','C14','D15','D16']
sheet('Berlin Principles',['Principle','Group','Principle (abridged)','Status','How LIBRA India meets it'],[[codes[k],r[0],r[1],r[3],r[2]] for k,r in enumerate(BR)],[10,8,52,10,100])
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
exec(open('/srv/libra/india/xlsx_extra.py').read())
rc=[x for x in json.load(open('/srv/libra/india/recrawl/recheck_register.json')) if x['id'] in {r['id'] for r in d['register']}]
RES={'captured':'Library page found and scored','library_page_not_found':'Homepage reached; no library page found','homepage_unreachable':'Still not reachable'}
sheet('Re-check',['Key','Institution','Peer group','First check (UTC)','Second check (UTC)','Result','Quality','Listed website','Website used','Source of website used','Library page','Note'],
 [[x['id'],x['name'],x['group'],x['first'],x['recheck'],RES.get(x['result'],x['result']),x.get('quality',''),x.get('listed_website',''),x.get('website_used',''),x.get('website_source',''),x.get('library_url',''),x.get('note','')] for x in rc],[8,40,20,20,20,30,8,30,30,40,40,50])
import csv as _csv
_ch=list(_csv.reader(open('/srv/libra/india/score_changes_v34.csv',encoding='utf-8')))
sheet('Score changes 3.4',['Key','Institution','Peer group','Score 3.3','Score 3.4','Change','Place 3.3','Place 3.4','Group size 3.4','Band 3.3','Band 3.4','Linked library pages read','Items newly evidenced'],
 [[*r[:3],float(r[3]),float(r[4]),float(r[5]),int(r[6]),int(r[7]),int(r[8]),r[9],r[10],int(r[11]),r[12]] for r in _ch[1:]],[9,44,22,10,10,9,10,10,10,12,12,12,40])
_I=json.load(open('/srv/libra/india/subcrawl/index.json'))
sheet('Pages read',['Key','Institution','Page','Link text on the library page','HTTP status','Characters','Used','Captured (UTC)'],
 [[l['key'],l['name'],l['url'],'(main library page)','200',l['chars'],'yes',l['captured']] for l in d['libraries']]+
 [[k,next(l['name'] for l in d['libraries'] if l['key']==k),r['final'],r['anchor'],str(r['status']),r['chars'],'yes' if r['final'] in next(l['pages_read'] for l in d['libraries'] if l['key']==k) else 'no',r['utc']] for k,v in _I.items() if any(l['key']==k for l in d['libraries']) for r in v],[9,40,60,30,10,10,8,20])

def _n(v):
    try: return float(v) if '.' in v else int(v)
    except Exception: return v
_c5=list(_csv.reader(open('/srv/libra/india/score_changes_v35.csv',encoding='utf-8')))
sheet('Score changes 3.5',['Key','Institution','Peer group','Score 3.4','Score 3.5','Change','Place 3.4','Place 3.5','Group size 3.5','Band 3.4','Band 3.5','Items newly evidenced'],
 [[*r[:3],*[_n(x) for x in r[3:9]],r[9],r[10],r[11]] for r in _c5[1:]],[9,44,22,10,10,9,10,10,10,12,12,40])
_au=list(_csv.reader(open('/srv/libra/india/library_audit_v35.csv',encoding='utf-8')))
sheet('Library audit 3.5',['Key','Institution','Library','Peer group','State','Status','Scored page','Pages read 3.4','Pages read 3.5','Library home pages','Portal pages','Other library pages','Rendered pages','Audit notes','Items newly evidenced','M9 conferences','M10 associations','Score 3.4','Score 3.5','Band 3.4','Band 3.5','Place 3.4','Place 3.5','Group size'],
 [[*r[:7],*[_n(x) for x in r[7:13]],*r[13:17],_n(r[17]),_n(r[18]),r[19],r[20],_n(r[21]),_n(r[22]),_n(r[23])] for r in _au[1:]],[9,40,30,20,16,14,40,8,8,8,8,8,8,40,30,8,8,8,8,11,11,8,8,8])
_ne=list(_csv.reader(open('/srv/libra/india/new_marks_evidence_v35.csv',encoding='utf-8')))
sheet('New evidence 3.5',['Key','Institution','Item','Page','Excerpt'],_ne[1:],[9,40,8,50,90])
sheet('Association hosts',['Key','Institution','Event hosted','Source','Note'],
 [[h['key'],next((l['name'] for l in d['libraries'] if l['key']==h['key']),next((r['name'] for r in d['register'] if r['id']==h['key']),'')),h['event'],h['source'],h.get('note','scored; M10 given with this source')] for h in d['association_hosts']],[9,40,70,50,40])
_I2=json.load(open('/srv/libra/india/subcrawl2/index.json'))
wb['Pages read'].append  # rows added below
for k,v in _I2.items():
    L_=next((l for l in d['libraries'] if l['key']==k),None)
    if not L_: continue
    for r in v:
        wb['Pages read'].append([k,L_['name'],r['final'],r['anchor']+' ['+r['kind'].replace('_',' ')+(', rendered' if r.get('rendered') else '')+']',str(r['status']),r.get('render_chars') or r['chars'],'yes' if r['final'] in L_['pages_read'] else 'no',r['utc']])
wb.save('/srv/libra/india/LIBRA_India_2026.xlsx');print('saved',len(L),len(ev),len(d['register']))
