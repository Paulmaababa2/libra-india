import json,csv,hashlib,os,shutil,zipfile,datetime
from openpyxl import load_workbook
S='/srv/libra/glpir-site/data';O=S+'/downloads';shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
d=json.load(open(S+'/libra.json'));V=d['framework']['version'];CAP=d['captured']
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
 ('Corrections','data_corrections.csv','Corrections log',f"{len(d['data_corrections'])} corrections (versions 3.1 to 3.4) with before, after and reason"),
 ('Re-check','recheck_register.csv','Re-check register',f"{d['recheck']['checked']} institutions whose websites did not answer at first capture, with both check times, result, website used and its source"),
 ('Score changes 3.4','score_changes_v34.csv','Score changes in release 3.4',"Every library whose score changed when linked library pages were read, with old and new score, place and the checks added"),
 ('Pages read','pages_read.csv','Pages read',"Every library page read for each scored library (main page and up to 12 linked library pages)"),
 ('Parameter heads','parameter_heads_and_improvement_plan.csv','Parameter heads and improvement plan','Five NIRF-style parameter heads for every library (regrouped dimensions, weights unchanged) and every unmet check with the marks it would add'),
 ('NIRF-linked indicators','nirf_linked_indicators.csv','NIRF-linked indicators','Six indicators taken from NIRF sub-parameters, read on the same pages for every library, with the matching excerpt; reported, not weighted'),
 ('NIRF mapping','nirf_mapping.csv','NIRF mapping','How NIRF parameters were mapped, which were adopted, which were not and why'),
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
readme=f"""LIBRA India: Service Quality Ranking of Government Libraries in India
A service-quality measurement based on public evidence of library services.
Release 3.4 (criteria version {V}). Evidence captured {CAP}. Portal: https://YOUR-USERNAME.github.io/libra-india
Independent research prototype (pilot assessment); not an official government ranking.

Files
""" + '\n'.join(f"  {x['file']}  [{x['format']}]  {x['desc']}" for x in files) + f"""

Notes
  CSV files are UTF-8 with a byte-order mark so that Excel shows Hindi text correctly.
  Scores are comparable only within a peer group. Unscored institutions are never zero.
  Holdings are reported as stated on library pages and are never scored.
  Release 3.4 covers academic libraries only. Each library is read on its main page and on up to 12 of its own linked pages, by one rule for all libraries; marks found on a linked page carry its address.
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
json.dump({'version':V,'release':'3.4','captured':CAP,'built':datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),'zip':{'file':Z,'bytes':zb,'sha256':zs},'corrections':len(d['data_corrections']),'files':files},open(O+'/manifest.json','w'),ensure_ascii=False,indent=1)
shutil.copy('/srv/libra/india/LIBRA_India_method_and_coverage.md',S+'/LIBRA_India_method_and_coverage.md')
for x in files: print(x['format'],x['file'],x['bytes'])
print(Z,zb)
