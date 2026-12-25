exec(open('/srv/libra/india/findings_rows.py').read())
sheet('Findings',['No.','Finding','Measure','Value','Denominator (n)','Method','How to reproduce'],findings_rows(d),[6,50,60,14,12,50,44])
sheet('States',['State','Listed','Scored','Share scored','Mean score'],d['insights']['states'],[24,10,10,12,12])
sheet('Peer groups',['Peer group','Listed','Scored','Mean core (CSI)','Mean module (TMI)','Mean score (TSC)','Median score','Highest score'],[[t['type'],t['listed'],t['n'],t['mean_CSI'],t['mean_TMI'],t['mean_TSC'],t['median_TSC'],t['max_TSC']] for t in d['type_summary']],[26,10,10,14,14,14,12,12])
sheet('Corrections',['ID','Institution','Correction','Before','After','Reason'],d['data_corrections'],[9,40,20,50,60,60])
DD=[
 ['Libraries','Key','Stable identifier (inNNNN), same as Register ID'],['Libraries','Institution','Official name; state added where names repeat'],
 ['Libraries','Peer group','One of six peer groups; places are given only within a group'],['Libraries','Module','Academic module applied (25% of score)'],
 ['Libraries','Place in group / Of','Standard competition rank within the peer group (ties share a place, e.g. 1, 2, 2, 4) and group size'],['Libraries','Score (TSC)','0.75 x Core (CSI) + 0.25 x Module (TMI), 0 to 100'],
 ['Libraries','Band','Exemplary 75+, Strong 60 to 74.9, Developing 45 to 59.9, Emerging below 45'],['Libraries','D1 to D10','Share (%) of checks in the dimension for which public evidence was found; N/A where not applicable'],
 ['Libraries','Library page / Captured / Characters','Address read, UTC capture time and length of captured text'],['Libraries','Latitude / Longitude / Position source','Map position and how it was obtained'],
 ['Libraries','Books and volumes, Journals, e-Books (as stated)','Holdings as stated on the page; reported, never scored; implausible values suppressed (see Corrections)'],
 ['Evidence','Found (1/0)','1 if the published text pattern matched the captured page; N/A if the dimension does not apply'],['Evidence','Excerpt','Text around the match, for verification'],
 ['Register','Status','Scored, or the reason the institution could not be scored; unscored institutions are never shown as zero'],
 ['Register','Approximate / State level only','TRUE where the map position is approximate or only the state is known'],
 ['Framework','Text pattern','Case-insensitive regular expression used to detect the check'],['Item statistics','Prevalence','Share of scored libraries (to which the check applies) showing the check'],
 ['Item statistics','Corrected item-total r','Correlation of the item with the core total excluding the item'],
 ['Findings','Denominator (n)','Number of institutions or libraries the value is computed on'],['Checklist','Ticked (enter 1)','Self-check: enter 1 where your page shows the service; the score is computed by formula'],
 ['Corrections','Before / After','Value before and after correction (versions 3.1 and 3.2). Website address corrections allowed the library page to be read; the other corrections changed names, map positions or holdings only'],
]
sheet('Data dictionary',['Sheet','Column','Meaning'],DD,[18,44,110])
