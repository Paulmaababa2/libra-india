q(){ curl -s -G -A "LIBRA-India-audit/1.0 (research portal verification)" "https://nominatim.openstreetmap.org/search" --data-urlencode "q=$1" -d format=jsonv2 -d limit=1 -d countrycodes=in | python3 -c "import sys,json;d=json.load(sys.stdin);print('$2', (d[0]['lat'],d[0]['lon'],d[0]['display_name'][:110]) if d else 'NONE')"; sleep 1.2; }
q "Dr. Bhimrao Ambedkar University Agra" in0176
q "Paliwal Park Agra" in0176b
q "Dakshin Dinajpur University Balurghat" in0150
q "Balurghat" in0150b
q "Raiganj University" in0432
q "Raiganj" in0432b
q "National Institute of Technology Delhi Narela" nitd
q "Indian Institute of Information Technology Lucknow" iiitl
q "Indian Institute of Information Technology Tiruchirappalli" iiitt
q "Sethurapatti Tiruchirappalli" iiittb
