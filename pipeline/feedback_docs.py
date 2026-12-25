"""Insert the user-feedback section into the method and findings Markdown files.
Run after build_method_md.py and build_report_md.py. Idempotent."""
import json, re
D = json.load(open('/srv/libra/glpir-site/data/libra.json'))
M = D['feedback_meta']; c = M['counts']; n = M['n']
G = M['by_group']
rows = '\n'.join(f"| {g} | {v['n']} | {v['channel']} | {v['testimonials']} | {v['suggestion']} |" for g, v in G.items())
def body(num):
    return f"""## {num}. User feedback layer (release 3.3)

Published user feedback was reviewed for each of the {n} scored libraries on {M['reviewed']}. The layer records four kinds of signal: a feedback channel offered by the library (form, e-mail address or register), library-specific user testimonials, a suggestion or 'ask the librarian' service, and published results of a library user survey. Each candidate was opened and checked by hand; institution-wide, programme, placement and recruiter testimonials were rejected because they do not describe library services.

| Peer group | Scored | Feedback channel | Library testimonials | Suggestion service |
|---|---|---|---|---|
{rows}
| All | {n} | {c['channel']} | {c['testimonials']} | {c['suggestion']} |

Libraries with at least one accepted signal: {c['any_signal']} of {n}. Published library survey results accepted: {c['survey_results']}. External ratings (for example Google Maps ratings) recorded: {c['external']}.

The layer is reported as context and is not weighted. The scored criterion for user feedback remains U6 within dimension D10, so the weights, scores and places of criteria version 3.2 are unchanged. Three reasons apply. First, testimonials are selected by the library and are not an independent sample of users. Second, review platforms such as Google Maps usually rate a whole campus rather than its library, and their terms of service do not permit scraping or long-term storage of ratings. Third, no external rating could be verified for a library service point during the review. A script for collecting Google Places ratings one library at a time through the official Places API, with attribution and a 30-day refresh, is included in the code package; it has not been run because no API key is available.
"""
for path, num in [('/srv/libra/india/LIBRA_India_method_and_coverage.md', 12),
                  ('/srv/libra/india/LIBRA_India_Findings_and_Data_Report.md', 10)]:
    t = open(path, encoding='utf-8').read()
    t = re.sub(r'## \d+\. User feedback layer \(release 3\.3\).*?(?=## References)', '', t, flags=re.S)
    t = t.replace('## References', body(num) + '\n## References', 1)
    open(path, 'w', encoding='utf-8').write(t)
    print(path, 'ok')
