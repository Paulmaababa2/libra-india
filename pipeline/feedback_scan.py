"""User-feedback evidence scan of the captured library pages (context layer, not scored)."""
import json,re,collections
D=json.load(open('/srv/libra/glpir-site/data/libra.json'))
PAT={
 'survey_results':r"(user|reader|patron|library)\s+(satisfaction\s+)?survey\s+(result|report|analysis|finding|outcome)s?|(result|report|analysis)s?\s+of\s+(the\s+)?(user|library|reader)?\s*(satisfaction\s+)?survey|satisfaction\s+(survey\s+)?(index|score|level|rating)s?\s*[:\-]?\s*\d|feedback\s+(analysis|report|summary|result)s?|action\s+taken\s+(report\s+)?on\s+(the\s+)?(user\s+)?feedback|you\s+said[,\s]+we\s+did",
 'testimonials':r"testimonials?|what\s+(our\s+)?users\s+say|user\s+reviews?|reader\s+comments?",
 'suggestion':r"suggestion\s+(box|form|register)|book\s+suggestion|recommend\s+a\s+(book|title|journal)|purchase\s+(suggestion|request)",
}
out={};cnt=collections.Counter()
for L in D['libraries']:
    try: t=open(f"/srv/libra/india/caps/{L['key']}.txt",encoding='utf-8',errors='ignore').read()
    except FileNotFoundError: t=''
    rec={}
    for k,p in PAT.items():
        m=re.search(p,t,re.I)
        if m:
            s=max(0,m.start()-90);rec[k]=re.sub(r'\s+',' ',t[s:m.end()+90]).strip()
            cnt[k]+=1
    out[L['key']]=rec
json.dump(out,open('/srv/libra/india/feedback_scan.json','w'),ensure_ascii=False,indent=0)
print(len(D['libraries']),dict(cnt),'U6 marked:',sum(1 for L in D['libraries'] if L['marks'].get('U6')))
