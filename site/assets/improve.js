/* LIBRA India: guidance for better services and visibility (#/improve, #/improve?lib=ID).
   The actions below are practical editorial guidance written for each check of the published framework.
   Counts of libraries and "seen at" examples are read live from libra.json; nothing is estimated. */
(function () {
  'use strict';
  // kind: pub = publish what already exists; link = link a national or subscribed resource;
  //       svc = start or extend a service; out = outreach and social presence
  const G = {
    A1: ['link', 'Put a clearly labelled "Library catalogue (OPAC)" link on the library home page, pointing to the live Koha, SOUL or other OPAC.', 'पुस्तकालय मुखपृष्ठ पर स्पष्ट "पुस्तकालय कैटलॉग (OPAC)" लिंक दें, जो सक्रिय Koha, SOUL या अन्य OPAC तक जाए।'],
    A2: ['svc', 'Offer one search box across the catalogue and e-resources (a discovery service or federated search) and name it on the home page.', 'कैटलॉग और ई-संसाधनों में एक ही खोज बॉक्स (डिस्कवरी सेवा या संघीय खोज) दें और मुखपृष्ठ पर उसका नाम लिखें।'],
    A3: ['pub', 'Publish how members reach e-resources off campus (remote access, proxy or single sign-on) with a short step-by-step note.', 'सदस्य परिसर से बाहर ई-संसाधन कैसे पाएँ (रिमोट एक्सेस, प्रॉक्सी या एकल साइन-ऑन), इसकी चरणबद्ध टिप्पणी प्रकाशित करें।'],
    A4: ['pub', 'Keep an A to Z page of subscribed e-journals and databases, with the access route for each.', 'सदस्यता वाले ई-जर्नल और डेटाबेस की A से Z सूची का पृष्ठ रखें, प्रत्येक के पहुँच मार्ग सहित।'],
    A5: ['pub', 'Give e-books their own page listing the platforms available and how to borrow or read them.', 'ई-पुस्तकों का अलग पृष्ठ बनाएँ, उपलब्ध मंचों और पढ़ने या उधार लेने की विधि सहित।'],
    A6: ['pub', 'State opening hours in text (not only in an image or PDF), including weekends, holidays and examination periods.', 'खुलने का समय पाठ रूप में लिखें (केवल चित्र या PDF में नहीं), सप्ताहांत, अवकाश और परीक्षा काल सहित।'],
    U1: ['link', 'Link the OPAC member login where readers can see loans, renew and place holds, and say so in plain words.', 'OPAC सदस्य लॉगिन से लिंक करें जहाँ पाठक उधार देख सकें, नवीनीकरण और आरक्षण कर सकें, और यह सरल शब्दों में लिखें।'],
    U3: ['svc', 'Describe inter-library loan and document delivery: who may ask, how (for example DELNET or a request form) and how long it takes.', 'अंतर-पुस्तकालय ऋण और प्रलेख आपूर्ति बताएँ: कौन माँग सकता है, कैसे (जैसे DELNET या अनुरोध प्रपत्र) और कितना समय लगता है।'],
    U4: ['svc', 'Offer an "Ask a librarian" route (e-mail, form, chat or WhatsApp) with a named desk and the expected reply time.', '"पुस्तकालयाध्यक्ष से पूछें" मार्ग (ई-मेल, प्रपत्र, चैट या WhatsApp) दें, नामित डेस्क और अपेक्षित उत्तर समय सहित।'],
    U5: ['pub', 'Write a short FAQ from the questions the counter staff hear most often: membership, borrowing limits, fines, remote access.', 'काउंटर पर सबसे अधिक पूछे जाने वाले प्रश्नों से संक्षिप्त FAQ बनाएँ: सदस्यता, उधार सीमा, दंड, रिमोट एक्सेस।'],
    L1: ['pub', 'Publish the orientation programme for new students and staff: when it runs, what it covers and how to book.', 'नए विद्यार्थियों और कर्मियों हेतु परिचय कार्यक्रम प्रकाशित करें: कब होता है, क्या शामिल है और कैसे जुड़ें।'],
    L2: ['pub', 'List user training sessions and workshops with dates, so the record of what was done stays on the web.', 'उपयोक्ता प्रशिक्षण सत्र और कार्यशालाएँ तिथियों सहित सूचीबद्ध करें, ताकि किए गए कार्य का अभिलेख वेब पर रहे।'],
    IL1: ['svc', 'Add short online tutorials or step-by-step guides (searching the OPAC, using a database, citing sources); short videos work well.', 'संक्षिप्त ऑनलाइन ट्यूटोरियल या चरणबद्ध मार्गदर्शिकाएँ जोड़ें (OPAC खोज, डेटाबेस उपयोग, स्रोत उद्धरण); छोटे वीडियो उपयोगी हैं।'],
    IL2: ['svc', 'Create subject or research guides and name the subject librarian or contact for each department.', 'विषय या शोध मार्गदर्शिकाएँ बनाएँ और प्रत्येक विभाग हेतु विषय पुस्तकालयाध्यक्ष या संपर्क का नाम दें।'],
    IL3: ['pub', 'Announce training on e-resources and databases (including vendor sessions) and keep past sessions listed.', 'ई-संसाधनों और डेटाबेस पर प्रशिक्षण (विक्रेता सत्रों सहित) घोषित करें और पिछले सत्र सूचीबद्ध रखें।'],
    IL4: ['svc', 'Run and describe an information or digital literacy programme or course, with its outline and the groups it serves.', 'सूचना या डिजिटल साक्षरता कार्यक्रम या पाठ्यक्रम चलाएँ और उसकी रूपरेखा तथा लाभार्थी समूह बताएँ।'],
    R4: ['pub', 'Describe the plagiarism-checking service (for example the tool provided through INFLIBNET), who may submit and the procedure under the UGC 2018 Regulations.', 'साहित्यिक चोरी जाँच सेवा बताएँ (जैसे INFLIBNET से उपलब्ध उपकरण), कौन जमा कर सकता है और UGC विनियम 2018 के अंतर्गत प्रक्रिया।'],
    R8: ['pub', 'List reference management and writing tools available (Zotero, Mendeley, EndNote, grammar tools) with access notes.', 'उपलब्ध संदर्भ प्रबंधन और लेखन उपकरण (Zotero, Mendeley, EndNote, व्याकरण उपकरण) पहुँच विवरण सहित सूचीबद्ध करें।'],
    R7: ['svc', 'Offer publishing advice: open access options, UGC-CARE, and how to recognise predatory journals.', 'प्रकाशन परामर्श दें: खुली पहुँच विकल्प, UGC-CARE, और शिकारी पत्रिकाओं की पहचान।'],
    R5: ['svc', 'Offer research data management support: data plans, storage, sharing and citation of datasets.', 'शोध डेटा प्रबंधन सहायता दें: डेटा योजना, भंडारण, साझाकरण और डेटासेट उद्धरण।'],
    RS5: ['svc', 'Offer bibliometric and citation analysis on request (for example for NIRF, NAAC or promotion files) and say how to ask.', 'माँग पर ग्रंथमितीय और उद्धरण विश्लेषण दें (जैसे NIRF, NAAC या पदोन्नति फ़ाइलों हेतु) और अनुरोध की विधि बताएँ।'],
    RS6: ['link', 'Link Shodhganga and give guidance on thesis submission to the INFLIBNET repository.', 'शोधगंगा से लिंक करें और INFLIBNET भंडार में शोध-प्रबंध जमा करने का मार्गदर्शन दें।'],
    RS7: ['link', 'Name the citation databases available (Scopus, Web of Science or similar) with links and access notes.', 'उपलब्ध उद्धरण डेटाबेस (Scopus, Web of Science या समान) के नाम लिंक और पहुँच विवरण सहित दें।'],
    R1: ['svc', 'Run an institutional repository (for example DSpace or EPrints) and link it from the library home page.', 'संस्थागत भंडार (जैसे DSpace या EPrints) चलाएँ और पुस्तकालय मुखपृष्ठ से लिंक करें।'],
    R2: ['link', 'Give theses and dissertations a findable collection (in the repository, the OPAC or Shodhganga) and link it.', 'शोध-प्रबंधों और लघु-शोधों का खोजने योग्य संग्रह (भंडार, OPAC या शोधगंगा में) दें और लिंक करें।'],
    R3: ['link', 'Show faculty publications through IRINS or a research dashboard and link it from the library pages.', 'संकाय प्रकाशन IRINS या शोध डैशबोर्ड से दिखाएँ और पुस्तकालय पृष्ठों से लिंक करें।'],
    RV4: ['svc', 'Help researchers set up ORCID, Vidwan and Google Scholar profiles, and publish the guidance.', 'शोधकर्ताओं को ORCID, विद्वान और Google Scholar प्रोफ़ाइल बनाने में सहायता दें और मार्गदर्शन प्रकाशित करें।'],
    RV5: ['pub', 'Publish the open-access or repository deposit policy approved by the institution.', 'संस्थान द्वारा अनुमोदित खुली पहुँच या भंडार जमा नीति प्रकाशित करें।'],
    M1: ['out', 'If the library runs a Facebook page, link it from the library website; an institution page does not count as the library\'s own.', 'यदि पुस्तकालय का Facebook पृष्ठ है, तो उसे पुस्तकालय वेबसाइट से लिंक करें; संस्थान का पृष्ठ पुस्तकालय का अपना नहीं गिना जाता।'],
    M2: ['out', 'Link the library\'s own X (Twitter) account from the library website.', 'पुस्तकालय का अपना X (Twitter) खाता पुस्तकालय वेबसाइट से लिंक करें।'],
    M3: ['out', 'Link the library\'s own Instagram account from the library website.', 'पुस्तकालय का अपना Instagram खाता पुस्तकालय वेबसाइट से लिंक करें।'],
    M4: ['out', 'A library YouTube channel suits recorded training; link it from the library website and keep uploading.', 'पुस्तकालय YouTube चैनल रिकॉर्ड किए गए प्रशिक्षण हेतु उपयुक्त है; इसे वेबसाइट से लिंक करें और अपलोड जारी रखें।'],
    M5: ['out', 'Link the library\'s own LinkedIn page from the library website.', 'पुस्तकालय का अपना LinkedIn पृष्ठ पुस्तकालय वेबसाइट से लिंक करें।'],
    M6: ['out', 'If another platform is used (for example Bluesky or a WhatsApp channel), link it from the library website.', 'यदि अन्य मंच प्रयुक्त है (जैसे Bluesky या WhatsApp चैनल), तो उसे पुस्तकालय वेबसाइट से लिंक करें।'],
    M7: ['out', 'Start a newsletter, blog or alert service and keep its issues on the web.', 'समाचार-पत्रिका, ब्लॉग या अलर्ट सेवा आरंभ करें और उसके अंक वेब पर रखें।'],
    M8: ['pub', 'Publish a new arrivals or current awareness list, updated on a stated schedule.', 'नवागत पुस्तकों या सामयिक जागरूकता सूची प्रकाशित करें, निर्धारित अंतराल पर अद्यतन।'],
    M9: ['out', 'Record conferences, seminars and symposia the library organises or hosts, with dates and programmes.', 'पुस्तकालय द्वारा आयोजित सम्मेलनों, संगोष्ठियों और परिसंवादों का अभिलेख तिथियों और कार्यक्रमों सहित रखें।'],
    M10: ['out', 'Mention engagement with professional associations (ILA, IASLIC, CALIBER and similar): memberships, hosting, papers.', 'व्यावसायिक संघों (ILA, IASLIC, CALIBER आदि) से जुड़ाव बताएँ: सदस्यता, आयोजन, शोध-पत्र।'],
    E1: ['out', 'Publish what users actually did: footfall or visit figures, enquiries and chat sessions answered, attendance at sessions, user meets, and the action taken on feedback.', 'उपयोगकर्ताओं ने वास्तव में क्या किया, यह प्रकाशित करें: आगमन या उपयोग के आँकड़े, उत्तर दी गई पूछताछ और चैट, सत्रों में उपस्थिति, उपयोगकर्ता बैठकें और प्रतिक्रिया पर की गई कार्रवाई।'],
    I6: ['svc', 'If the library offers a virtual tour, makerspace, innovation lab, media studio or learning commons, describe it on the library pages.', 'यदि पुस्तकालय में वर्चुअल टूर, मेकरस्पेस, नवाचार प्रयोगशाला, मीडिया स्टूडियो या लर्निंग कॉमन्स है, तो पुस्तकालय पृष्ठों पर उसका वर्णन करें।'],
    I1: ['svc', 'Offer an online chat or virtual enquiry assistant, staffed or automated, with its hours.', 'ऑनलाइन चैट या आभासी पूछताछ सहायक दें, कर्मी-संचालित या स्वचालित, समय सहित।'],
    I2: ['svc', 'Give guidance on new research technologies (for example text and data mining, AI tools and their responsible use).', 'नई शोध प्रौद्योगिकियों पर मार्गदर्शन दें (जैसे पाठ एवं डेटा खनन, AI उपकरण और उनका उत्तरदायी उपयोग)।'],
    I4: ['svc', 'Digitise rare or heritage material and present it as an online collection.', 'दुर्लभ या धरोहर सामग्री का डिजिटलीकरण करें और ऑनलाइन संग्रह के रूप में प्रस्तुत करें।'],
    I5: ['link', 'Link the mobile app or mobile OPAC (for example the Koha or SOUL mobile interface).', 'मोबाइल ऐप या मोबाइल OPAC से लिंक करें (जैसे Koha या SOUL का मोबाइल इंटरफ़ेस)।'],
    L3: ['pub', 'Keep an events calendar or programme page on the library site.', 'पुस्तकालय साइट पर कार्यक्रम कैलेंडर या कार्यक्रम पृष्ठ रखें।'],
    L4: ['out', 'Record exhibitions, book clubs, reading or cultural programmes, with photographs and dates.', 'प्रदर्शनियाँ, पुस्तक क्लब, पठन या सांस्कृतिक कार्यक्रम तिथियों और चित्रों सहित दर्ज करें।'],
    X1: ['svc', 'Publish an accessibility statement and list assistive technology (screen readers, scanners, accessible formats).', 'सुगम्यता वक्तव्य प्रकाशित करें और सहायक प्रौद्योगिकी (स्क्रीन रीडर, स्कैनर, सुलभ प्रारूप) सूचीबद्ध करें।'],
    X2: ['pub', 'State whether external users, alumni or the public may use the library, and on what terms.', 'बताएँ कि बाहरी उपयोक्ता, पूर्व छात्र या जनसाधारण पुस्तकालय का उपयोग किन शर्तों पर कर सकते हैं।'],
    X3: ['pub', 'Provide the main pages in Hindi or the regional language as well as English, as GIGW 3.0 expects of government sites.', 'मुख्य पृष्ठ अंग्रेज़ी के साथ हिंदी या क्षेत्रीय भाषा में भी दें, जैसा GIGW 3.0 सरकारी साइटों से अपेक्षा करता है।'],
    G1: ['pub', 'Publish an "About the library" page with mission, history and the service charter in short.', '"पुस्तकालय के विषय में" पृष्ठ प्रकाशित करें, ध्येय, इतिहास और संक्षिप्त सेवा चार्टर सहित।'],
    G2: ['pub', 'Publish the library rules, borrowing policy and other guidelines as web text.', 'पुस्तकालय नियम, उधार नीति और अन्य दिशानिर्देश वेब पाठ के रूप में प्रकाशित करें।'],
    G3: ['pub', 'Publish collection and service statistics (holdings, users, loans, downloads), with the year they refer to.', 'संग्रह और सेवा आँकड़े (संग्रह, उपयोक्ता, उधार, डाउनलोड) संदर्भ वर्ष सहित प्रकाशित करें।'],
    U6: ['svc', 'Offer a feedback form or user survey, and later publish what was learned and changed.', 'प्रतिक्रिया प्रपत्र या उपयोक्ता सर्वेक्षण दें, और बाद में बताएँ कि क्या सीखा और क्या बदला।'],
    Q1: ['pub', 'Publish the annual report or the library committee and its minutes or decisions.', 'वार्षिक प्रतिवेदन या पुस्तकालय समिति और उसके कार्यवृत्त या निर्णय प्रकाशित करें।'],
    Q2: ['pub', 'Publish a Citizen\'s Charter or service standards (for example turnaround times for requests).', 'नागरिक चार्टर या सेवा मानक प्रकाशित करें (जैसे अनुरोधों का निपटान समय)।'],
    S1: ['pub', 'Name the Librarian (or officer in charge) with designation on the library pages.', 'पुस्तकालय पृष्ठों पर पुस्तकालयाध्यक्ष (या प्रभारी अधिकारी) का नाम पदनाम सहित दें।'],
    S2: ['pub', 'Publish a staff list or directory with sections or duties.', 'अनुभागों या दायित्वों सहित कर्मी सूची या निर्देशिका प्रकाशित करें।'],
    S3: ['pub', 'Not suggested. Qualifications are fixed by the UGC, AICTE or institutional recruitment rules under which posts are filled, so LIBRA India takes them as given and does not ask for them to be published.', 'सुझाव नहीं। योग्यताएँ UGC, AICTE या संस्थागत भर्ती नियमों से तय होती हैं जिनके अंतर्गत पद भरे जाते हैं, इसलिए LIBRA India इन्हें स्वीकार्य मानता है और प्रकाशित करने को नहीं कहता।'],
    S4: ['pub', 'Give a direct e-mail or telephone for library staff, not only the institution switchboard.', 'पुस्तकालय कर्मियों का सीधा ई-मेल या दूरभाष दें, केवल संस्थान का केंद्रीय नंबर नहीं।'],
    S5: ['pub', 'Record staff training, deputation, cross exposure visits, refresher courses attended and papers presented, for example in the annual report or a news page.', 'कर्मियों के प्रशिक्षण, प्रतिनियुक्ति, अन्य संस्थानों के अध्ययन भ्रमण, पुनश्चर्या पाठ्यक्रम और प्रस्तुत शोध-पत्र दर्ज करें, उदाहरण हेतु वार्षिक रिपोर्ट या समाचार पृष्ठ में।'],
    S6: ['pub', 'Not suggested. Sanctioned posts are a matter for the institution; users are better served by a direct staff contact (S4) and a record of staff training (S5).', 'सुझाव नहीं। स्वीकृत पद संस्थान का विषय हैं; उपयोगकर्ताओं हेतु सीधा कर्मी संपर्क (S4) और कर्मी प्रशिक्षण का रिकॉर्ड (S5) अधिक उपयोगी है।'],
    U2: ['svc', 'Offer a book or purchase suggestion form for students and faculty.', 'विद्यार्थियों और संकाय हेतु पुस्तक या क्रय सुझाव प्रपत्र दें।'],
    U7: ['svc', 'Offer booking of study rooms, carrels or discussion rooms, and say how.', 'अध्ययन कक्ष, कैरल या चर्चा कक्ष की बुकिंग दें और विधि बताएँ।'],
    A7: ['pub', 'If there is extended or 24x7 reading-room access, state it with the conditions.', 'यदि विस्तारित या 24x7 पठन-कक्ष सुविधा है, तो शर्तों सहित लिखें।'],
    I3: ['pub', 'Mention self-service technology (RFID kiosks, book drop) where it exists.', 'जहाँ स्व-सेवा प्रौद्योगिकी (RFID कियोस्क, बुक ड्रॉप) हो, उसका उल्लेख करें।'],
    AC1: ['link', 'Link INFLIBNET or e-ShodhSindhu resources available to the institution.', 'संस्थान को उपलब्ध INFLIBNET या ई-शोधसिंधु संसाधनों से लिंक करें।'],
    AC2: ['link', 'Link One Nation One Subscription (ONOS) access or N-LIST where applicable.', 'जहाँ लागू हो, वन नेशन वन सब्सक्रिप्शन (ONOS) या N-LIST से लिंक करें।'],
    AC3: ['svc', 'Provide an archive of previous question papers, online or in the OPAC.', 'पिछले प्रश्न-पत्रों का संग्रह ऑनलाइन या OPAC में उपलब्ध कराएँ।'],
    AC4: ['link', 'Link the National Digital Library of India (NDLI), or the NDLI Club if the institution has one.', 'राष्ट्रीय डिजिटल पुस्तकालय (NDLI) से, या संस्थान में NDLI क्लब हो तो उससे लिंक करें।']
  };
  const KIND = {
    pub: [tr0('Publish what you already do', 'जो पहले से करते हैं, उसे प्रकाशित करें'), tr0('Usually a page or a paragraph: the service exists but is not visible on the web.', 'प्रायः एक पृष्ठ या अनुच्छेद: सेवा है, परंतु वेब पर दिखती नहीं।'), '#1a4480'],
    link: [tr0('Link a national or subscribed resource', 'राष्ट्रीय या सदस्यता संसाधन से लिंक करें'), tr0('Often a single labelled link to INFLIBNET, NDLI, Shodhganga, the OPAC or a database.', 'प्रायः INFLIBNET, NDLI, शोधगंगा, OPAC या डेटाबेस का एक नामांकित लिंक।'), '#00704f'],
    svc: [tr0('Start or extend a service', 'सेवा आरंभ करें या बढ़ाएँ'), tr0('Needs staff time or a tool; plan it with the library committee.', 'कर्मी समय या उपकरण चाहिए; पुस्तकालय समिति के साथ योजना बनाएँ।'), '#a2482a'],
    out: [tr0('Outreach and social presence', 'आउटरीच एवं सामाजिक उपस्थिति'), tr0('Accounts, events and professional engagement that people can see.', 'खाते, कार्यक्रम और व्यावसायिक जुड़ाव जो लोग देख सकें।'), '#8f4673']
  };
  function tr0(en, hi) { return { en, hi }; }
  const T = o => LANG === 'hi' ? o.hi : o.en;
  const items = () => D.core.flatMap(d => d.items.map(i => Object.assign({ dim: d }, i))).concat((D.modules.Academic || []).map(i => Object.assign({ dim: null }, i)));
  const scored = () => D.libraries.filter(l => !l.live);
  const nm = l => l.short || l.name;
  const gainOf = (l, id) => { const m = Object.assign({}, l.marks, { [id]: 1 }); return LIBRAPlan.score(m, l.module).raw - LIBRAPlan.score(l.marks, l.module).raw; };
  const seenAt = (id, grp, not) => scored().filter(l => l.marks[id] && (!grp || l.type === grp) && l.key !== not).sort((a, b) => b.TSC - a.TSC).slice(0, 3);
  const pct = (id, grp) => { const P = scored().filter(l => !grp || l.type === grp); return P.length ? Math.round(100 * P.filter(l => l.marks[id]).length / P.length) : 0; };
  const act = it => G[it.id] ? (LANG === 'hi' ? G[it.id][2] : G[it.id][1]) : '';
  const kindOf = it => G[it.id] ? G[it.id][0] : 'pub';
  const kchip = k => `<span class="imp-k" style="--kc:${KIND[k][2]}">${esc(T(KIND[k][0]))}</span>`;

  function itemRow(it, L) {
    const grp = L ? L.type : '', ex = seenAt(it.id, grp, L && L.key);
    return `<li class="imp-it"><div class="imp-it__h"><a href="#/item/${it.id}"><b>${esc(it.id)}</b> ${esc(il(it))}</a>${L ? '' : kchip(kindOf(it))}${L ? `<span class="imp-gain">+${fmt(gainOf(L, it.id), 2)}</span>` : ''}</div><p class="small">${esc(act(it))}</p>${L ? (window.LIBRAUC && LIBRAUC.declared(L.key, it.id) ? `<p class="tiny"><span class="uc-st uc-st--dec">${tr('Declared by the library', 'पुस्तकालय द्वारा घोषित')}</span> ${tr('Not scored until a public page shows it.', 'सार्वजनिक पृष्ठ पर दिखने तक अंक नहीं।')} <a href="${href('reply', { lib: L.key })}">${tr('Add the page link', 'पृष्ठ लिंक जोड़ें')}</a> <button type="button" class="btn btn--sm" data-imp-dec="${esc(it.id)}" aria-pressed="true">${tr('Withdraw declaration', 'घोषणा वापस लें')}</button></p>` : `<p><button type="button" class="btn btn--sm" data-imp-dec="${esc(it.id)}" aria-pressed="false">${tr('We have or maintain this', 'यह हमारे पास है या हम इसे बनाए रखते हैं')}</button></p>`) : ''}<p class="tiny muted">${L ? tr(`Found at ${pct(it.id, grp)}% of ${groupName(grp).toLowerCase()} and ${pct(it.id)}% of all 423 libraries.`, `${groupName(grp)} में ${pct(it.id, grp)}% तथा सभी 423 पुस्तकालयों में ${pct(it.id)}% पर मिला।`) : tr(`Found at ${pct(it.id)}% of the 423 libraries.`, `423 पुस्तकालयों में से ${pct(it.id)}% पर मिला।`)}${ex.length ? ' ' + tr('See it at', 'उदाहरण') + ': ' + ex.map(x => `<a href="${href('library/' + x.key, { tab: 'evidence' })}">${esc(nm(x))}</a>`).join(', ') : ''}</p></li>`;
  }

  function visibility(L) {
    const W = (D.engagement_meta || {}).weights || {};
    const e = L && L.engagement, C = e ? e.components || {} : null;
    const comp = [
      ['own_accounts', 'E1', W.E1, tr('The library has its own account on at least one platform, linked from its website', 'पुस्तकालय का कम से कम एक मंच पर अपना खाता है, वेबसाइट से लिंक'), tr('Create one account in the library\'s name and link it from the library pages.', 'पुस्तकालय के नाम से एक खाता बनाएँ और पुस्तकालय पृष्ठों से लिंक करें।')],
      ['own_active', 'E2', W.E2, tr('The library\'s own YouTube channel has uploads in the last 12 months (read from its public feed)', 'पुस्तकालय के अपने YouTube चैनल पर पिछले 12 माह में अपलोड (सार्वजनिक फ़ीड से पढ़ा गया)'), tr('Upload recorded training sessions, orientation talks or event recordings to a library YouTube channel at least a few times a year.', 'रिकॉर्ड किए प्रशिक्षण सत्र, परिचय वार्ताएँ या कार्यक्रम रिकॉर्डिंग पुस्तकालय YouTube चैनल पर वर्ष में कुछ बार अवश्य अपलोड करें।')],
      ['own_multi', 'E3', W.E3, tr('Own accounts on two or more platforms', 'दो या अधिक मंचों पर अपने खाते'), tr('Add a second platform only when it can be kept up.', 'दूसरा मंच तभी जोड़ें जब उसे नियमित रखा जा सके।')],
      ['inst_linked', 'E4', W.E4, tr('Institution accounts are linked from the library pages', 'संस्थान के खाते पुस्तकालय पृष्ठों से लिंक'), tr('Link the institution\'s accounts too, so readers find library news there.', 'संस्थान के खाते भी लिंक करें, ताकि पाठक वहाँ पुस्तकालय समाचार पाएँ।')],
      ['inst_active', 'E5', W.E5, tr('A linked institution YouTube channel has uploads in the last 12 months', 'लिंक किए गए संस्थान YouTube चैनल पर पिछले 12 माह में अपलोड'), tr('Ask the institution media cell to carry library sessions on its channel.', 'संस्थान मीडिया प्रकोष्ठ से पुस्तकालय सत्र अपने चैनल पर दिखाने का अनुरोध करें।')],
      ['outreach_record', 'D6 + D8', W.outreach_record, tr('Outreach record from dimensions D6 and D8', 'आयाम D6 और D8 से आउटरीच अभिलेख'), tr('Keep events, newsletters and new-arrival lists on the web, with dates.', 'कार्यक्रम, समाचार-पत्रिकाएँ और नवागत सूचियाँ तिथियों सहित वेब पर रखें।')],
      ['feedback_channel', 'F1', W.F1, tr('A feedback or suggestion channel is offered', 'प्रतिक्रिया या सुझाव मार्ग उपलब्ध'), tr('Offer a short feedback form; the LibQUAL+-style survey on this portal can be used as a model.', 'संक्षिप्त प्रतिक्रिया प्रपत्र दें; इस पोर्टल का LibQUAL+ शैली सर्वेक्षण नमूने के रूप में प्रयोग हो सकता है।')],
      ['feedback_published', 'F2', W.F2, tr('User testimonials or feedback outcomes are published', 'उपयोक्ता प्रशंसापत्र या प्रतिक्रिया परिणाम प्रकाशित'), tr('Publish what users said and what changed as a result ("You said, we did").', 'उपयोक्ताओं ने क्या कहा और परिणामस्वरूप क्या बदला, प्रकाशित करें ("आपने कहा, हमने किया")।')]
    ];
    return `<div class="tblwrap card" style="padding:0" tabindex="0" role="region" aria-label="${tr('Engagement and Outreach Index components', 'सहभागिता एवं आउटरीच सूचकांक घटक')}"><table class="tbl"><caption class="sr">${tr('Engagement and Outreach Index components', 'सहभागिता एवं आउटरीच सूचकांक घटक')}</caption><thead><tr><th scope="col">${tr('Component', 'घटक')}</th><th scope="col">${tr('Points', 'अंक')}</th>${C ? `<th scope="col">${esc(nm(L))}</th>` : ''}<th scope="col">${tr('What raises it', 'इसे क्या बढ़ाता है')}</th></tr></thead><tbody>${comp.map(c => `<tr><th scope="row"><span class="tiny muted">${c[1]}</span> ${c[3]}</th><td>${c[2] ?? '–'}</td>${C ? `<td>${C[c[0]] === undefined ? '–' : fmt(C[c[0]])}${(C[c[0]] || 0) < (c[2] || 0) ? ' <span class="imp-open" title="' + tr('Room to improve', 'सुधार की गुंजाइश') + '">○</span>' : ' <span class="imp-done" title="' + tr('Full points', 'पूर्ण अंक') + '">●</span>'}</td>` : ''}<td class="small">${c[4]}</td></tr>`).join('')}</tbody></table></div><p class="tiny muted">${esc((D.engagement_meta || {}).status || '')} ${esc((D.engagement_meta || {}).not_readable || '')}</p>`;
  }

  function web() {
    const pts = [
      [tr('Link the library from the institution home page', 'संस्थान मुखपृष्ठ से पुस्तकालय लिंक करें'), tr('Use the plain word "Library" in the main menu. Libraries that cannot be reached from the home page are hard for users, search engines and assessors to find.', 'मुख्य मेनू में सरल शब्द "Library / पुस्तकालय" रखें। मुखपृष्ठ से न पहुँचने वाले पुस्तकालय उपयोक्ताओं, खोज इंजनों और मूल्यांकनकर्ताओं को कठिनाई से मिलते हैं।')],
      [tr('Give each service its own page and a plain title', 'प्रत्येक सेवा का अपना पृष्ठ और सरल शीर्षक दें'), tr('"Inter-library loan", "Plagiarism check", "Remote access": readers search for these words, and so does every evidence reader.', '"अंतर-पुस्तकालय ऋण", "साहित्यिक चोरी जाँच", "रिमोट एक्सेस": पाठक इन्हीं शब्दों से खोजते हैं।')],
      [tr('Write in web text, not only in PDFs or images', 'केवल PDF या चित्र में नहीं, वेब पाठ में लिखें'), tr('Text inside scanned notices and posters cannot be read by screen readers or search engines.', 'स्कैन की गई सूचनाओं और पोस्टरों का पाठ स्क्रीन रीडर या खोज इंजन नहीं पढ़ पाते।')],
      [tr('Keep the site reachable and current', 'साइट को सुलभ और अद्यतन रखें'), tr('Use HTTPS, avoid broken links, and date the pages that change (hours, events, new arrivals).', 'HTTPS प्रयोग करें, टूटे लिंक से बचें, और बदलने वाले पृष्ठों (समय, कार्यक्रम, नवागत) पर तिथि दें।')],
      [tr('Publish in Hindi or the regional language as well as English', 'अंग्रेज़ी के साथ हिंदी या क्षेत्रीय भाषा में भी प्रकाशित करें'), tr('GIGW 3.0 asks government websites for bilingual content; it also widens the audience.', 'GIGW 3.0 सरकारी वेबसाइटों से द्विभाषी सामग्री की अपेक्षा करता है; इससे पाठक वर्ग भी बढ़ता है।')],
      [tr('Make research visible', 'शोध को दृश्य बनाएँ'), tr('Repository, theses, IRINS, ORCID and Vidwan profiles, and an open-access policy together form dimension D5.', 'भंडार, शोध-प्रबंध, IRINS, ORCID एवं विद्वान प्रोफ़ाइल और खुली पहुँच नीति मिलकर आयाम D5 बनाते हैं।')]
    ];
    return `<ol class="imp-web">${pts.map(p => `<li><b>${p[0]}</b><span class="small">${p[1]}</span></li>`).join('')}</ol>`;
  }

  function pickLib(cur) {
    const opts = scored().slice().sort((a, b) => nm(a).localeCompare(nm(b))).map(l => `<option value="${l.key}" ${l.key === cur ? 'selected' : ''}>${esc(nm(l) + ' · ' + l.state)}</option>`).join('');
    return `<form class="card imp-pick" id="imp-form"><label><span>${tr('Show the guidance for one library', 'एक पुस्तकालय हेतु मार्गदर्शन देखें')}</span><select id="imp-lib"><option value="">${tr('General guidance (all libraries)', 'सामान्य मार्गदर्शन (सभी पुस्तकालय)')}</option>${opts}</select></label></form>`;
  }

  function view() {
    const id = QS().get('lib'), L = id && LIB[id] && !LIB[id].live ? LIB[id] : null;
    const all = items();
    const kinds = Object.keys(KIND);
    let body = pickLib(L ? L.key : '') + `<p class="cmp-tools"><button type="button" class="btn" id="imp-xlsx">${tr('Download this guidance (Excel)', 'यह मार्गदर्शन डाउनलोड करें (Excel)')}</button><button type="button" class="btn" id="imp-csv">CSV</button></p>`;
    body += `<div class="imp-kinds">${kinds.map(k => `<div class="imp-kind" style="--kc:${KIND[k][2]}"><b>${esc(T(KIND[k][0]))}</b><span class="tiny">${esc(T(KIND[k][1]))}</span></div>`).join('')}</div>`;
    if (L) {
      const NS = it => window.LIBRAUC && LIBRAUC.notSuggested(L, it.id);
      const miss = all.filter(it => !L.marks[it.id] && !NS(it)).map(it => ({ it, g: gainOf(L, it.id) }));
      const nsN = all.filter(it => !L.marks[it.id] && NS(it)).length, doneL = all.filter(it => L.marks[it.id]);
      const m = Object.assign({}, L.marks); miss.forEach(x => m[x.it.id] = 1);
      const quick = miss.filter(x => ['pub', 'link'].includes(kindOf(x.it)));
      const mq = Object.assign({}, L.marks); quick.forEach(x => mq[x.it.id] = 1);
      const sq = LIBRAPlan.score(mq, L.module).TSC;
      body += `<section class="sec imp-lib"><div class="imp-lib__h">${ring(L, 92)}<div><p class="kicker">${esc(groupName(L.type))} · ${esc(L.state)}</p><h2><a href="#/library/${L.key}">${esc(L.name)}</a></h2><p>${tr('Score', 'अंक')} <b>${fmt(L.TSC)}</b> ${band(L.band)} · ${tr('place', 'स्थान')} ${L.rank} / ${L.n} · ${tr('practices seen', 'दिखी प्रथाएँ')}: <b>${doneL.length}</b> · ${tr('suggestions', 'सुझाव')}: <b>${miss.length}</b></p><p class="small muted">${tr('A suggestion means only that the practice was not seen on the public pages read; many libraries do things they do not publish. If yours does, press "We have or maintain this".', 'सुझाव का अर्थ केवल इतना है कि पढ़े गए सार्वजनिक पृष्ठों पर यह प्रथा नहीं दिखी; कई पुस्तकालय ऐसे कार्य करते हैं जिन्हें वे प्रकाशित नहीं करते। यदि आपका पुस्तकालय करता है, तो "यह हमारे पास है या हम इसे बनाए रखते हैं" दबाएँ।')}${nsN ? ' ' + tr(`${nsN} checks are not suggested at all: staff qualifications and posts, which the recruitment rules already cover, and extra social platforms once one is active.`, `${nsN} जाँचें सुझाई ही नहीं जातीं: कर्मी योग्यता और पद, जिन्हें भर्ती नियम पहले से नियंत्रित करते हैं, तथा एक मंच सक्रिय होने पर अतिरिक्त सोशल मंच।`) : ''}</p><p class="small">${quick.length ? tr(`${quick.length} of these are publishing or linking tasks. If only those were published, the planner rule projects ${fmt(sq)} (a projection, not a score).`, `इनमें से ${quick.length} प्रकाशन या लिंक कार्य हैं। केवल इन्हें प्रकाशित करने पर योजनाकार नियम ${fmt(sq)} का अनुमान देता है (अनुमान, अंक नहीं)।`) : tr('No publishing or linking tasks remain; the open checks need new or extended services.', 'कोई प्रकाशन या लिंक कार्य शेष नहीं; खुली जाँचों हेतु नई या विस्तारित सेवाएँ चाहिए।')}</p><p class="small"><a href="${href('library/' + L.key, { tab: 'planner' })}">${tr('Try these in the score planner', 'इन्हें स्कोर योजनाकार में आज़माएँ')}</a> · <a href="${href('compare', { ids: [L.key].concat(LIBRARankings.peers(L.type).filter(x => x.key !== L.key).slice(0, 2).map(x => x.key)).join(',') })}">${tr('Compare with the leaders of its group', 'अपने समूह के अग्रणियों से तुलना करें')}</a> · <a href="${href('reply', { lib: L.key })}">${tr('Right of reply', 'उत्तर का अधिकार')}</a></p></div></div>
      <details class="imp-done-list"><summary><b>${tr('Already followed', 'पहले से पालन')}</b> <span class="tiny muted">(${doneL.length})</span></summary><ul class="imp-dl">${doneL.map(it => `<li><span class="imp-done" aria-hidden="true">&#10003;</span> <b>${esc(it.id)}</b> ${esc(il(it))} <span class="uc-st uc-st--done">${tr('Done', 'पूर्ण')}</span></li>`).join('')}</ul></details>
      <p class="small"><a href="${href('library/' + L.key, { tab: 'people' })}">${tr('See the staff and user-centric record of this library', 'इस पुस्तकालय का कर्मी एवं उपयोगकर्ता-केंद्रित रिकॉर्ड देखें')}</a></p>
      ${kinds.map(k => { const xs = miss.filter(x => kindOf(x.it) === k).sort((a, b) => b.g - a.g); return xs.length ? `<h3 class="imp-h3" style="--kc:${KIND[k][2]}">${esc(T(KIND[k][0]))} <span class="tiny muted">(${xs.length})</span></h3><ol class="imp-list">${xs.map(x => itemRow(x.it, L)).join('')}</ol>` : ''; }).join('') || `<p class="note">${tr('Every check is found for this library.', 'इस पुस्तकालय हेतु प्रत्येक जाँच मिली है।')}</p>`}
      <p class="tiny muted">${tr('Numbers after each check are score points gained if that check alone were published (published rule; other libraries unchanged). Publish only services that are really offered: every mark is checked against the public page.', 'प्रत्येक जाँच के बाद की संख्या वह अंक-लाभ है जो केवल उसी जाँच के प्रकाशन से मिलेगा (प्रकाशित नियम; अन्य पुस्तकालय अपरिवर्तित)। केवल वही सेवाएँ प्रकाशित करें जो वास्तव में दी जाती हैं: प्रत्येक चिह्न सार्वजनिक पृष्ठ से जाँचा जाता है।')}</p></section>
      <section class="sec"><h2>${tr('Social presence and feedback', 'सामाजिक उपस्थिति एवं प्रतिक्रिया')}</h2>${visibility(L)}</section>`;
    } else {
      body += `<section class="sec"><h2>${tr('How the ranking reads staff and users', 'रैंकिंग कर्मियों और उपयोगकर्ताओं को कैसे पढ़ती है')}</h2>${window.LIBRAUC ? LIBRAUC.overview() : ''}</section>
      <section class="sec"><h2>${tr('Services, check by check', 'सेवाएँ, जाँच-दर-जाँच')}</h2><p class="small muted">${tr('Each dimension lists its checks with a practical action, the share of libraries where it is already found, and up to three libraries where it can be seen.', 'प्रत्येक आयाम अपनी जाँचें व्यावहारिक कार्य, उन पुस्तकालयों का अंश जहाँ यह पहले से मिला, और अधिकतम तीन उदाहरण पुस्तकालयों सहित दिखाता है।')}</p>${D.core.map(d => `<details class="imp-dim"><summary><span class="sw" style="background:${dimcol(d.id)}"></span><b>${esc(d.id)} ${esc(dn(d))}</b> <span class="tiny muted">${tr('weight', 'भार')} ${d.weight} · ${d.items.length} ${tr('checks', 'जाँचें')}</span></summary><p class="tiny muted">${tr('Basis', 'आधार')}: ${esc(d.std)}</p><ol class="imp-list">${d.items.map(it => itemRow(it, null)).join('')}</ol></details>`).join('')}<details class="imp-dim"><summary><span class="sw" style="background:#1a4480"></span><b>${tr('Academic module', 'शैक्षणिक मॉड्यूल')}</b> <span class="tiny muted">${tr('25% of the score', 'अंक का 25%')} · ${(D.modules.Academic || []).length} ${tr('checks', 'जाँचें')}</span></summary><ol class="imp-list">${(D.modules.Academic || []).map(it => itemRow(it, null)).join('')}</ol></details></section>
      <section class="sec"><h2>${tr('Social presence and feedback', 'सामाजिक उपस्थिति एवं प्रतिक्रिया')}</h2><p class="small muted">${tr('How the Engagement and Outreach Index is built, and what raises each part. It is shown beside the score and does not change it.', 'सहभागिता एवं आउटरीच सूचकांक कैसे बनता है और प्रत्येक भाग को क्या बढ़ाता है। यह अंक के साथ दिखाया जाता है, उसे बदलता नहीं।')}</p>${visibility(null)}</section>`;
    }
    body += `<section class="sec"><h2>${tr('Visibility on the web: six habits', 'वेब पर दृश्यता: छह आदतें')}</h2>${web()}</section>
    <section class="sec"><div class="note small">${tr('This guidance is editorial: it explains what each published check looks for and how libraries usually meet it. It does not add marks. After a page is published, anyone can test it on the <a href="#/measure">Measure</a> page; the next capture will read it, and a library may also use the <a href="#/reply">right of reply</a>.', 'यह मार्गदर्शन संपादकीय है: यह बताता है कि प्रत्येक प्रकाशित जाँच क्या खोजती है और पुस्तकालय प्रायः उसे कैसे पूरा करते हैं। यह चिह्न नहीं जोड़ता। पृष्ठ प्रकाशित होने के बाद कोई भी उसे <a href="#/measure">मापें</a> पृष्ठ पर जाँच सकता है; अगला संग्रह उसे पढ़ेगा, और पुस्तकालय <a href="#/reply">उत्तर का अधिकार</a> भी प्रयोग कर सकता है।')}</div></section>`;
    return page(tr('Better services', 'बेहतर सेवाएँ'), L ? tr('How this library can improve its services and visibility', 'यह पुस्तकालय अपनी सेवाएँ और दृश्यता कैसे सुधारे') : tr('How to improve library services and visibility', 'पुस्तकालय सेवाएँ और दृश्यता कैसे सुधारें'), tr('Practical steps for each of the 69 checks, sorted into four kinds of work, with real examples from libraries where each check is already found.', '69 जाँचों में से प्रत्येक हेतु व्यावहारिक कदम, चार प्रकार के कार्यों में बँटे, उन पुस्तकालयों के वास्तविक उदाहरणों सहित जहाँ प्रत्येक जाँच पहले से मिली है।'), body);
  }
  function rows(L) {
    const K = { pub: 'Publish what you already do', link: 'Link a national or subscribed resource', svc: 'Start or extend a service', out: 'Outreach and social presence' };
    const h = ['Check', 'Criterion', 'Dimension', 'Kind of work', 'Action', 'Action (Hindi)', 'Found at (% of all scored libraries)'].concat(L ? ['Library ID', 'Found in own peer group (%)', 'Met here (1/0)', 'Score gain if published alone'] : []);
    const out = [h];
    items().filter(it => !L || !L.marks[it.id]).forEach(it => { const r = [it.id, it.label, it.dim ? it.dim.id + ' ' + it.dim.name : 'Academic module', K[kindOf(it)], G[it.id][1], G[it.id][2], pct(it.id)]; if (L) r.push(L.key, pct(it.id, L.type), L.marks[it.id] ? 1 : 0, Math.round(gainOf(L, it.id) * 100) / 100); out.push(r); });
    return out;
  }
  function wire() {
    $$('[data-imp-dec]').forEach(b => { b.onclick = () => { const lib = QS().get('lib'); if (!lib || !window.LIBRAUC) return; const id = b.dataset.impDec; LIBRAUC.declare(lib, id, b.getAttribute('aria-pressed') !== 'true'); render(false); setTimeout(() => { const nb = document.querySelector(`[data-imp-dec="${id}"]`); if (nb) nb.focus(); }, 0); }; });
    const s = $('#imp-lib'); if (s) s.onchange = () => { location.hash = href('improve', { lib: s.value }); };
    const id = QS().get('lib'), L = id && LIB[id] && !LIB[id].live ? LIB[id] : null;
    const base = 'libra_india_guidance' + (L ? '_' + L.key : '_all_checks');
    const about = LIBRAExport.aboutOf({ Note: 'Editorial guidance. It adds no marks; a mark is given only when the service is visible on the library\'s own public pages.', Library: L ? L.name : 'all' });
    const x = $('#imp-xlsx'), c = $('#imp-csv');
    if (x) x.onclick = () => LIBRAExport.write('xlsx', base, rows(L), about);
    if (c) c.onclick = () => LIBRAExport.write('csv', base, rows(L), about);
  }
  ROUTES.improve = [() => view(), () => wire(), 'Better services'];
  window.LIBRAImprove = { G, kindOf };
})();
