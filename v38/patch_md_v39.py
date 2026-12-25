import json,re,csv
D=json.load(open('/srv/libra/glpir-site/data/libra.json')); L=D['libraries']; TS={t['type']:t for t in D['type_summary']}
S=dict((a,b) for a,b in D['stats'])
f1=lambda v:f"{v:.1f}"
def top(g,k): return sorted([l for l in L if l['type']==g],key=lambda l:(l['rank'],l['name']))[:k]
rep='/srv/libra/india/LIBRA_India_Findings_and_Data_Report.md'; met='/srv/libra/india/LIBRA_India_method_and_coverage.md'
t=open(rep,encoding='utf-8').read()
t=t.replace('**Version 3.8. Evidence captured 2026-12-23; social media and feedback read 2026-12-24.','**Version 3.9. Evidence captured 2026-12-23, further service pages read 2026-12-24; social media and feedback read 2026-12-24.')
t=t.replace('| Core criteria | 59 evidence checks in 11 dimensions, including D11 Library staff information (added in version 3.2, renamed in 3.4) |','| Core criteria | 61 evidence checks in 11 dimensions, including D11 Library staff information (added in version 3.2, renamed in 3.4) and E1 and I6 (added in version 3.9) |')
# section 3 table
rows=['| '+' | '.join([g,str(TS[g]['listed']),str(TS[g]['n']),f1(TS[g]['mean_CSI']),f1(TS[g]['mean_TMI']),f1(TS[g]['mean_TSC']),f1(TS[g]['median_TSC']),f1(TS[g]['max_TSC'])])+' |' for g in D['type_order']]
t=re.sub(r'(\| Peer group \| Listed \| Scored \| Mean core \| Mean module \| Mean score \| Median \| Highest \|\n\|---\|---\|---\|---\|---\|---\|---\|---\|\n)((?:\|[^\n]*\n)+)',lambda m:m.group(1)+'\n'.join(rows)+'\n',t,count=1)
rows=[f"| {g} | {l['rank']} of {l['n']} | {l['name']} | {l['state']} | {f1(l['TSC'])} | {l['band']} |" for g in D['type_order'] for l in top(g,5)]
t=re.sub(r'(\| Peer group \| Place \| Institution \| State \| Score \| Band \|\n\|---\|---\|---\|---\|---\|---\|\n)((?:\|[^\n]*\n)+)',lambda m:m.group(1)+'\n'.join(rows)+'\n',t,count=1)
ch=list(csv.reader(open('/srv/libra/india/v38/score_changes_v39.csv',encoding='utf-8')))[1:]
up=sum(1 for c in ch if float(c[5])>0); dn=sum(1 for c in ch if float(c[5])<0); same=len(ch)-up-dn
mk=list(csv.reader(open('/srv/libra/india/v38/new_marks_evidence_v39.csv',encoding='utf-8')))[1:]
nl=len({m[0] for m in mk}); NE1=S['Libraries showing user interaction and engagement (E1)']; NI6=S['Libraries showing a virtual tour, makerspace or learning commons (I6)']
NIL=sum(1 for m in mk if m[2]=='IL3'); NP=S['Release 3.9: further linked service pages read']
du=[c for c in ch if c[0]=='in0054'][0]
sec=f'''## {{n}}. Release 3.9: further service pages, user interaction and innovation

A review of the University of Delhi profile showed that two services were published but had not been credited. The National Digital Library of India was linked on the library's open educational resources page, which had not been read because of the page limit, and the regulations page offered "Information Literacy and Competency Programmes" and "Assistance in the use of Electronic Resources", wording that the training check (IL3) did not recognise. Both causes were general, so both were corrected by rule for every library rather than for one.

Each scored library was read on up to six further pages of its own site whose link text names a service (open access, e-resources, events, training, rules, feedback and similar). {NP} pages were added, and the existing checks were applied to them with unchanged patterns. Check IL3 was widened to recognise information literacy programmes on e-resources and training sessions on a named database, such as SCC Online, J-Gate, EBSCO or SciFinder.

Two checks were added. E1 (dimension D2, user interaction and engagement evidenced, online or offline) credits published evidence that users actually engaged with the library: footfall or visit figures, numbers of enquiries, chat or chatbot sessions answered, attendance at library sessions, user meets, and action taken on user feedback. Offering a channel such as a chat box or feedback form is already credited by U4, I1 and U6, so E1 counts use, not provision, and nothing is counted twice. Website hit counters and institution-wide action-taken reports are not counted. I6 (dimension D7) credits a library virtual tour, makerspace, innovation lab, media or recording studio, or learning commons. Databases and subscriptions are basic provision of every library and are not treated as innovation. Marks were only added, never removed. Weights are unchanged, and the Core now has 61 checks (69 with the academic module).

In total {len(mk)} checks were newly evidenced for {nl} libraries; {NE1} libraries met E1, {NI6} met I6 and {NIL} gained IL3. Because two checks were added to the Core, a library that shows neither scores slightly lower: {up} libraries rose, {dn} fell and {same} were unchanged. The University of Delhi moved from {du[3]} (place {du[6]} of {du[8]}) to {du[4]} (place {du[7]} of {du[8]}). Its remaining unseen checks, including self-service technology such as RFID, a library-linked question-paper archive, room booking, a citizen's charter, an open-access policy and evidence of user interaction, were searched for on its library sites and on the open web and were not found; the question-paper archive is published by the university examination branch rather than by the library. The profile page now describes such items as not yet seen on the pages read, not as missing services, and a library can send the page that states a service through the right-of-reply route.

The per-library changes and the text that supports each new mark are published as score_changes_v39.csv and new_marks_evidence_v39.csv. The tables in sections 3 and 4 of this report have been updated to release 3.9; other figures in this report refer to the release in which their section was written.

'''
n=int(re.findall(r'^## (\d+)\. ',t,flags=re.M)[-1])+1
if 'Release 3.9:' not in t: t=t.replace('## References',sec.replace('{n}',str(n))+'## References',1)
open(rep,'w',encoding='utf-8').write(t)
m=open(met,encoding='utf-8').read()
m=m.replace('Version 3.8, evidence captured 2026-12-23;','Version 3.9, evidence captured 2026-12-23, further service pages read 2026-12-24;')
m=m.replace('- The Core has 11 dimensions with 59 evidence checks;','- The Core has 11 dimensions with 61 evidence checks;')
m=re.sub(r'\| KR-20, 59 core items \(academic libraries\) \| 0\.925 \|',f"| KR-20, 61 core items (academic libraries) | {S['KR-20, 61 core items (academic libraries)']} |",m)
ca=[a for a in S if a.startswith('Cronbach')][0]
m=m.replace("| Cronbach's alpha, 11 dimensions (academic libraries) | 0.885 |",f"| Cronbach's alpha, 11 dimensions (academic libraries) | {S[ca]} |")
OLDLINE={}
for line in m.split('\n'):
    for g in D['type_order']:
        if line.startswith('| '+g.split()[0]) and line.count('|')==6 and g not in OLDLINE: OLDLINE[g]=line
for g,line in OLDLINE.items():
    cells=line.split('|'); tp=top(g,3)
    cells[3]=f" {TS[g]['n']} "; cells[4]=f" {f1(TS[g]['mean_TSC'])} "; cells[5]=' '+'; '.join(f"{l['short'] or l['name']} {f1(l['TSC'])}" for l in tp)+' '
    m=m.replace(line,'|'.join(cells))
if 'Release 3.9:' not in m:
    n=int(re.findall(r'^## (\d+)\. ',m,flags=re.M)[-1])+1
    m=m.replace('## References',sec.replace('{n}',str(n)).replace('of this report','of the findings report')+'## References',1)
open(met,'w',encoding='utf-8').write(m)
print(up,dn,same,len(mk),nl,du)
