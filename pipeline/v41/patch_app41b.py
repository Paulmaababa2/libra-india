p='/srv/libra/glpir-site/assets/app.js'
s=open(p,encoding='utf-8').read()
a=s.find("${tr('Live reading depends on public reader services")
assert a>0
b=s.find("')}",a)+3
new="${tr('Live reading sends only the web address you enter to two public reader services, r.jina.ai and, if that fails, api.allorigins.win, which return the page text to your browser. Nothing else is sent and nothing is stored by LIBRA India. Some government sites block automated access; the official register records such cases as not reachable.','लाइव पठन में आपके द्वारा दर्ज किया गया केवल वेब पता दो सार्वजनिक रीडर सेवाओं, r.jina.ai और उसके विफल होने पर api.allorigins.win, को भेजा जाता है, जो पृष्ठ का पाठ आपके ब्राउज़र को लौटाती हैं। इसके अलावा कुछ नहीं भेजा जाता और LIBRA India कुछ भी संग्रहीत नहीं करता। कुछ सरकारी साइटें स्वचालित पहुँच रोकती हैं; आधिकारिक रजिस्टर में ऐसे मामले उपलब्ध नहीं के रूप में दर्ज हैं।')}"
s=s[:a]+new+s[b:]
open(p,'w',encoding='utf-8').write(s);print('ok')
