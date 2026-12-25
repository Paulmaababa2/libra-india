import json,re
D=json.load(open('/srv/libra/glpir-site/data/libra.json'))
M=D['feedback_meta'];E=D['engagement_meta'];C=D['nirf_context']['groups']
L=D['libraries']
def top(g,k=3):
    P=sorted([l for l in L if l['type']==g],key=lambda l:-l['engagement']['EOI'])[:k]
    return '; '.join(f"{l.get('short') or l['name']} {l['engagement']['EOI']:.1f}" for l in P)
fbt='\n'.join(f"| {g} | {v['n']} | {v['channel']} | {v['testimonials']} | {v['suggestion']} |" for g,v in M['by_group'].items())
c=M['counts']
nt='\n'.join(f"| {'All libraries' if g['group']=='All' else g['group']} | {g['nirf_ranked']} | {g['tsc_mean_ranked']} | {g['unranked']} | {g['tsc_mean_unranked']} | {g.get('perm_p_tsc','n/a')} | {g.get('rho_tsc_vs_best_nirf_rank','n/a')} |" for g in C)
eg='\n'.join(f"| {g} | {round(sum(l['engagement']['EOI'] for l in L if l['type']==g)/sum(1 for l in L if l['type']==g),1)} | {top(g)} |" for g in D['type_order'])
A=next(g for g in C if g['group']=='All')
SEC=f"""## 16. Release 3.6: social media engagement, user feedback and NIRF context

**Social media accounts.** Every social media link found on the {sum(len(l['pages_read']) for l in L):,} pages read in release 3.5 was listed for each of the 423 libraries ({E['libraries_with_links']} libraries carry at least one link). Each account was classed as a library account (the handle, channel title or profile name refers to the library, its knowledge resource centre or its learning resource centre) or an institution account; one personal account of a librarian was excluded. The pages were read on 24 December 2026 under the same rule for every library. YouTube channel pages and their public feeds give the channel title, subscribers, videos and the dates of the 15 most recent uploads; {E['youtube_read']} of {E['youtube_links']} YouTube links could be read and {E['youtube_404']} returned HTTP 404. Public X profile pages give the follower count but not post dates; {E['x_library_read']} library X profiles were read and one returned 404. Facebook, Instagram and LinkedIn return a login page to automated readers, so those accounts are recorded as linked only and no figures are given for them. Library accounts were found for {E['library_own']} libraries, on two or more platforms for {E['library_multi']}, and a library YouTube channel with an upload in the last 12 months for {E['library_own_active_yt']}. Institution accounts were linked from the library pages of {E['inst_linked']} libraries.

**User feedback.** The feedback scan was repeated on every page read for all 423 libraries ({M['pages_scanned']:,} pages), not only the main library page, and each new excerpt was checked by hand. Fifteen new excerpts were found; thirteen were accepted and two rejected (an empty reader-comments widget and a committee role list). The four survey-result matches were again institution IQAC feedback reports and were not accepted as library survey results.

| Peer group | Scored | Feedback channel | Library testimonials | Suggestion service |
|---|---|---|---|---|
{fbt}
| All | {M['n']} | {c['channel']} | {c['testimonials']} | {c['suggestion']} |

Libraries with at least one accepted signal: {c['any_signal']} of {M['n']}. Published library survey results accepted: 0. This table replaces the release 3.4 counts given in section 12.

**Engagement and Outreach Index.** The evidence above, together with the outreach record already measured in the LIBRA score, forms a separate Engagement and Outreach Index (EOI) from 0 to 100: E1 library account linked from its pages (20 points); E2 a library account with activity in the last 12 months, verified from YouTube upload dates (20); E3 library accounts on two or more platforms (10); E4 an institution account linked from the library pages (5); E5 an institution YouTube channel active in the last 12 months (5); outreach record, 15 x D6/100 + 5 x D8/100 (20); F1 a feedback channel (10); and F2 published testimonials or a book-suggestion service (10). The EOI is shown beside the LIBRA score and ranked within each peer group. It is not added to the LIBRA score, for two reasons. Only two of the five main platforms can be read without login, so a weight on social media would favour libraries that happen to use YouTube or X over those active on Facebook or Instagram. Follower and subscriber counts also reflect the size and fame of the parent institution more than the library's service.

| Peer group | Mean EOI | Highest EOI |
|---|---|---|
{eg}

**NIRF context.** The NIRF 2025 ranks of the parent institution (National Institutional Ranking Framework, 2025) are shown on each library profile and in the ranking tables. Libraries of NIRF-ranked institutions scored higher on average ({A['tsc_mean_ranked']} against {A['tsc_mean_unranked']}; n = {A['nirf_ranked']} and {A['unranked']}; permutation p = {A['perm_p_tsc']}, 2,000 relabellings), and the LIBRA score correlates moderately with the best NIRF rank of the institution (Spearman rho = {A['rho_tsc_vs_best_nirf_rank']}, p = {A['rho_p']}; best rank across the matched NIRF lists).

| Peer group | NIRF-ranked | Mean score | Not ranked | Mean score | Permutation p | rho with best NIRF rank |
|---|---|---|---|---|---|---|
{nt}

The agreement supports the expectation that strong institutions tend to run stronger libraries, but NIRF is not weighted in the LIBRA score. NIRF ranks whole institutions, mainly on teaching, research output, graduation outcomes and perception, and does not rank libraries; adding it would count institutional reputation twice, would lower every library whose institution NIRF does not rank (240 of the 264 state university libraries), and would remove the independent check that the correlation now provides.
"""
REFN="National Institutional Ranking Framework. (2025). *India rankings 2025*. Ministry of Education, Government of India. https://www.nirfindia.org/Rankings/2025/Ranking.html"
def addref(t):
    if REFN in t: return t
    a=t.index('## References'); body=t[a:].split('\n'); head=body[:2]; refs=[x for x in body[2:] if x.strip()]
    refs.append(REFN); refs=sorted(set(refs),key=lambda x:x.lower())
    return t[:a]+'\n'.join(head)+'\n'+'\n\n'.join(refs)+'\n'
p='/srv/libra/india/LIBRA_India_method_and_coverage.md'; t=open(p,encoding='utf-8').read()
t=re.sub(r'## 16\. Release 3\.6.*?(?=## References)','',t,flags=re.S)
t=t.replace('## References',SEC+'\n## References',1); t=addref(t)
t=t.replace('Version 3.5, evidence captured 2026-12-23.','Version 3.6, evidence captured 2026-12-23; social media and feedback read 2026-12-24.')
t=t.replace("(the 18 libraries added in release 3.5 have not yet been reviewed for this layer)","(the 18 libraries added in release 3.5 and all linked pages were reviewed in release 3.6; see section 16)")
open(p,'w',encoding='utf-8').write(t)
q='/srv/libra/india/LIBRA_India_Findings_and_Data_Report.md'; u=open(q,encoding='utf-8').read()
S2=SEC.replace('## 16. Release 3.6','## 12. Release 3.6').replace('replaces the release 3.4 counts given in section 12','replaces the release 3.4 counts given in section 10')
u=re.sub(r'## 12\. Release 3\.6.*?(?=## References)','',u,flags=re.S)
u=u.replace('## References',S2+'\n## References',1); u=addref(u)
u=u.replace('**Version 3.5. Evidence captured 2026-12-23.','**Version 3.6. Evidence captured 2026-12-23; social media and feedback read 2026-12-24.')
u=u.replace("(the 18 libraries added in release 3.5 have not yet been reviewed for this layer)","(the 18 libraries added in release 3.5 and all linked pages were reviewed in release 3.6; see section 12)")
open(q,'w',encoding='utf-8').write(u)
print('ok', t.count('## 16.'), u.count('## 12.'))
