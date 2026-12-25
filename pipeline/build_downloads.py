import json,csv,hashlib,os,shutil,zipfile,datetime
from openpyxl import load_workbook
S='/srv/libra/glpir-site/data';O=S+'/downloads';shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
d=json.load(open(S+'/libra.json'));V=(d.get('revision') or {}).get('id') or d['framework']['version'];CAP=d['captured']
wb=load_workbook('/srv/libra/india/LIBRA_India_2026.xlsx')
CSV=[('Data dictionary','data_dictionary.csv','Data dictionary','Meaning of every column in the main tables'),
 ('Libraries','libraries_scores.csv','Libraries and scores',f"{len(d['libraries'])} scored libraries: place in peer group, score, band, {len(d['core'])} dimension scores (D11 library staff included), page address, capture time, map position, stated holdings"),
 ('Evidence','evidence_marks.csv','Evidence marks','Every check for every library (1 found, 0 not found, N/A not applicable) with the matching excerpt'),
 ('User feedback','user_feedback.csv','User-feedback signals',f"Context layer, not weighted: feedback channel (U6), library testimonials, suggestion service, survey results and external-rating status for the {len(d['libraries'])} scored libraries"),
 ('Register','register.csv',f"Register of {len(d['register'])} institutions",'All listed government institutions with status, score where scored, website, library page and map position'),
 ('Framework','framework_criteria.csv','Framework criteria','Every check with Hindi label, weight, standard basis and the text pattern used'),
 ('Findings','findings.csv','Findings','Each finding as measure, value, denominator, method and how to reproduce it'),
 ('Peer groups','peer_groups.csv','Peer-group summary','Listed, scored, mean, median and highest score by peer group'),
 ('States','states.csv','State summary','States with ten or more scored libraries'),
 ('Item statistics','item_statistics.csv','Item statistics',f"Prevalence and corrected item-total correlation for the {len(d['core_items'])} core checks, by peer group"),
 ('Validation','validation.csv','Validation','Coverage, reliability, hand audit and NIRF criterion checks'),
 ('Berlin Principles','berlin_principles.csv','Berlin Principles self-assessment','The 16 principles with status and how each is met'),
 ('Corrections','data_corrections.csv','Corrections log',f"{len(d['data_corrections'])} corrections (versions 3.1 to 4.0.1) with before, after and reason"),
 ('Re-check','recheck_register.csv','Re-check register',f"{d['recheck']['checked']} institutions whose websites did not answer at first capture, with both check times, result, website used and its source"),
 ('Score changes 3.4','score_changes_v34.csv','Score changes in release 3.4',"Every library whose score changed when linked library pages were read, with old and new score, place and the checks added"),
 ('Score changes 3.5','score_changes_v35.csv','Score changes in release 3.5',"Every library with its 3.4 and 3.5 score, place and band and the checks newly evidenced in the 3.5 re-read (blank 3.4 values: library added in 3.5)"),
 ('Library audit 3.5','library_audit_v35.csv','Library-by-library audit 3.5',"For every scored library: pages read in 3.4 and 3.5, library home, portal and rendered pages, audit notes, M9 and M10, and score, band and place before and after"),
 ('New evidence 3.5','new_marks_evidence_v35.csv','New evidence 3.5',"Every mark newly found in release 3.5 with the page address and the matching excerpt"),
 ('Association hosts','association_hosts.csv','ILA and CALIBER hosts',"Institutions recorded as hosts of the ILA annual conference or the INFLIBNET CALIBER convention, 2016 to 2027, with the source document"),
 ('Pages read','pages_read.csv','Pages read',"Every library page read for each scored library (main page and up to 12 linked library pages)"),
 ('Parameter heads','parameter_heads_and_improvement_plan.csv','Parameter heads and improvement plan','Five NIRF-style parameter heads for every library (regrouped dimensions, weights unchanged) and every unmet check with the marks it would add'),
 ('NIRF-linked indicators','nirf_linked_indicators.csv','NIRF-linked indicators','Six indicators taken from NIRF sub-parameters, read on the same pages for every library, with the matching excerpt; reported, not weighted'),
 ('NIRF mapping','nirf_mapping.csv','NIRF mapping','How NIRF parameters were mapped, which were adopted, which were not and why'),
 ('Social engagement','social_engagement.csv','Social media accounts','Every social media link on the pages read, classed as library or institution account, with YouTube and X figures where readable without login (24 Dec 2026)'),
 ('Engagement index','engagement_index.csv','Engagement and Outreach Index','EOI (0 to 100) for every library with its eight components, peer-group place, LIBRA score and NIRF 2025 ranks; shown beside the score, not weighted'),
 ('NIRF context','nirf_context.csv','NIRF context','Mean LIBRA score of libraries in NIRF-ranked and unranked institutions by peer group, with permutation p and Spearman rho; context only'),
 ('Checklist','self_check_template.csv','Self-check template','Academic library checklist; enter 1 where the service is shown (formulas work when opened in a spreadsheet)')]
files=[]
def add(fn,fmt,title,desc): files.append(dict(file=fn,format=fmt,title=title,desc=desc))
shutil.copy('/srv/libra/india/LIBRA_India_2026.xlsx',O+'/LIBRA_India_2026.xlsx')
add('LIBRA_India_2026.xlsx','Excel','Complete workbook','All tables in one workbook ('+str(len(wb.sheetnames))+' sheets), with filters, frozen headers and a self-check sheet with live formulas')
for docx,t,ds in [('LIBRA_India_Findings_and_Data_Report.docx','Findings and data report','Principal findings with the tables needed to check them, peer-group leaders, state summary, corrections and limitations'),('LIBRA_India_method_and_coverage.docx','Method and coverage note','Purpose, coverage, criteria, procedure, validation, Berlin Principles, map, limitations, audit and findings')]:
    shutil.copy('/srv/libra/india/docx/'+docx,O+'/'+docx); add(docx,'Word',t,ds)
for sh,fn,t,ds in CSV:
    ws=wb[sh]
    with open(O+'/'+fn,'w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f)
        for r in ws.iter_rows(values_only=True):
            if all(v is None for v in r): continue
            w.writerow(['' if v is None else v for v in r])
    add(fn,'CSV',t,ds)
shutil.copy(S+'/libra.json',O+'/libra_full_data.json');add('libra_full_data.json','JSON','Complete portal data','Everything the portal shows, in one machine-readable file')
RS={l['key']:l for l in d['libraries']}
feat=[]
for r in d['register']:
    g=r['geo'];l=RS.get(r['id'])
    feat.append({'type':'Feature','geometry':{'type':'Point','coordinates':[g['lon'],g['lat']]},'properties':{'id':r['id'],'name':r.get('name_display',r['name']),'state':r['state'],'peer_group':r['type'],'funding':r['funding'],'status':r['status'],'score':l['TSC'] if l else None,'band':l['band'] if l else None,'position_source':g.get('geo_src'),'approximate':bool(g.get('approx')),'state_level_only':bool(g.get('state_only'))}})
json.dump({'type':'FeatureCollection','name':'LIBRA India register v'+V,'features':feat},open(O+'/libra_register_points.geojson','w'),ensure_ascii=False)
add('libra_register_points.geojson','GeoJSON','Map positions',f"{len(d['register'])} institutions as points (WGS 84) with status, score and position source")
shutil.copy('/srv/libra/india/LIBRA_India_method_and_coverage.md',O+'/LIBRA_India_method_and_coverage.md');add('LIBRA_India_method_and_coverage.md','Markdown','Method note (plain text)','The method and coverage note as plain Markdown')
src=open('/srv/libra/india/insights.py').read().replace("/srv/libra/glpir-site/data/libra.json","libra_full_data.json").replace("/srv/libra/india/insights.json","findings_recomputed.json")
open(O+'/compute_findings.py','w').write('# Recomputes every finding from libra_full_data.json (Python 3 + numpy). Output: findings_recomputed.json\n'+src)
add('compute_findings.py','Python','Findings computation script','Recomputes every finding from the JSON file with a fixed random seed (2026); run: python3 compute_findings.py')
# ---- release 3.7: research-ready extracts ----
import openpyxl as _ox
from openpyxl.styles import Font as _F
ITEMS=[(dd['id'],i['id'],i['label']) for dd in d['core'] for i in dd['items']]+[('Module',i['id'],i['label']) for i in d['modules']['Academic']]
SLUGS={'Technology institutes':'technology','Management institutes':'management','Medical institutes':'medical','Specialised institutes':'specialised','Central universities':'central_universities','State universities':'state_universities'}
def _nirfo(l):
    o=[x for x in (l.get('nirf') or []) if x['list']=='Overall'];return o[0]['rank'] if o else ''
HEAD=['Library ID','Institution','Short name','Library','State','Funding','Peer group','Library URL','Score (TSC)','Core (CSI)','Module (TMI)','Band','Place in peer group','Scored peers','Percentile in group',f'Checks met (of {len(ITEMS)})']+[x['id']+' '+x['name']+' (%)' for x in d['core']]+[h['id']+' '+h['name'] for h in d['heads']]+['N1','N2','N3','N4','N5','N6','EOI','EOI place in group','NIRF 2025 Overall rank','NIRF 2025 lists']+[i+' '+lab for _,i,lab in ITEMS]
def _row(l):
    e=l.get('engagement') or {}
    return [l['key'],l['name'],l.get('short',''),l.get('library',''),l['state'],l.get('funding',''),l['type'],l.get('url',''),l['TSC'],l['CSI'],l['TMI'],l['band'],l['rank'],l['n'],l.get('pct',''),sum(1 for _,i,_x in ITEMS if l['marks'].get(i))]+[l['dims'][x['id']] for x in d['core']]+[(l.get('heads') or {}).get(h['id'],'') for h in d['heads']]+[(l.get('nirf_ind') or {}).get(k,'') for k in ['N1','N2','N3','N4','N5','N6']]+[e.get('EOI',''),e.get('rank',''),_nirfo(l),'; '.join(f"{x['list']} {x['rank']}" for x in (l.get('nirf') or []))]+[1 if l['marks'].get(i) else 0 for _,i,_x in ITEMS]
XW=_ox.Workbook();XW.remove(XW.active)
ws=XW.create_sheet('About');[ws.append(r) for r in [['LIBRA India, release '+V],['Evidence captured',CAP],['One sheet per peer group; one row per library; places are within the group.'],['Score = 0.75 x Core + 0.25 x Module. Values copied from libra_full_data.json without change.']]]
for g in d['type_order']:
    L=sorted([l for l in d['libraries'] if l['type']==g],key=lambda l:(l['rank'],-l['TSC'],l['name']))
    fn=f"libraries_{SLUGS[g]}.csv"
    with open(O+'/'+fn,'w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f);w.writerow(HEAD);[w.writerow(_row(l)) for l in L]
    add(fn,'CSV',f'{g}: libraries',f'{len(L)} libraries of this peer group in order of place, with score, dimensions, parameter heads, NIRF-linked indicators, EOI, NIRF 2025 context and all 67 checks')
    ws=XW.create_sheet(g[:31]);ws.append(HEAD);[ws.append(_row(l)) for l in L]
    for c in ws[1]: c.font=_F(bold=True)
    ws.freeze_panes='C2';ws.auto_filter.ref=ws.dimensions
XW.save(O+'/libraries_by_peer_group.xlsx')
add('libraries_by_peer_group.xlsx','Excel','Libraries by peer group (workbook)','One sheet per peer group with the same columns as the peer-group CSV files, filters and frozen headers')
with open(O+'/checks_long.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(['Library ID','Institution','Peer group','State','Dimension','Check','Criterion','Met (1/0)','Source excerpt'])
    for l in sorted(d['libraries'],key=lambda l:(d['type_order'].index(l['type']),l['rank'],l['name'])):
        for dim,i,lab in ITEMS:
            w.writerow([l['key'],l['name'],l['type'],l['state'],dim,i,lab,1 if l['marks'].get(i) else 0,(l.get('evidence') or {}).get(('Core:' if dim!='Module' else l['module']+':')+i,'')])
add('checks_long.csv','CSV','All checks, long format',f"One row per library and check ({len(d['libraries'])} x {len(ITEMS)} rows) with the matching excerpt; for pivot tables, R or Python")
for fn,t,ds in [('score_changes_v39.csv','Score changes in release 3.9','Score, place and band of every library in releases 3.8 and 3.9, with the checks newly evidenced'),('new_marks_evidence_v39.csv','New marks in release 3.9','Each check newly credited in release 3.9 with the page and the text that supports it')]:
    import codecs; open(O+'/'+fn,'w',encoding='utf-8-sig').write(open('/srv/libra/india/v38/'+fn,encoding='utf-8').read()); add(fn,'CSV',t,ds)
for fn,t,ds in [('score_changes_v40.csv','Score changes in release 4.0','Score, place and band of every library in releases 3.9 and 4.0, with the checks newly evidenced'),('new_marks_evidence_v40.csv','New marks in release 4.0','Each check newly credited in release 4.0 with the page or library document and the text that supports it'),('global_benchmark_v40.csv','Global reference benchmark','Checks seen at five reference research libraries outside India (MIT, Cambridge, Toronto, UCLA, HKU), the global must-haves (met by at least 4 of 5) and the share of Indian libraries meeting each check')]:
    open(O+'/'+fn,'w',encoding='utf-8-sig').write(open('/srv/libra/india/v40/'+fn,encoding='utf-8').read()); add(fn,'CSV',t,ds)
for _z in os.listdir(O):
    if _z.startswith('LIBRA_India_v') and _z.endswith('_all_files.zip') and _z!=f'LIBRA_India_v{V}_all_files.zip': os.remove(O+'/'+_z)
readme=f"""LIBRA India: Service Quality Ranking of Government Libraries in India
A service-quality measurement based on public evidence of library services.
Release {V} (criteria version {d['framework']['version']}). Evidence captured {CAP}. Portal: https://YOUR-USERNAME.github.io/libra-india
Independent research prototype (pilot assessment); not an official government ranking.

Files
""" + '\n'.join(f"  {x['file']}  [{x['format']}]  {x['desc']}" for x in files) + f"""

Notes
  CSV files are UTF-8 with a byte-order mark so that Excel shows Hindi text correctly.
  Scores are comparable only within a peer group. Unscored institutions are never zero.
  Holdings are reported as stated on library pages and are never scored.
  Academic libraries only. Each library is read on its main page, the library home above it, its own e-library portal (even on another domain) and up to 12 of its own linked pages, by one rule for all libraries; pages that need a browser are rendered first. Marks found on any page other than the main page carry its address.\n  Release 3.5 adds two outreach checks (M9 conferences or seminars organised by the library; M10 professional association engagement such as ILA, IASLIC and CALIBER), 18 libraries found by a register re-check, and a library-by-library audit table.
  Release 3.6: social media accounts, user feedback on every page read and NIRF 2025 context form a separate Engagement and Outreach Index. It is shown beside the LIBRA score and is not added to it; NIRF ranks are not weighted.
  Release 3.7: the portal adds a Compare page (#/compare), a Better services page (#/improve) and a file builder on the Data page; libraries_<group>.csv, libraries_by_peer_group.xlsx and checks_long.csv are research-ready extracts. No score changed.
  Release 3.8: a Good practice page (#/practice) compares the top tenth of each peer group with the rest on seven habits, and a pilot service desk (#/desk) records reader problems in the browser. Neither changes any score.
  Release 3.9: each library is read on up to six further linked service pages of its own site; the training check IL3 is widened; two checks are added, E1 (user interaction and engagement evidenced, online or offline) and I6 (library virtual tour, makerspace, innovation lab or learning commons). Marks are only added from published text; see score_changes_v39.csv and new_marks_evidence_v39.csv.
  Release 4.0: library documents (handbooks, annual reports, rules, policies, staff and committee lists) linked from the pages read are read for every library under one rule; Q1 and I6 recognise two further wordings; a global reference benchmark of five research libraries outside India marks the checks met by at least four of them as global must-haves (not scored or ranked); each profile offers a live re-check that does not change the published score. Marks are only added; weights are unchanged.
  Release 4.0.1 (24 Dec 2026): data audit before public release. Four omitted Institutes of National Importance added (verification pending), one non-academic body removed, malformed or wrong website addresses corrected, duplicate and merged UGC listings flagged, map positions outside their state re-geocoded, and a verification level, establishment year (Institutes only, Wikipedia list) and UGC status added to each record. Scores and places are unchanged. See data_corrections.csv.
  Score planner: each library profile on the portal (#/library/<id>?tab=planner) recalculates score, band and place when a missing check is ticked, with the published formula; it reproduces all 423 published scores exactly. A projection is not a score.
  A score records what a library publishes on its website. It does not measure the skill or experience of staff.
  Right of reply: a library may submit public pages that show services the reading missed (portal, #/reply). Accepted evidence is applied at the next capture under the same rule and logged.
  Map boundaries: DataMeet (CC BY 4.0). Postal positions: GeoNames (CC BY 4.0). Place search: OpenStreetMap contributors (ODbL).

Verifying the files
  Each file has a SHA-256 checksum in SHA256SUMS.txt.
  Linux or macOS:  sha256sum -c SHA256SUMS.txt     (macOS: shasum -a 256 -c SHA256SUMS.txt)
  Windows PowerShell:  Get-FileHash .\\register.csv -Algorithm SHA256

"""
open(O+'/README.txt','w').write(readme);add('README.txt','Text','Read me','What each file holds and how to verify checksums')
for x in files:
    p=O+'/'+x['file'];x['bytes']=os.path.getsize(p);x['sha256']=hashlib.sha256(open(p,'rb').read()).hexdigest()
open(O+'/SHA256SUMS.txt','w').write(''.join(f"{x['sha256']}  {x['file']}\n" for x in files))
Z=f'LIBRA_India_v{V}_all_files.zip'
with zipfile.ZipFile(O+'/'+Z,'w',zipfile.ZIP_DEFLATED) as z:
    for x in files: z.write(O+'/'+x['file'],x['file'])
    z.write(O+'/SHA256SUMS.txt','SHA256SUMS.txt')
zb=os.path.getsize(O+'/'+Z);zs=hashlib.sha256(open(O+'/'+Z,'rb').read()).hexdigest()
json.dump({'version':V,'release':V,'captured':CAP,'built':datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),'zip':{'file':Z,'bytes':zb,'sha256':zs},'corrections':len(d['data_corrections']),'files':files},open(O+'/manifest.json','w'),ensure_ascii=False,indent=1)
for x in files: print(x['format'],x['file'],x['bytes'])
print(Z,zb)
