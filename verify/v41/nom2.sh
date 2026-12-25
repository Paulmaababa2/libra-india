q(){ curl -s -G -A "LIBRA-India-audit/1.0 (research portal verification)" "https://nominatim.openstreetmap.org/search" --data-urlencode "q=$1" -d format=jsonv2 -d limit=1 -d countrycodes=in | python3 -c "import sys,json;d=json.load(sys.stdin);print('$2', (d[0]['lat'],d[0]['lon'],d[0]['display_name'][:110]) if d else 'NONE')"; sleep 1.2; }
q "IIIT Trichy" a
q "Indian Institute of Information Technology Srirangam" b
q "Bhimrao Ambedkar University" c
q "Rajiv Gandhi University of Knowledge Technologies Basar" d
