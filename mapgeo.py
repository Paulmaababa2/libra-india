import json, math
d=json.load(open('/srv/libra/india/india_states_s.json'))
LON0,LON1,LAT0,LAT1=68.0,97.5,6.5,37.2
my=lambda la: math.log(math.tan(math.pi/4+math.radians(la)/2))
W=1000; k=W/math.radians(LON1-LON0); H=round(k*(my(LAT1)-my(LAT0)))
P=lambda lo,la:(round((math.radians(lo-LON0))*k,1),round((my(LAT1)-my(la))*k,1))
NAME={'Andaman & Nicobar Island':'Andaman and Nicobar Islands','Arunanchal Pradesh':'Arunachal Pradesh','Dadara & Nagar Havelli':'Dadra and Nagar Haveli','NCT of Delhi':'Delhi','Jammu & Kashmir':'Jammu and Kashmir'}
out=[]
for f in d['features']:
    g=f['geometry']; polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    parts=[]
    for poly in polys:
        for ring in poly:
            pts=[P(*c) for c in ring]
            if len(pts)<3: continue
            parts.append('M'+'L'.join(f'{x:g},{y:g}' for x,y in pts)+'Z')
    out.append(dict(name=NAME.get(f['properties']['ST_NM'],f['properties']['ST_NM']),d=''.join(parts)))
json.dump(dict(w=W,h=H,lon0=LON0,lat1=LAT1,k=k,states=out,source='DataMeet, Indian state boundaries (CC BY 4.0), github.com/datameet/maps; simplified'),open('/srv/libra/glpir-site/data/india_map.json','w'),separators=(',',':'))
print(W,H,len(out))
