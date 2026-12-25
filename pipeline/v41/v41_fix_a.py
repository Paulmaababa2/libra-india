# Release 4.0 audit corrections (data revision 4.0.1). Every change is logged in D['data_corrections'].
import json,re,collections
D=json.load(open('/srv/libra/india/v41/libra_pre41.json'))
G=json.load(open('/srv/libra/verify/v41/geo2.json'))
R=D['register'];RI={r['id']:r for r in R};LI={l['key']:l for l in D['libraries']}
C=D['data_corrections'];DATE='24 Dec 2026'
def log(i,name,field,old,new,why): C.append([i,name,field,old,new,why])
def setf(i,field,new,why):
    r=RI[i];old=r.get(field,'');r[field]=new;log(i,r['name'],{'website':'Website address','status':'Status','name':'Name','name_display':'Display name'}.get(field,field),old if isinstance(old,str) else json.dumps(old),new,why)
S_NR24='Website not reachable (checked 24 Dec 2026)'
S_PEND='Verification pending: corrected website found, library not yet assessed'
S_NEW='Verification pending: added in the 4.0 audit, library not yet assessed'
S_403='Website refuses automated access (checked 24 Dec 2026)'
S_DUP='Duplicate listing: former name of IIEST Shibpur (in0729), still listed by UGC'
S_MRG='Listed by UGC, now the Faculty of Dental Sciences of KGMU (in0299)'
S_NOW='No website in the official list'
# 1 names with double spaces
for i in ['in0276','in0277','in0278']: setf(i,'name',re.sub(r'\s+',' ',RI[i]['name']),'Double space removed from the name as published in the UGC list')
# 2 invalid website values in the UGC list
for i in ['in0128','in0214','in0356','in0372','in0374','in0555']:
    r=RI[i];r['listed_website']=r['website'];setf(i,'website','',f'The UGC list gives "{r["listed_website"].replace("http://","")}" instead of an address; recorded as not available')
    setf(i,'status',S_NOW,'No address in the official list, so the institution was never reachable; reported as having no listed website')
    r['library_url']=''
RI['in0353']['listed_website']=RI['in0353']['website'];setf('in0353','website','http://mpsvvujjain.org','The UGC list repeats "http://"; corrected address answered HTTP 403 on 24 Dec 2026')
setf('in0353','status',S_403,'The earlier "not reachable" result came from the malformed address')
RI['in0422']['listed_website']=RI['in0422']['website'];setf('in0422','website','https://www.uhsr.ac.in/','The UGC list contains a stray quotation mark; corrected address answered HTTP 200 on 24 Dec 2026 and links to /library')
setf('in0422','status',S_PEND,'The earlier "not reachable" result came from the malformed address; to be read at the next full capture so it is assessed to the same depth as other libraries')
# 3 wrong websites in the UGC list
RI['in0189']['listed_website']=RI['in0189']['website'];setf('in0189','website','http://www.rmlnlu.ac.in/','The UGC list gives the address of Dr. Ram Manohar Lohia Awadh University (in0187); rmlnlu.ac.in is the address used by the university and its librarian (Madhu Limaye Library)')
setf('in0189','status',S_NR24,'Previously treated as a second listing of in0187 because of the wrong address; the correct address did not answer on 24 Dec 2026')
RI['in0445']['listed_website']=RI['in0445']['website'];setf('in0445','website','https://www.rgukt.ac.in/','The UGC list gives rgukt.in, the address of RGUKT Andhra Pradesh (in0444); rgukt.ac.in (Basar, Telangana) answered HTTP 200 on 24 Dec 2026 and links to /library/')
setf('in0445','status',S_PEND,'The earlier result was based on the Andhra Pradesh site')
setf('in0521','status',S_DUP,'Bengal Engineering and Science University (2005-2014) became IIEST Shibpur under the NIT, Science Education and Research (Amendment) Act 2014; the institution is already on the register as in0729')
setf('in0536','status',S_MRG,'The UGC list gives the KGMU address; KGMU publishes a Faculty of Dental Sciences (kgmu.org/dental_education.php). Partially verified')
# 4 display names for shared names
for i,d,why in [('in0063','Agriculture University, Jodhpur','Name shared with in0064; city from the official address aujodhpur.ac.in'),('in0064','Agriculture University, Kota','Name shared with in0063; city from the official address aukota.org'),
                ('in0172','Dr. B. R. Ambedkar University (Andhra Pradesh)','Name shared with other institutions on the register'),('in0174','Dr. B.R Ambedkar Open University (Andhra Pradesh)','Name shared with in0178'),('in0178','Dr. B.R. Ambedkar Open University (Telangana)','Name shared with in0174')]:
    setf(i,'name_display',d,why)
# 5 map positions
for i,g in G.items():
    if i.startswith('NEW') or not g.get('hit'): continue
    if i=='in0735': continue
    r=RI[i];old=f"{r['geo']['lat']},{r['geo']['lon']} ({r['geo'].get('geo_src','')})"
    lat,lon,dn=g['hit'];src=g['src'] if g['src']!='OpenStreetMap' else 'OpenStreetMap: '+dn[:110]
    r['geo']={'lat':round(lat,4),'lon':round(lon,4),'geo_src':src}
    if src.startswith('Town'): r['geo']['approx']=True
    log(i,r['name'],'Map position',old,f"{round(lat,4)},{round(lon,4)} ({src})",'Audit of 24 Dec 2026: position outside the listed state, at another institution, or state-level only')
    if i in LI: LI[i]['geo']=dict(r['geo'])
# 6 out of scope
iac=RI.pop('in0735');R.remove(iac);D.setdefault('removed_v41',[]).append([iac['id'],iac['name'],iac['state'],'Removed: an arbitral institution, not an academic institution; LIBRA India covers academic libraries only'])
log('in0735',iac['name'],'Register','listed','removed','Not an academic institution (arbitration centre); outside the academic scope')
# 7 missing Institutes of National Importance
src='Wikipedia, Institutes of National Importance (list follows Ministry of Education notifications); website from Wikidata unless stated; added in the 4.0 audit, accessed 2026-12-24'
for nid,name,state,web,gk,note in [('in0758','All India Institute of Medical Sciences, Jodhpur','Rajasthan','http://aiimsjodhpur.edu.in/','NEW_AIIMSJ','Address from Wikidata (Q15177602); did not answer on 24 Dec 2026'),
                                  ('in0759','Institute of Teaching and Research in Ayurveda, Jamnagar','Gujarat','https://itra.edu.in/','NEW_ITRA','itra.edu.in answered HTTP 200 once on 24 Dec 2026; Wikidata gives ayurveduniversity.edu.in, the former Gujarat Ayurved University address')]:
    lat,lon,dn=G[gk]['hit'];gs=G[gk]['src'] if G[gk]['src']!='OpenStreetMap' else 'OpenStreetMap: '+dn[:110]
    rec={'id':nid,'name':name,'state':state,'type':'Medical institutes','funding':'Central Government','website':web,'geo':{'lat':round(lat,4),'lon':round(lon,4),'geo_src':gs},'library_url':'','status':S_NEW,'checked':'2026-12-24T17:40:00Z','source':src,'recheck_note':note}
    if gs.startswith('Town'): rec['geo']['approx']=True
    R.append(rec);RI[nid]=rec;log(nid,name,'Register','not listed','added','Listed among the 173 Institutes of National Importance but missing from the register (extraction omission)')
assert len({r['id'] for r in R})==len(R)
# 8 record verification level
READ={'Scored','No library page found from the homepage','Page found was not about the library','Library page too short to judge (under 1,500 characters)','Only the institution homepage was reachable','Page found was a departmental library, not the central library',S_PEND,S_403,'Library site refuses access from outside India (checked 24 Dec 2026)'}
for r in R:
    off=r['source'].startswith('UGC') or 'IISc' in r['name'] or r['source'].startswith('Earlier')
    if r['status'] in (S_DUP,S_MRG,S_NEW): v='Verification pending'
    elif r['status'] in READ and off: v='Verified'
    elif r['status'] in READ or off: v='Partially verified'
    else: v='Verification pending'
    r['verification']=v
D['verification_def']={'Verified':'Name, state and type taken from an official list (UGC) and the official website answered when checked.','Partially verified':'Either listed in an official list but the website did not answer or is not given, or taken from a secondary list (Institutes of National Importance, compiled from Ministry notifications) and the website answered.','Verification pending':'Secondary list only and the website did not answer, newly added records, or records flagged as duplicate or merged.'}
# 9 recompute coverage, type counts, stats
D['coverage']=dict(collections.Counter(r['status'] for r in R))
lc=collections.Counter(r['type'] for r in R)
for t in D['type_summary']: t['listed']=lc[t['type']]
new=[]
for s in D['stats']:
    m=re.match(r'(\w+ \w+) scored \(of \d+ listed\)',s[0])
    if s[0]=='Government institutions listed': s=[s[0],len(R)]
    elif m: s=[f"{m.group(1)} scored (of {lc[m.group(1)]} listed)",s[1]]
    new.append(s)
D['stats']=new
D['revision']={'id':'4.0.1','date':'2026-12-24','note':'Audit corrections to the register (names, addresses, statuses, map positions, two missing Institutes of National Importance added, one non-academic body removed). Scores and ranks are unchanged.','corrections_added':len(C)-56}
json.dump(D,open('/srv/libra/glpir-site/data/libra.json','w'),ensure_ascii=False,separators=(',',':'))
print('register',len(R),'corrections',len(C),'added',len(C)-56);print(D['coverage']);print(dict(lc));print(collections.Counter(r['verification'] for r in R))
