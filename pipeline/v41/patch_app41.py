import re
p='/srv/libra/glpir-site/assets/app.js'
s=open(p,encoding='utf-8').read()
n0=len(s)
# 1 Hindi for every status in use
add="""'Same library page as in0187 (institution listed twice)':'वही पुस्तकालय पृष्ठ जो in0187 का है (संस्थान दो बार सूचीबद्ध)','Library site refuses access from outside India (checked 24 Dec 2026)':'पुस्तकालय साइट भारत के बाहर से पहुँच नहीं देती (24 दिसंबर 2026 को जाँची गई)','Website not reachable (checked 24 Dec 2026)':'वेबसाइट उपलब्ध नहीं (24 दिसंबर 2026 को जाँची गई)','Website refuses automated access (checked 24 Dec 2026)':'वेबसाइट स्वचालित पठन की अनुमति नहीं देती (24 दिसंबर 2026 को जाँची गई)','Verification pending: corrected website found, library not yet assessed':'सत्यापन लंबित: सही वेबसाइट मिली, पुस्तकालय का आकलन अभी नहीं हुआ','Verification pending: added in the 4.0 audit, library not yet assessed':'सत्यापन लंबित: 4.0 ऑडिट में जोड़ा गया, पुस्तकालय का आकलन अभी नहीं हुआ','Duplicate listing: former name of IIEST Shibpur (in0729), still listed by UGC':'दोहरी प्रविष्टि: IIEST शिबपुर (in0729) का पूर्व नाम, जो UGC सूची में अब भी है','Listed by UGC, now the Faculty of Dental Sciences of KGMU (in0299)':'UGC सूची में दर्ज, अब KGMU (in0299) का दंत विज्ञान संकाय',"""
k="const ST_HI={"
assert s.count(k)==1
s=s.replace(k,k+add,1)
s=s.replace("const status=s=>LANG==='hi'?ST_HI[s]||s:s;","const status=s=>LANG==='hi'?ST_HI[s]||s:s;\nconst VER_HI={'Verified':'सत्यापित','Partially verified':'आंशिक रूप से सत्यापित','Verification pending':'सत्यापन लंबित'};\nconst verLabel=v=>LANG==='hi'?(VER_HI[v]||v):v;",1)
# 2 unscored record card: verification level, listed address and note
old="<p class=\"small muted\">${esc(source)}</p>${geo?"
assert s.count(old)==1, s.count(old)
new="<p class=\"small\"><b>${tr('Record','अभिलेख')}:</b> ${esc(verLabel(r.verification||'Verification pending'))}${r.listed_website?' · '+tr('address as listed','सूची में दिया गया पता')+': '+esc(r.listed_website):''}${r.website?'':' · '+tr('Official website: not available','आधिकारिक वेबसाइट: उपलब्ध नहीं')}</p>${r.recheck_note?`<p class=\"small muted\">${esc(r.recheck_note)}</p>`:''}<p class=\"small muted\">${esc(source)}</p>${geo?"
s=s.replace(old,new,1)
# 3 corrections card and record verification card on the Data page
old2="None changes a score.`,"
i=s.find(old2);assert i>0
j=s.find("</p></article></div>",i)
seg_end=j+len("</p></article>")
card="""
   <article class="card"><h2 style="margin-top:0">${tr('Record verification','अभिलेख सत्यापन')}</h2><p class="small">${tr('Revision '+(D.revision?D.revision.id:'')+' ('+(D.revision?D.revision.date:'')+'): '+(D.revision?D.revision.corrections_added:0)+' register corrections from the pre-release audit (names, addresses, statuses, map positions; two missing Institutes of National Importance added; one non-academic body removed). Scores and ranks are unchanged.','संशोधन '+(D.revision?D.revision.id:'')+' ('+(D.revision?D.revision.date:'')+'): प्रकाशन-पूर्व ऑडिट से रजिस्टर में '+(D.revision?D.revision.corrections_added:0)+' सुधार (नाम, पते, स्थिति, मानचित्र स्थान; राष्ट्रीय महत्व के दो छूटे संस्थान जोड़े गए; एक गैर-शैक्षणिक संस्था हटाई गई)। अंक और स्थान अपरिवर्तित हैं।')}</p>${tbl([tr('Level','स्तर'),tr('Institutions','संस्थान'),tr('Meaning','अर्थ')],['Verified','Partially verified','Verification pending'].map(v=>[esc(verLabel(v)),D.register.filter(r=>(r.verification||'Verification pending')===v).length,esc(LANG==='hi'?({'Verified':'नाम, राज्य और प्रकार आधिकारिक सूची (UGC) से, और जाँच के समय आधिकारिक वेबसाइट उपलब्ध थी।','Partially verified':'आधिकारिक सूची में है पर वेबसाइट उपलब्ध नहीं या दी नहीं गई; या द्वितीयक सूची (मंत्रालय अधिसूचनाओं से संकलित राष्ट्रीय महत्व के संस्थान) से है और वेबसाइट उपलब्ध थी।','Verification pending':'केवल द्वितीयक सूची और वेबसाइट उपलब्ध नहीं, नए जोड़े गए अभिलेख, या दोहरे/विलयित चिह्नित अभिलेख।'})[v]:(D.verification_def||{})[v]||'')]))}<p class="small muted">${tr('Establishment years and contact details are not held in the register and are not inferred.','स्थापना वर्ष और संपर्क विवरण रजिस्टर में नहीं रखे गए हैं और अनुमान से नहीं भरे गए।')}</p></article>"""
s=s[:seg_end]+card+s[seg_end:]
# 4 attribution line bilingual
old3='<p class="tiny muted">Map boundaries: DataMeet, CC BY 4.0. Postal-code positions: GeoNames, CC BY 4.0. Place search: '
if old3 in s:
    a=s.find(old3);b=s.find('</p>',a)
    en=s[a+len('<p class="tiny muted">'):b]
    s=s[:a]+'<p class="tiny muted">${tr(\''+en.replace("'","\\'")+'\',\'मानचित्र सीमाएँ: DataMeet, CC BY 4.0। पिन-कोड स्थान: GeoNames, CC BY 4.0। स्थान खोज: © OpenStreetMap योगदानकर्ता, ODbL।\')}'+s[b:]
open(p,'w',encoding='utf-8').write(s)
print('ok',len(s)-n0)
