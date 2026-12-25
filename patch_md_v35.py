"""Release 3.5 documents: carry sections that later scripts appended (feedback, survey, NIRF heads) into the fresh build,
update their counts, add the 3.5 section and references, drop citation lines."""
import re,json,csv,collections
D=json.load(open('/srv/libra/glpir-site/data/libra.json')); L=D['libraries']; N=len(L)
def secs(t):
    head,rest=t.split('\n## ',1); parts=('## '+rest).split('\n## ')
    return head,[p if p.startswith('## ') else '## '+p for p in parts]
def title(s): return re.sub(r'^## (\d+\.\s*)?','',s.split('\n',1)[0]).strip()
au=list(csv.DictReader(open('library_audit_v35.csv',encoding='utf-8')))
G=D['type_order']
def row(g):
    A=[a for a in au if g is None or a['peer_group']==g]
    up=sum(1 for a in A if a['score_v3_4'] and float(a['score_v3_5'])>float(a['score_v3_4']))
    return [g or 'All',len(A),sum(1 for a in A if a['status']=='Added in 3.5'),sum(1 for a in A if int(a['library_home_pages'])),sum(1 for a in A if int(a['portal_pages'])),sum(1 for a in A if int(a['rendered_pages'])),sum(1 for a in A if a['M9_conferences']=='Yes'),sum(1 for a in A if a['M10_associations']=='Yes'),up]
tab='| Peer group | Scored | Added in 3.5 | Library home read | Portal read | Rendered pages | M9 met | M10 met | Score rose |\n|---|---|---|---|---|---|---|---|---|\n'+'\n'.join('| '+' | '.join(map(str,row(g)))+' |' for g in G+[None])
du=next(l for l in L if l['key']=='in0054'); duo=next(a for a in au if a['library_id']=='in0054')
reg=D['register']; blk=[r for r in reg if r['status'].startswith('Library site refuses')]; dup=[r for r in reg if r['status'].startswith('Same library page')]; rej=[r for r in reg if r.get('recheck_v35')]
nm=collections.Counter(r['item'] for r in csv.DictReader(open('new_marks_evidence_v35.csv',encoding='utf-8')))
ch=[a for a in au if a['score_v3_4']]; up=sum(1 for a in ch if float(a['score_v3_5'])>float(a['score_v3_4'])); dn=sum(1 for a in ch if float(a['score_v3_5'])<float(a['score_v3_4']))
S15=f"""## 15. Release 3.5: library-by-library re-check, conferences and professional associations

**Why the re-check was made.** A review of the University of Delhi showed that the library had been read from a sub-page (the list of DULS libraries) rather than the library home (https://duls.du.ac.in/duls/), and that its e-library portal on a separate domain (https://duelibrary.in/#/home), which shows its content only in a browser, had not been read. The same three faults could affect any library, so every scored library was read again by one rule, one by one.

**Rules added for every library.** (1) When the scored page lies below the library home, up to two parent pages are read, provided that the parent is itself a library page (at least five mentions of the library, one near the top) and not the institution's home page. (2) A library portal on another domain (e-library, e-resources, remote access, digital library, discovery) is read when its address matches the institution (for example duelibrary.in for du.ac.in); publisher and national services are excluded. (3) Up to 12 further library pages are chosen from the library home or portal by the release 3.4 rule. (4) Pages that hold fewer than 1,500 characters or show signs of a script-built page are opened in a browser and read after rendering. Marks are only added from the text found; none is removed, entered or assumed by hand.

**Two outreach checks.** Outreach and promotion (D6) now has ten checks. *M9 Conferences, seminars or symposia organised or hosted by the library* is met when the text states that the library organised, hosted or conducted such an event, or names an event on libraries; mentions in staff profiles, publication lists, conference halls and events attended by staff are excluded. *M10 Professional association engagement* is met when the pages show institutional or staff engagement with the Indian Library Association (ILA), IASLIC, MANLIBNET, IATLIS, KELPRO, IFLA, INFLIBNET's CALIBER or PLANNER conventions, or an ILA award. Both follow indicators 9.1 and 9.2 of the ACRL Standards for Libraries in Higher Education (Association of College and Research Libraries, 2026). In addition, institutions recorded as hosts of the ILA annual conference (Indian Library Association, n.d., 2026) or of the CALIBER convention (INFLIBNET Centre, n.d.) between 2016 and 2027 receive M10 with the source document. Four scored libraries were credited in this way (Karnataka State Akkamahadevi Women University, 62nd ILA conference, 2017; Babasaheb Bhimrao Ambedkar University, 63rd, 2017; Sant Gadge Baba Amravati University, 65th, 2021; Sri Venkateswara University, CALIBER 2025). The University of Hyderabad (72nd ILA conference, January 2027), Gulbarga University (66th, 2021) and Saurashtra University (61st, 2016) are recorded as hosts but are not scored. The hosts of the 67th to 71st conferences could not be confirmed from an ILA or host document and were not used. M9 was met by {sum(1 for l in L if l['marks'].get('M9'))} libraries and M10 by {sum(1 for l in L if l['marks'].get('M10'))} of {N}.

**Register re-check.** The {sum(1 for r in reg if r.get('status_v34'))} institutions whose status was 'no library page', 'page too short', 'page not about the library' or 'homepage only' were checked again for library links, library sub-domains and library paths, with a browser where needed. {sum(1 for l in L if l.get('new_v35'))} libraries were found and scored by the same rules. {len(blk)} library sites refuse access from outside India and are listed but not scored ({', '.join(r['name'] for r in blk)}). {len(dup)} institution was found to be listed twice with the same library page. {len(rej)} pages were rejected because they were error pages or not about the library; one former library sub-domain now serves an unrelated private company.

**Result.** Libraries were read on {sum(len(l['pages_read']) for l in L)} pages in total. Of the {len(ch)} libraries scored in both releases, {up} rose and {dn} fell. Most falls are small and follow from the two new D6 checks, which a library meets only when it publishes such evidence. The University of Delhi was read on {du['audit_v35']['pages']} pages (library home, portal after rendering and {du['audit_v35']['library_pages']} further library pages); its score moved from {duo['score_v3_4']} ({duo['band_v3_4']}, place {duo['rank_v3_4']}) to {du['TSC']} ({du['band']}, place {du['rank']} of {du['n']} Central universities).

{tab}

The library-by-library audit table (Library audit 3.5) lists, for every scored library, the pages read in each release, whether the library home, the portal or rendered pages were used, the checks newly found, M9 and M10, and score, band and place before and after. Every new mark is listed with its page and excerpt in the table New evidence 3.5.
"""
REFS=["Association of College and Research Libraries. (2026). *Standards for libraries in higher education* (Rev. ed.). American Library Association. https://www.ala.org/acrl/standards/standardslibraries",
 "INFLIBNET Centre. (n.d.). *CALIBER convention*. Retrieved December 24, 2026, from https://www.inflibnet.ac.in/convention/caliber.php",
 "Indian Library Association. (n.d.). *List of publications*. Retrieved December 24, 2026, from https://ilaindia.co.in/pdf/listofpublications.pdf",
 "Indian Library Association. (2026). *72nd Annual ILA Conference: FLARE 2027, Future libraries: Advancing research and excellence, 7-9 January 2027, Indira Gandhi Memorial Library, University of Hyderabad* [Conference brochure]. https://ilaindia.co.in/pdf/brochure72Conference.pdf"]
def fix_carried(s):
    s=s.replace('for each of the 405 scored libraries','for each of the 405 libraries scored in release 3.4 (the 18 libraries added in release 3.5 have not yet been reviewed for this layer)')
    s=s.replace('for all 405 scored libraries',f'for all {N} scored libraries (in release 3.5 also the library home, the portal and rendered pages)')
    s=s.replace('every score, band and place is identical to the published release','every score, band and place is identical to the main ranking')
    for iid,a,*_ in [(x['id'],x['label']) for x in D['nirf_ind_def']]:
        n=sum(l['nirf_ind'][iid] for l in L)
        s=re.sub(rf'(\| {iid} [^|]*\|[^|]*\| )\d+ of 405 \([\d.]+%\)',lambda m:m.group(1)+f'{n} of {N} ({100*n/N:.1f}%)',s)
    return s
for fresh,old,num in [('LIBRA_India_method_and_coverage.md','method_pre35.md',True),('LIBRA_India_Findings_and_Data_Report.md','report_pre35.md',False)]:
    t=open(fresh,encoding='utf-8').read(); o=open(old,encoding='utf-8').read()
    h,fs=secs(t); _,os_=secs(o)
    have={title(x) for x in fs}
    refi=next(i for i,x in enumerate(fs) if title(x)=='References')
    carried=[fix_carried(x) for x in os_ if title(x) not in have and not title(x).startswith('Criteria: the LIBRA standard')]
    k=len([x for x in fs[:refi] if re.match(r'## \d+\.',x)])
    out=[]
    for x in carried+([S15] if num else []):
        k+=1; out.append(re.sub(r'^## \d+\.',f'## {k}.',x))
    if not num:
        out.append(f"## {k+1}. Release 3.5 re-check\n\nEvery scored library was read again, one by one, on its library home, its own e-library portal (also on another domain) and pages rendered in a browser; outreach gained two checks (M9 conferences or seminars organised by the library; M10 professional association engagement, including hosts of the ILA annual conference and the CALIBER convention). {sum(1 for l in L if l.get('new_v35'))} libraries were added after a register re-check and {len(blk)} library sites refusing access from outside India are listed but not scored. The full procedure is in section 15 of the method note, and the library-by-library audit is in the workbook (Library audit 3.5) and in library_audit_v35.csv.\n\n{tab}\n")
    refs=fs[refi]; rh,rb=refs.split('\n',1)
    items=[x.strip() for x in rb.split('\n\n') if x.strip()]
    for r in (REFS if num else REFS[:1]+REFS[2:]):
        if r.split('(')[0] not in ''.join(items) or r[:60] not in ''.join(items):
            if r not in items: items.append(r)
    items=sorted(dict.fromkeys(items),key=lambda x:re.sub(r'[^a-z0-9 ]','',x.lower()))
    fs=fs[:refi]+out+[rh+'\n\n'+'\n\n'.join(items)+'\n']+fs[refi+1:]
    t=h+'\n'+'\n'.join(x.rstrip()+'\n' for x in fs)
    t=re.sub(r'^\| How to cite \|.*\n','',t,flags=re.M); t=re.sub(r'^\*\*How to cite\.\*\*.*\n\n?','',t,flags=re.M)
    t=t.replace("Library accounts on six social platforms, newsletter or alerts, new arrivals","Library accounts on six social platforms, newsletter or alerts, new arrivals, conferences or seminars organised, professional association engagement")
    open(fresh,'w',encoding='utf-8').write(t)
    print(fresh,[title(x) for x in secs(t)[1]], 'cite' in t.lower())
