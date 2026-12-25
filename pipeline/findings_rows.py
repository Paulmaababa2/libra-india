# Flatten insights.json into rows: No, Finding, Measure, Value, Denominator, Method, How to reproduce
import json
def findings_rows(d):
    I=d['insights'];R=[]
    def a(no,f,m,v,n,meth,rep): R.append([no,f,m,v,n,meth,rep])
    wp=I['web_presence'];NL=len(d['libraries']);NR=sum(1 for l in d['libraries'] if l['dims'].get('D4') is not None)
    F1='Only half of government institution libraries have an assessable public web presence'
    a(1,F1,'Institutions with a readable central library page',wp['scored'],wp['register'],'Count of register status = Scored','Register sheet: filter Status = Scored')
    a(1,F1,'Share scored',wp['share_scored'],wp['register'],'Scored / listed','Register sheet')
    a(1,F1,'Website not reachable on repeated checks (23 Dec 2026)',wp['unreachable'],wp['register'],'Count by status','Register sheet: Status')
    a(1,F1,'No library page found from the homepage',wp['no_library_page'],wp['register'],'Count by status','Register sheet: Status')
    a(1,F1,'No website in the official list',wp['no_website'],wp['register'],'Count by status','Register sheet: Status')
    cv=I['central_vs_state'];F2='Centrally funded academic libraries show more services than state university libraries'
    a(2,F2,'Mean score, centrally funded academic libraries',cv['mean_central_funded'],cv['n_central_funded'],'Mean TSC; academic module; funding = Central Government','Libraries sheet: Module = Academic, Peer group not State universities')
    a(2,F2,'Mean score, state university libraries',cv['mean_state'],cv['n_state'],'Mean TSC','Libraries sheet: Peer group = State universities')
    a(2,F2,'Difference (points)',cv['diff'],cv['n_central_funded']+cv['n_state'],'Difference in means','As above')
    a(2,F2,'Bootstrap 95% CI of the difference',f"{cv['ci95'][0]} to {cv['ci95'][1]}",cv['n_central_funded']+cv['n_state'],'Percentile bootstrap, 5,000 resamples, seed 2026','insights.py')
    for r in I['central_vs_state_by_dimension']:
        a(2,F2,f'Gap in {r[0]} {r[1]} (central {r[2]} vs state {r[3]})',r[4],cv['n_central_funded']+cv['n_state'],'Difference in mean dimension score','Libraries sheet: dimension columns')
    tz=I['triad_zero'];F3='Research support, research visibility and information literacy are the weakest-evidenced areas'
    a(3,F3,'Academic libraries with no information literacy evidence (D3 = 0)',tz['no_IL_evidence'],tz['n'],'Count D3 = 0','Libraries sheet: D3 column')
    a(3,F3,'Academic libraries with no research support evidence (D4 = 0)',tz['no_research_support'],tz['n'],'Count D4 = 0','Libraries sheet: D4 column')
    a(3,F3,'Academic libraries with no research visibility evidence (D5 = 0)',tz['no_research_visibility'],tz['n'],'Count D5 = 0','Libraries sheet: D5 column')
    a(3,F3,'Academic libraries with none of the three',tz['none_of_three'],tz['n'],'Count D3 = D4 = D5 = 0','Libraries sheet')
    for g,v in I['triad_by_group'].items():
        a(3,F3,f'{g}: mean D3 / D4 / D5',f"{v['D3']} / {v['D4']} / {v['D5']}",v['n'],'Mean dimension score by peer group','Libraries sheet')
    F4='No library page publishes an open-access or deposit policy'
    for r in I['least_visible']:
        a(4,F4,f'Least visible: {r[0]} {r[1]} (%)',r[3],NR if r[2] in ('D4','D5') else NL,'Share of scored libraries to which the check applies','Item statistics sheet: Prevalence')
    for r in I['most_visible']:
        a(4,F4,f'Most visible: {r[0]} {r[1]} (%)',r[3],NR if r[2] in ('D4','D5') else NL,'Share of scored libraries to which the check applies','Item statistics sheet: Prevalence')
    cs=I['collection_vs_service'];F5='Collection size says little about visible services'
    a(5,F5,'Spearman rho, books and volumes vs score',cs['spearman_rho'],cs['n'],'Spearman rank correlation; permutation test, 5,000 permutations, seed 2026; '+cs['note'],'Libraries sheet: Books and volumes, Score')
    a(5,F5,'Permutation p',cs['perm_p'],cs['n'],'Two-sided','insights.py')
    qw=I['quick_wins'];F6='Libraries one to three published services from the next band'
    a(6,F6,'Libraries at most three checks from the next band',qw['libraries_one_to_three_checks_from_next_band'],qw['of'],'Ordered gain plan per library','Library record, Next steps tab')
    for k,v in qw['by_next_band'].items(): a(6,F6,f'Of which, next band {k}',v,qw['of'],'Count','As above')
    a(6,F6,'Mean points to the next band (all libraries)',qw['mean_points_to_next_band'],qw['of'],'Mean of threshold minus score','Libraries sheet')
    ps=I['policy_signals'];F7='Policy-linked services are unevenly visible'
    for k,lab,n in [('plagiarism_service_R4','R4 Plagiarism-checking service',ps['n_academic']),('institutional_repository_R1','R1 Institutional repository',ps['n_academic']),('shodhganga_RS6','RS6 Shodhganga',ps['n_academic']),('onos_nlist_AC2','AC2 ONOS or N-LIST',ps['n_academic']),('inflibnet_AC1','AC1 INFLIBNET or e-ShodhSindhu',ps['n_academic']),('open_access_policy_RV5','RV5 Open-access or deposit policy',ps['n_academic']),('citizens_charter_Q2',"Q2 Citizen's Charter or service standards",NL),('annual_report_or_committee_Q1','Q1 Annual report or library committee',NL)]:
        a(7,F7,lab,ps[k],n,'Count of libraries with the check found','Evidence sheet: filter Item')
    so=I['social'];F8='Most libraries link at least one social media account'
    a(8,F8,'Library pages linking a social media account',so['any_library_social_account'],so['n'],'Any of six platforms found','Libraries sheet: Library social media')
    a(8,F8,'Newsletter, blog or alerts',so['newsletter_or_alerts'],so['n'],'Count','Evidence sheet')
    a(8,F8,'New arrivals list',so['new_arrivals'],so['n'],'Count','Evidence sheet')
    F9='Library service evidence shows no significant link with NIRF institutional rank'
    for c in I['nirf']: a(9,F9,f"NIRF 2025 {c['nirf_list']}: Spearman rho (p)",f"{c['spearman_rho']} ({c['permutation_p']})",c['n'],'Score vs NIRF rank; permutation test','Validation sheet')
    sf=I.get('staff')
    if sf:
        F10='Most library pages show some staff information, but qualifications and training are rarely stated'
        a(10,F10,'Libraries with at least one of six staff checks (D11)',sf['n']-sf['none_of_six'],sf['n'],'Count D11 > 0','Libraries sheet: D11 column')
        a(10,F10,'Libraries with none of the six staff checks',sf['none_of_six'],sf['n'],'Count D11 = 0','Libraries sheet: D11 column')
        for k,lab in [('S1','S1 Librarian named with designation'),('S2','S2 Library staff list or directory'),('S3','S3 Professional qualifications of staff stated'),('S4','S4 Direct contact for library staff'),('S5','S5 Staff training or professional development'),('S6','S6 Staff strength or posts stated')]:
            a(10,F10,lab,sf[k],sf['n'],'Count of libraries with the check found','Evidence sheet: filter Item')
        a(10,F10,'Librarian named and direct contact both shown',sf['named_librarian_and_contact'],sf['n'],'Count S1 and S4','Evidence sheet')
        a(10,F10,'Mean D11 score',sf['mean_D11'],sf['n'],'Mean dimension score (0 to 100)','Libraries sheet: D11 column')
        a(10,F10,'Spearman rho, D11 vs rest of score',sf['rho_with_rest_of_score'],sf['n'],'Spearman rank correlation; permutation test, 5,000 permutations, seed 2026 (p < 0.001)','insights.py')
    rc=d.get('recheck')
    if rc:
        F0='Re-check of websites not reachable on 23 December 2026'
        for k,lab in [('checked','Websites re-checked (second round, 23 December 2026, 23:18 to 23:57 UTC)'),('found','Library page found and scored'),('homepage_only','Homepage reached, no library page'),('still_unreachable','Still not reachable'),('website_updated','Website address corrected')]:
            a(1,F0,lab,rc[k],rc['checked'],'Second check with address variants, parent or ministry site and hand-verified current addresses','Re-check sheet')
    return R
