"""Collect public Google Maps ratings for each scored library, one library at a time, through the official
Google Maps Platform Places API (New). Requires an API key in GOOGLE_MAPS_API_KEY.
Terms: show the Google Maps attribution and link with every rating; do not keep ratings longer than 30 days
(feedback_layer.py ignores files older than 30 days); place IDs may be kept. Scraping Google Maps pages is not permitted.
A match is accepted automatically only when the place name names a library and lies within 15 km of the institution;
all other candidates are written to google_ratings_review.csv for hand review.
Usage: GOOGLE_MAPS_API_KEY=... python3 fetch_google_ratings.py"""
import os,json,math,time,csv,datetime,urllib.request
KEY=os.environ.get('GOOGLE_MAPS_API_KEY')
if not KEY: raise SystemExit('Set GOOGLE_MAPS_API_KEY (Places API (New) enabled).')
D=json.load(open('../site/data/libra.json' if os.path.exists('../site/data/libra.json') else '/srv/libra/glpir-site/data/libra.json'))
URL='https://places.googleapis.com/v1/places:searchText'
FIELDS='places.id,places.displayName,places.formattedAddress,places.location,places.rating,places.userRatingCount,places.googleMapsUri'
def km(a,b,c,d):
    R=6371;p=math.radians;x=math.sin(p(c-a)/2)**2+math.cos(p(a))*math.cos(p(c))*math.sin(p(d-b)/2)**2;return 2*R*math.asin(math.sqrt(x))
out={};review=[]
for L in D['libraries']:
    q=f"{L['library']} {L['name']} {L['state']}"
    req=urllib.request.Request(URL,data=json.dumps({'textQuery':q,'maxResultCount':3}).encode(),
        headers={'Content-Type':'application/json','X-Goog-Api-Key':KEY,'X-Goog-FieldMask':FIELDS})
    try: res=json.load(urllib.request.urlopen(req,timeout=20)).get('places',[])
    except Exception as e: review.append([L['key'],L['name'],'error',str(e)[:120],'','','']);continue
    best=None
    for p in res:
        nm=p.get('displayName',{}).get('text','');loc=p.get('location',{})
        dist=km(L['geo']['lat'],L['geo']['lon'],loc.get('latitude',0),loc.get('longitude',0)) if L.get('geo') else 999
        is_lib=any(w in nm.lower() for w in ('library','granthalaya','pustakalaya','पुस्तकालय'))
        row=[L['key'],L['name'],nm,p.get('formattedAddress',''),round(dist,1),p.get('rating',''),p.get('userRatingCount','')]
        if is_lib and dist<=15 and p.get('rating') is not None and best is None: best=p
        else: review.append(row)
    if best: out[L['key']]=dict(place_id=best['id'],name=best['displayName']['text'],rating=best['rating'],count=best.get('userRatingCount',0),url=best.get('googleMapsUri',''))
    time.sleep(0.2)
json.dump(dict(retrieved=datetime.datetime.utcnow().isoformat()[:19]+'Z',source='Google Maps Platform, Places API (New)',places=out),open('google_ratings.json','w'),ensure_ascii=False,indent=1)
with open('google_ratings_review.csv','w',newline='',encoding='utf-8') as f: csv.writer(f).writerows([['key','institution','candidate','address','km','rating','count']]+review)
print(len(out),'accepted;',len(review),'candidates for hand review')
