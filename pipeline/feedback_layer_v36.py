"""User-feedback layer (context, not weighted). Run after fix_v32.py.
Sources: (1) U6 mark on the captured library page (already scored in D10);
(2) library-specific user testimonials and (3) purchase / book-suggestion services, found by feedback_scan.py and
accepted only after hand review of each excerpt on 24 Dec 2026; (4) published library survey results: none found;
(5) external public ratings (Google Maps): read from google_ratings.json only if collected with fetch_google_ratings.py
and retrieved within 30 days (Google Maps Platform caching terms)."""
import json,os,datetime
SITE='/srv/libra/glpir-site/data/libra.json'
D=json.load(open(SITE)); S=json.load(open('/srv/libra/india/feedback_scan2.json'))
TESTIMONIAL_OK={'in0651','in0606','in0721','in0009','in0438','in0601','in0697','in0589','in0654','in0603','in0608','in0611','in0607','in0672','in0050','in0005','in0204','in0205'}
TESTIMONIAL_REJECT={'in0586':'institution-wide testimonial video','in0704':'institution testimonial page','in0610':'MBA programme testimonials',
 'in0613':'MBA programme testimonials','in0614':'executive programme testimonials','in0623':'doctoral programme testimonials','in0738':'recruiter testimonials',
 'in0038':'institution testimonial page','in0049':'virtual campus testimonials','in0390':'student testimonials (institution)','in0471':'placement recruiter testimonials','in0595':'empty reader-comments widget (no comments)','in0609':'committee role list, not testimonials'}
SUGGEST_OK={'in0585','in0651','in0588','in0605','in0721','in0001','in0155','in0361','in0597','in0697','in0594','in0603','in0732','in0018','in0047','in0005','in0181','in0561','in0301','in0232'}
SURVEY_REJECT={'in0258':'institution IQAC feedback reports','in0301':'institution feedback reports','in0110':'students feedback analysis (institution)','in0338':'institution feedback analysis and action taken'}
G={}
if os.path.exists('/srv/libra/india/google_ratings.json'):
    g=json.load(open('/srv/libra/india/google_ratings.json'))
    age=(datetime.date.today()-datetime.date.fromisoformat(g['retrieved'][:10])).days
    if age<=30: G=g['places']
for L in D['libraries']:
    k=L['key'];s=S.get(k,{})
    f={'channel':bool(L['marks'].get('U6')),'channel_excerpt':L['evidence'].get('Core:U6','') if L['marks'].get('U6') else '',
       'testimonials':s.get('testimonials','') if k in TESTIMONIAL_OK else '','testimonials_url':s.get('testimonials_url','') if k in TESTIMONIAL_OK else '',
       'suggestion':s.get('suggestion','') if k in SUGGEST_OK else '','suggestion_url':s.get('suggestion_url','') if k in SUGGEST_OK else '','pages_scanned':s.get('pages_scanned',0),
       'survey_results':'', 'external':G.get(k)}
    L['feedback']=f
n=len(D['libraries']);cnt=lambda key:sum(1 for L in D['libraries'] if L['feedback'][key])
D['feedback_meta']=dict(
  status='Context layer; not weighted in the score. Release 3.6 re-scan of every page read in release 3.5, hand-reviewed.',pages_scanned=sum(s.get('pages_scanned',0) for s in S.values()),
  reviewed='2026-12-24',n=n,
  counts=dict(channel=cnt('channel'),testimonials=cnt('testimonials'),suggestion=cnt('suggestion'),survey_results=0,external=cnt('external'),
              any_signal=sum(1 for L in D['libraries'] if any(L['feedback'][x] for x in ('channel','testimonials','suggestion','survey_results')))),
  by_group={g:dict(n=len(P),channel=sum(l['feedback']['channel'] for l in P),testimonials=sum(bool(l['feedback']['testimonials']) for l in P),
                   suggestion=sum(bool(l['feedback']['suggestion']) for l in P)) for g in D['type_order'] for P in [[l for l in D['libraries'] if l['type']==g]]},
  rejected=dict(testimonials=TESTIMONIAL_REJECT,survey_results=SURVEY_REJECT),
  external_status=('Collected' if G else 'Not collected. Google Maps ratings may be shown only through the Google Maps Platform (Places API) with attribution and may not be stored beyond 30 days; no API key was available for this release. Institution-level review sites (Shiksha, CollegeDekho) rate whole institutions, not libraries, and were not used.'))
json.dump(D,open(SITE,'w'),ensure_ascii=False,separators=(',',':'))
print(D['feedback_meta']['counts'])
