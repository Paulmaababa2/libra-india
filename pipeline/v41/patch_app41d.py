"""4.0.1: establishment year and UGC status on record pages; updated Data-page note (bilingual)."""
import re
p = '/srv/libra/glpir-site/assets/app.js'
s = open(p, encoding='utf-8').read()
# 1. data-page note
i = s.find("${tr('Establishment years and contact details are not held in the register and are not inferred.'")
j = s.find(")}", i) + 2
assert i > 0
note = ("${tr('Establishment years: '+D.register.filter(r=>r.established).length+' of '+D.register.length+' records, all Institutes of National Importance, from the Wikipedia list (a secondary source, not checked against the founding Acts). The UGC list gives no year, so universities show Not available. UGC recognition status (2(f), 12B) is shown where the UGC record matched one-to-one. Contact details are not held and are not inferred.',"
        "'स्थापना वर्ष: '+D.register.length+' में से '+D.register.filter(r=>r.established).length+' अभिलेख, सभी राष्ट्रीय महत्व के संस्थान, विकिपीडिया सूची से (द्वितीयक स्रोत, स्थापना अधिनियमों से नहीं मिलाया गया)। UGC सूची में वर्ष नहीं है, इसलिए विश्वविद्यालयों के लिए उपलब्ध नहीं दिखाया गया है। UGC मान्यता स्थिति (2(f), 12B) वहाँ दिखाई गई है जहाँ UGC अभिलेख एक-से-एक मिला। संपर्क विवरण नहीं रखे गए हैं और अनुमानित नहीं किए गए हैं।')}")
s = s[:i] + note + s[j:]
# 2. helper
helper = ("const recFacts=r=>{if(!r)return '';const e=r.established?esc(r.established)+' <span class=\"muted\">('+tr('Wikipedia list of Institutes of National Importance; not checked against the founding Act','राष्ट्रीय महत्व के संस्थानों की विकिपीडिया सूची; स्थापना अधिनियम से नहीं मिलाया गया')+')</span>':tr('Not available','उपलब्ध नहीं');"
          "return `<p class=\"small\"><b>${tr('Established','स्थापना')}:</b> ${e}${r.ugc_status?` · <b>${tr('UGC status','UGC स्थिति')}:</b> ${esc(r.ugc_status)}`:''} · <b>${tr('Contact details','संपर्क विवरण')}:</b> ${tr('Not available','उपलब्ध नहीं')}</p>`;};\n")
s = s.replace("const verTbl=", helper + "const verTbl=", 1)
# 3. unscored card: after Record line
a = "tr('Official website: not available'"
k = s.find(a); assert k > 0
k2 = s.find('</p>', k) + 4
s = s[:k2] + '${recFacts(r)}' + s[k2:]
# 4. scored profile: before the map-position line in the source block
b = "@@none@@"
cnt = s.count(b)
if cnt == 0:
    m = re.search(r"\$\{geo\?`<p class=\"small muted\">\$\{tr\('Map position','[^']*'\)\}: \$\{geo\.lat\}", s)
    assert m, 'anchor'
    s = s[:m.start()] + '${recFacts(r)}' + s[m.start():]
else:
    s = s.replace(b, '${recFacts(r)}' + b, 1)
open(p, 'w', encoding='utf-8').write(s)
print('ok')
