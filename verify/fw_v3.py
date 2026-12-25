# Builds framework_v3.json: LIBRA India criteria (10 core dimensions = 100 points + peer-group modules).
import json
R=json.load(open('./rules.json')); C=R['core']; M=R['modules']
G=json.load(open('../site/build/previous/glpir_global.json'))
LAB={i['id']:i['label'] for d in G['core'] for i in d['items']}
for k,v in G['modules'].items():
    for i in v: LAB[i['id']]=i['label']
def it(i,label=None,rx=None,hi='',std=''):
    return dict(id=i,label=label or LAB[i],hi=hi,rx=rx if rx is not None else (C.get(i) if i in C else next((M[m][i] for m in M if i in M[m]),None)),std=std)
core=[
 dict(id='D1',name='Access and discovery',hi='पहुँच एवं खोज',weight=12,std='ISO 11620:2023 (resources, access and infrastructure); NAAC Key Indicator 4.2',items=[
  it('A1',hi='ऑनलाइन कैटलॉग (OPAC)'),it('A2',hi='संग्रहों में एकीकृत खोज (डिस्कवरी)'),it('A3',hi='परिसर से बाहर दूरस्थ पहुँच'),
  it('A4',hi='ई-जर्नल एवं डेटाबेस की सूची'),it('A5',hi='ई-पुस्तक संग्रह'),it('A6',hi='खुलने का समय प्रकाशित')]),
 dict(id='D2',name='User services',hi='उपयोगकर्ता सेवाएँ',weight=10,std='ISO 11620:2023 (use); ISO 2789:2022 (services)',items=[
  it('U1',hi='ऑनलाइन खाता, नवीनीकरण, आरक्षण'),it('U3',hi='अंतर-पुस्तकालय ऋण / प्रलेख आपूर्ति'),it('U4',hi='पुस्तकालयाध्यक्ष से पूछें / संदर्भ सेवा'),it('U5',hi='सामान्य प्रश्न / सहायता पृष्ठ')]),
 dict(id='D3',name='Information literacy',hi='सूचना साक्षरता',weight=12,std='ACRL Framework for Information Literacy (2016; revised 2026); ISO 11620:2023 user-training indicators; IFLA-UNESCO Manifesto 2022',items=[
  it('L1',label='Orientation or induction for new users',hi='नए उपयोगकर्ताओं हेतु अभिमुखीकरण'),
  it('L2',label='User training, workshops or awareness sessions',hi='उपयोगकर्ता प्रशिक्षण / कार्यशालाएँ'),
  it('IL1',label='Online tutorials, video or step-by-step guides',hi='ऑनलाइन ट्यूटोरियल / वीडियो मार्गदर्शिकाएँ',rx=r"tutorials?|video guides?|how[- ]to videos?|e-?learning modules?|user guides?|guide to (using|search)|quick guides?|library guide"),
  it('IL2',label='Subject or research guides, subject librarians',hi='विषय / शोध मार्गदर्शिकाएँ',rx=r"subject guides?|libguides|subject specialists?|subject librarians?|pathfinders?|research guides?|subject portals?|subject gateway"),
  it('IL3',label='Training on e-resources and databases',hi='ई-संसाधन एवं डेटाबेस प्रशिक्षण',rx=r"(scopus|web of science|ieee|springer|elsevier|sciencedirect|jstor|emerald|wiley|proquest|ebsco|taylor|sage|database|e-?resources?|e-?journals?)\W{1,3}(training|workshop|awareness|orientation|session|webinar|demonstration)|(training|workshop|awareness programme|session|webinar|demonstration)s? on (the )?(use of |effective use of )?(e-?resources|databases|e-?journals|scopus|web of science|ieee|springer|jstor)|user awareness programme"),
  it('IL4',label='Information or digital literacy programme or course',hi='सूचना / डिजिटल साक्षरता कार्यक्रम',rx=r"information literacy|digital literacy|media literacy|research skills|library skills|literacy programme|literacy program|information skills|credit course")]),
 dict(id='D4',name='Research support',hi='शोध सहायता',weight=12,applies=['Academic','Special'],std='UGC (Promotion of Academic Integrity and Prevention of Plagiarism) Regulations 2018; ISO 11620:2023 research-support indicators',items=[
  it('R4',label='Plagiarism checking and research-integrity service',hi='साहित्यिक चोरी जाँच / शोध सत्यनिष्ठा'),
  it('R8',label='Reference management and writing tools',hi='संदर्भ प्रबंधन एवं लेखन उपकरण',rx=r"zotero|mendeley|endnote|refworks|reference manag|citation manag|research support tools|research tools|academic tools|overleaf|latex|grammarly|quillbot|editage|paperpal|trinka"),
  it('R7',label='Publishing advice: open access, UGC-CARE, predatory journals',hi='प्रकाशन परामर्श: मुक्त अभिगम, UGC-CARE',rx=r"open access|\bapc\b|article (publishing|processing) charge|scholarly communication|ugc[- ]care|predatory|journal finder|where to publish|publishing support|author services|read and publish|transformative agreement"),
  it('R5',label='Research data management support',hi='शोध डेटा प्रबंधन सहायता',rx=r"research data(?!bases?)|data management|\bdmp\b|data services|data sharing|data repositor|dataverse|\bdatasets?\b"),
  it('RS5',label='Bibliometrics, citation analysis or research metrics',hi='ग्रंथमिति / उद्धरण विश्लेषण',rx=r"bibliometric|scientometric|citation analysis|research metrics|research impact|h-index|altmetric|scival|incites"),
  it('RS6',label='Shodhganga thesis repository: link or submission guidance',hi='शोधगंगा में शोध-प्रबंध जमा',rx=r"shodhganga|shodhgangotri|thesis submission|submission of (ph\.?\s?d\.?\s)?thes[ie]s|e-?thesis submission|deposit (of )?thes[ie]s"),
  it('RS7',label='Citation databases (Scopus, Web of Science and similar)',hi='उद्धरण डेटाबेस (स्कोपस, वेब ऑफ़ साइंस)',rx=r"scopus|web of science|\bwos\b|scifinder|journal citation reports|\bjcr\b|dimensions\.ai")]),
 dict(id='D5',name='Research visibility',hi='शोध दृश्यता',weight=10,applies=['Academic','Special'],std='INFLIBNET Shodhganga and IRINS services; Berlin Principle 8 (outcomes over inputs); open-access policy practice',items=[
  it('R1',label='Institutional repository',hi='संस्थागत रिपॉज़िटरी'),
  it('R2',label='Theses and dissertations collection (ETD)',hi='शोध-प्रबंध संग्रह (ETD)'),
  it('R3',label='Faculty publications, research dashboard or IRINS',hi='संकाय प्रकाशन / IRINS',rx=r"faculty publications?|institutional publications|research dashboard|irins|publications @|faculty-author|research publications|publications of (the )?faculty|h-index"),
  it('RV4',label='Researcher profiles (ORCID, Vidwan, Google Scholar)',hi='शोधकर्ता प्रोफ़ाइल (ORCID, विद्वान)',rx=r"orcid|vidwan|google scholar|researcher ?id|scopus author|researchgate|researcher profiles?"),
  it('RV5',label='Open-access or repository deposit policy',hi='मुक्त अभिगम / जमा नीति',rx=r"open access policy|\boa policy|oa mandate|open access mandate|repository policy|deposit policy|open science policy|ir policy")]),
 dict(id='D6',name='Outreach and promotion',hi='प्रसार एवं प्रचार',weight=10,std='IFLA-UNESCO Public Library Manifesto 2022 (communication); ISO 11620:2023 (awareness indicators)',items=[
  it('M1',hi='फ़ेसबुक (पुस्तकालय खाता)'),it('M2',hi='एक्स / ट्विटर (पुस्तकालय खाता)'),it('M3',hi='इंस्टाग्राम (पुस्तकालय खाता)'),it('M4',hi='यूट्यूब (पुस्तकालय खाता)'),
  it('M5',hi='लिंक्डइन (पुस्तकालय खाता)'),it('M6',hi='अन्य सामाजिक मंच'),it('M7',hi='न्यूज़लेटर, ब्लॉग या अलर्ट'),it('M8',hi='नई प्राप्तियाँ / सामयिक जागरूकता')]),
 dict(id='D7',name='Digital services and innovation',hi='डिजिटल सेवाएँ एवं नवाचार',weight=8,std='ISO 11620:2023 (electronic services); ISO 2789:2022 (digital collections)',items=[
  it('I1',hi='ऑनलाइन चैट / आभासी सहायक'),it('I2',hi='नई शोध प्रौद्योगिकियों पर मार्गदर्शन'),it('I4',hi='डिजिटल संग्रह / डिजिटीकृत धरोहर'),
  it('I5',label='Mobile app or mobile catalogue',hi='मोबाइल ऐप / मोबाइल कैटलॉग',rx=r"(?<!for )mobile apps?|android app|ios app|play\.google\.com/store/apps|apps\.apple|\bm-?opac|mobile opac|myloft|library app")]),
 dict(id='D8',name='Events and reading culture',hi='आयोजन एवं पठन संस्कृति',weight=6,std='IFLA-UNESCO Public Library Manifesto 2022 (reading habits); NAAC Key Indicator 4.2',items=[
  it('L3',label='Events calendar or programme',hi='आयोजन कैलेंडर'),it('L4',label='Exhibitions, book clubs, cultural or reading programmes',hi='प्रदर्शनियाँ, पुस्तक क्लब, पठन कार्यक्रम')]),
 dict(id='D9',name='Accessibility and inclusion',hi='सुगम्यता एवं समावेशन',weight=8,std='GIGW 3.0, Guidelines for Indian Government Websites and Apps (bilingual content; WCAG 2.1 success criteria)',items=[
  it('X1',hi='सुगम्यता वक्तव्य / सहायक प्रौद्योगिकी'),it('X2',hi='बाहरी / सार्वजनिक उपयोगकर्ताओं हेतु पहुँच'),it('X3',label='Hindi, regional-language or multilingual content',hi='हिंदी / क्षेत्रीय भाषा सामग्री')]),
 dict(id='D10',name='Transparency and quality assurance',hi='पारदर्शिता एवं गुणवत्ता आश्वासन',weight=12,std='ISO 16439:2014 (impact assessment); ISO 2789:2022 (statistics); NAAC Key Indicator 4.2; Citizen\u2019s Charter practice in Indian public bodies',items=[
  it('G1',hi='उद्देश्य / परिचय / इतिहास'),it('G2',hi='नियम, नीतियाँ, दिशानिर्देश'),it('G3',label='Collection or service statistics published',hi='संग्रह / सेवा आँकड़े प्रकाशित'),it('G4',hi='स्टाफ़ निर्देशिका / नामित संपर्क'),
  it('U6',label='Feedback channel or user survey offered',hi='प्रतिक्रिया माध्यम / उपयोगकर्ता सर्वेक्षण'),
  it('Q1',label='Annual report or library committee',hi='वार्षिक प्रतिवेदन / पुस्तकालय समिति',rx=r"library (advisory )?committee|library annual report|annual report of (the )?(central )?library|library advisory (board|council)|advisory committee of (the )?library|library statistics"),
  it('Q2',label="Citizen's Charter or published service standards",hi='नागरिक घोषणापत्र / सेवा मानक',rx=r"citizen'?s?\W? charter|service charter|service standards|service level|users?'? charter|readers?'? charter")])]
mods={
 'Academic':[it('U2',hi='पुस्तक क्रय सुझाव'),it('U7',hi='स्थान / कक्ष बुकिंग'),it('A7',hi='विस्तारित / 24x7 पहुँच'),it('I3',hi='स्व-सेवा प्रौद्योगिकी (RFID / कियोस्क)'),
   it('AC1',label='INFLIBNET or e-ShodhSindhu resources',hi='इनफ्लिबनेट / ई-शोधसिंधु संसाधन',rx=r"e-?s[h]?odh ?sindhu|ess\.inflibnet|ugc-infonet|inflibnet (facilities|services|resources|consortium|centre)"),
   it('AC2',label='One Nation One Subscription (ONOS) or N-LIST',hi='एक राष्ट्र एक सदस्यता (ONOS) / एन-लिस्ट',rx=r"one nation one subscription|\bonos\b|n-?list"),
   it('AC3',label='Previous question-paper archive',hi='पिछले प्रश्न-पत्र संग्रह',rx=r"question papers?|previous years?'? papers|old papers|exam papers"),
   it('AC4',label='National Digital Library of India (NDLI) link or club',hi='राष्ट्रीय डिजिटल पुस्तकालय (NDLI)',rx=r"\bndli\b|national digital library of india|ndl india|ndl\.iitkgp|ndl\.gov")],
 'Public':[it(i['id']) for i in G['modules']['Public']],
 'National':[it(i['id']) for i in G['modules']['National']],
 'Special':[it(i['id']) for i in G['modules']['Special'] if i['id'] not in ('S8','S10','S12')]}
HI_MOD={'P1':'नि:शुल्क सदस्यता कार्ड','P2':'बाल सेवाएँ','P3':'किशोर सेवाएँ','P4':'शाखा / स्थान खोजक','P5':'ई-ऋण मंच','P6':'डिजिटल समावेशन','P7':'आजीवन शिक्षण / साक्षरता कक्षाएँ','P8':'रोज़गार, नागरिक या स्वास्थ्य सूचना','P9':'सांस्कृतिक कार्यक्रम','P10':'मेकरस्पेस','P11':'कक्ष बुकिंग','P12':'वंचित समूहों तक पहुँच','P13':'पठन प्रोत्साहन',
 'N1':'विधिक निक्षेप','N2':'राष्ट्रीय ग्रंथसूची / ISBN','N3':'डिजिटीकृत राष्ट्रीय धरोहर','N4':'वेब संग्रहण','N5':'वाचनालय / पाठक पंजीकरण','N6':'शोधार्थियों हेतु संदर्भ सेवा','N7':'प्रदर्शनियाँ एवं धरोहर कार्यक्रम','N8':'संरक्षण','N9':'पुस्तकालय क्षेत्र का नेतृत्व','N10':'कॉपीराइट एवं प्रतिलिपि सेवा','N11':'खुला डेटा / मेटाडेटा सेवा',
 'S1':'विशिष्ट विषय डेटाबेस','S2':'मध्यस्थ साहित्य खोज','S3':'सामयिक जागरूकता / SDI','S4':'प्रलेख आपूर्ति','S5':'साक्ष्य संश्लेषण सहायता','S6':'विषय कौशल प्रशिक्षण','S7':'ग्रे साहित्य / रिपोर्ट','S9':'निर्धारित उपयोगकर्ता वर्ग','S11':'विशिष्ट संग्रह / अभिलेखागार'}
for v in mods.values():
    for i in v: i['hi']=i['hi'] or HI_MOD.get(i['id'],'')
assert sum(d['weight'] for d in core)==100
SOCIAL={'M1','M2','M3','M4','M5','M6'}
for d in core:
    for i in d['items']: assert i['rx'] or i['id'] in SOCIAL, i['id']
FW=dict(name='LIBRA India',full='Library Index for Benchmarking, Ranking and Assessment',version='3.0',date='2026-12-23',
  formula='Score = 0.75 x Core (10 dimensions, weights sum to 100) + 0.25 x Peer-group module',core_share=0.75,module_share=0.25,
  bands=[[75,'Exemplary'],[60,'Strong'],[45,'Developing'],[0,'Emerging']],core=core,modules=mods)
json.dump(FW,open('./framework_v3.json','w'),ensure_ascii=False,indent=1)
print('core items',sum(len(d['items']) for d in core),{k:len(v) for k,v in mods.items()})
