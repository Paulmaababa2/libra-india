"""Release 4.0.1: version history, audit-revision note and recommended citation on the Method page (bilingual)."""
p = '/srv/libra/glpir-site/assets/app.js'
s = open(p, encoding='utf-8').read()
anchor = "  <section class=\"sec\"><h2>${tr('What changed in release 4.0',"
assert s.count(anchor) == 1
REL = [
    ('4.0.1', 'Data audit: website addresses, duplicate and merged listings, map positions, two omitted Institutes of National Importance, record verification levels. Scores unchanged.',
     'डेटा लेखा-परीक्षा: वेबसाइट पते, दोहरी और विलयित प्रविष्टियाँ, मानचित्र स्थान, दो छूटे राष्ट्रीय महत्व के संस्थान, अभिलेख सत्यापन स्तर। अंक अपरिवर्तित।'),
    ('4.0', 'Library documents read under one rule; global reference benchmark.', 'एक नियम से पुस्तकालय दस्तावेज़ पढ़े गए; वैश्विक संदर्भ मानदंड।'),
    ('3.9', 'Further service pages; user interaction and innovation checks.', 'अतिरिक्त सेवा पृष्ठ; उपयोगकर्ता संवाद और नवाचार जाँचें।'),
    ('3.8', 'Good practice page and a pilot service desk.', 'उत्तम प्रथा पृष्ठ और प्रायोगिक सेवा डेस्क।'),
    ('3.7', 'Comparison, guidance and research downloads.', 'तुलना, मार्गदर्शन और शोध डाउनलोड।'),
    ('3.6', 'Social media engagement, user feedback and NIRF context; score planner.', 'सोशल मीडिया सहभागिता, उपयोगकर्ता प्रतिक्रिया और NIRF संदर्भ; अंक योजनाकार।'),
    ('3.5', 'Library-by-library re-check; conferences and professional associations.', 'प्रत्येक पुस्तकालय की पुनः जाँच; सम्मेलन और व्यावसायिक संघ।'),
    ('3.4', 'Academic institutions only; same rules for every library; right of reply.', 'केवल शैक्षणिक संस्थान; हर पुस्तकालय के लिए समान नियम; उत्तर का अधिकार।'),
    ('3.3', 'User feedback layer.', 'उपयोगकर्ता प्रतिक्रिया स्तर।'),
    ('3.1 to 3.2', 'Downloads, staff criteria and the first data corrections.', 'डाउनलोड, कर्मचारी मानदंड और पहले डेटा सुधार।'),
]
rows = ''.join("<tr><th scope=\"row\">%s</th><td>${tr(%r,%r)}</td></tr>" % (v, e, h) for v, e, h in REL)
cite_en = "LIBRA India. (2026). <i>LIBRA India: Service quality ranking of government libraries in India</i> (Release ${esc((D.revision&&D.revision.id)||D.framework.version)}) [Web portal and data set]. https://YOUR-USERNAME.github.io/libra-india"
new = ("  <section class=\"sec\" id=\"versions\"><h2>${tr('Version history and citation','संस्करण इतिहास और उद्धरण')}</h2>"
       "<p>${tr('Each release keeps the earlier corrections in the corrections log on the Data page. Release 4.0.1 changed records, not the scoring rules: framework version '+esc(D.framework.version)+' still applies.','प्रत्येक संस्करण पिछले सुधारों को डेटा पृष्ठ के सुधार-लॉग में रखता है। संस्करण 4.0.1 ने अभिलेख बदले, अंकन नियम नहीं: ढाँचा संस्करण '+esc(D.framework.version)+' ही लागू है।')}</p>"
       "<div class=\"tblwrap\"><table class=\"tbl\"><caption class=\"sr-only\">${tr('Releases','संस्करण')}</caption><thead><tr><th scope=\"col\">${tr('Release','संस्करण')}</th><th scope=\"col\">${tr('Main change','मुख्य परिवर्तन')}</th></tr></thead><tbody>" + rows + "</tbody></table></div>"
       "<h3>${tr('Recommended citation (APA 7)','अनुशंसित उद्धरण (APA 7)')}</h3><p class=\"cite-line\">" + cite_en + "</p>"
       "<p class=\"muted\">${tr('LIBRA India is an independent project. It is not an official ranking and is not endorsed by the UGC, the Ministry of Education, NIRF or any institution listed.','LIBRA India एक स्वतंत्र परियोजना है। यह आधिकारिक रैंकिंग नहीं है और UGC, शिक्षा मंत्रालय, NIRF या सूचीबद्ध किसी संस्थान द्वारा समर्थित नहीं है।')}</p></section>\n")
s = s.replace(anchor, new + anchor, 1)
open(p, 'w', encoding='utf-8').write(s)
print('patched')
