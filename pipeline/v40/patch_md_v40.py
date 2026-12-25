import json,re,csv
D=json.load(open('/srv/libra/glpir-site/data/libra.json')); L=D['libraries']; TS={t['type']:t for t in D['type_summary']}
S=dict((a,b) for a,b in D['stats'])
f1=lambda v:f"{v:.1f}"
def top(g,k): return sorted([l for l in L if l['type']==g],key=lambda l:(l['rank'],l['name']))[:k]
rep='/srv/libra/india/LIBRA_India_Findings_and_Data_Report.md'; met='/srv/libra/india/LIBRA_India_method_and_coverage.md'
t=open(rep,encoding='utf-8').read()
t=t.replace('**Version 3.9. Evidence captured 2026-12-23, further service pages read 2026-12-24;','**Version 4.0. Evidence captured 2026-12-23, further service pages and library documents read 2026-12-24;')
# section 3 table
rows=['| '+' | '.join([g,str(TS[g]['listed']),str(TS[g]['n']),f1(TS[g]['mean_CSI']),f1(TS[g]['mean_TMI']),f1(TS[g]['mean_TSC']),f1(TS[g]['median_TSC']),f1(TS[g]['max_TSC'])])+' |' for g in D['type_order']]
t=re.sub(r'(\| Peer group \| Listed \| Scored \| Mean core \| Mean module \| Mean score \| Median \| Highest \|\n\|---\|---\|---\|---\|---\|---\|---\|---\|\n)((?:\|[^\n]*\n)+)',lambda m:m.group(1)+'\n'.join(rows)+'\n',t,count=1)
rows=[f"| {g} | {l['rank']} of {l['n']} | {l['name']} | {l['state']} | {f1(l['TSC'])} | {l['band']} |" for g in D['type_order'] for l in top(g,5)]
t=re.sub(r'(\| Peer group \| Place \| Institution \| State \| Score \| Band \|\n\|---\|---\|---\|---\|---\|---\|\n)((?:\|[^\n]*\n)+)',lambda m:m.group(1)+'\n'.join(rows)+'\n',t,count=1)
ch=list(csv.reader(open('/srv/libra/india/v40/score_changes_v40.csv',encoding='utf-8')))[1:]
up=sum(1 for c in ch if float(c[5])>0); dn=sum(1 for c in ch if float(c[5])<0); same=len(ch)-up-dn
mk=list(csv.reader(open('/srv/libra/india/v40/new_marks_evidence_v40.csv',encoding='utf-8')))[1:]
nl=len({m[0] for m in mk}); ND=S['Release 4.0: library documents (PDF) read']; NDL=S['Release 4.0: libraries with a library document read']; NSC=S['Release 4.0: linked documents with no text layer (scanned, not read)']
G=D['global_ref']; iit=[c for c in ch if c[0]=='in0585'][0]
refs='; '.join(f"{r['name']} ({r['pages_read']} pages)" for r in G['refs'])
sec=f"""## {{n}}. Release 4.0: library documents and a global reference benchmark

A review of the Indian Institute of Technology Delhi profile questioned why basic provision such as INFLIBNET services and a library committee was listed as not yet seen. The library's own documents showed that several of these were published but sat in PDF files rather than on web pages: the Library Handbook 2025 refers to theses being made available at Shodhganga@INFLIBNET Centre, the staff page lists the Advisory Committee for Library, and the 2024 best-practice document lists a Virtual Library Tour. The same review showed that no published statement could be found for an NDLI link, an open-access deposit policy, a citizen's charter or service standards, staff qualifications or staff strength.

From this release, PDF documents linked from the pages already read are read for every library under one rule. A document counts only when its address or link text names the library, it mentions the library at least twice, and it is not a vendor manual, title list, prospectus, form or institution-wide regulation. In documents only checks that such documents record are tested (governance, staffing, national services, programmes, opening hours and plagiarism service), with stricter context so that passing mentions are not counted. {ND} documents were read for {NDL} libraries; {NSC} linked documents were scanned images without a text layer and were not read, since no OCR is used. Check Q1 now also recognises the wording 'Advisory Committee for the Library', and check I6 a 'Virtual Library Tour', on all pages read.

In total {len(mk)} checks were newly evidenced for {nl} libraries; {up} scores rose and none fell. IIT Delhi moved from {iit[3]} to {iit[4]} and remains first of {iit[8]} technology institutes.

A global reference benchmark was added. Five research libraries outside India were read on their home page and up to 30 linked service pages on their own sites, with the same patterns as Indian libraries: {refs}. They are not scored or ranked. A check met by at least four of the five is treated as a global must-have ({len(G['must'])} checks); India-specific checks (INFLIBNET, ONOS and N-LIST, NDLI, Shodhganga, Hindi content, Indian professional bodies, Indian qualifications and question-paper archives) are not applicable. Even these libraries seldom publish a citizen's charter or service standards ({G['count']['Q2']} of 5), an open-access deposit policy on the library site ({G['count']['RV5']} of 5) or staff strength ({G['count']['S6']} of 5). Each profile now lists global must-haves not yet seen first and other provision second, and offers a live re-check of the library's own pages that does not change the published score until the next capture.

The per-library changes and the text that supports each new mark are published as score_changes_v40.csv and new_marks_evidence_v40.csv, and the benchmark as global_benchmark_v40.csv. The tables in sections 3 and 4 of this report have been updated to release 4.0.

"""
n=int(re.findall(r'^## (\d+)\. ',t,flags=re.M)[-1])+1
if 'Release 4.0:' not in t: t=t.replace('## References',sec.replace('{n}',str(n))+'## References',1)
open(rep,'w',encoding='utf-8').write(t)
m=open(met,encoding='utf-8').read()
m=m.replace('Version 3.9, evidence captured 2026-12-23, further service pages read 2026-12-24;','Version 4.0, evidence captured 2026-12-23, further service pages and library documents read 2026-12-24;')
m=re.sub(r'\| KR-20, 61 core items \(academic libraries\) \| 0\.929 \|',f"| KR-20, 61 core items (academic libraries) | {S['KR-20, 61 core items (academic libraries)']} |",m)
ca=[a for a in S if a.startswith('Cronbach')][0]
m=m.replace("| Cronbach's alpha, 11 dimensions (academic libraries) | 0.89 |",f"| Cronbach's alpha, 11 dimensions (academic libraries) | {S[ca]} |")
OLDLINE={}
for line in m.split('\n'):
    for g in D['type_order']:
        if line.startswith('| '+g.split()[0]) and line.count('|')==6 and g not in OLDLINE: OLDLINE[g]=line
for g,line in OLDLINE.items():
    cells=line.split('|'); tp=top(g,3)
    cells[3]=f" {TS[g]['n']} "; cells[4]=f" {f1(TS[g]['mean_TSC'])} "; cells[5]=' '+'; '.join(f"{l['short'] or l['name']} {f1(l['TSC'])}" for l in tp)+' '
    m=m.replace(line,'|'.join(cells))
if 'Release 4.0:' not in m:
    n=int(re.findall(r'^## (\d+)\. ',m,flags=re.M)[-1])+1
    m=m.replace('## References',sec.replace('{n}',str(n)).replace('of this report','of the findings report')+'## References',1)
open(met,'w',encoding='utf-8').write(m)
print(up,dn,same,len(mk),nl,iit)
