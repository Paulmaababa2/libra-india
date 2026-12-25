import json,re,glob
ITEMS=[
 ('S1','Librarian named with designation','पुस्तकालयाध्यक्ष का नाम एवं पदनाम',
  r"(?:dr\.?|prof\.?|mr\.?|ms\.?|mrs\.?|shri|smt\.?|sri)\s+[a-z][a-z .]{2,40}?[\s,|\-–()]{1,6}(?:university |chief |deputy |assistant |senior |institute |central |officiating |i/c |in-charge )*librarian\b|(?:university |chief |deputy |assistant |senior |central |officiating )*librarian\s*(?:\(i/c\)|in-charge)?\s*[:\-–,|]?\s*(?:dr\.?|prof\.?|mr\.?|ms\.?|mrs\.?|shri|smt\.?|sri)\s+[a-z]"),
 ('S2','Library staff list or directory','पुस्तकालय कर्मियों की सूची',
  r"library staff|staff of the (central )?library|library team|our team|meet the team|staff directory|who'?s who|library officials|library personnel|professional staff|staff members|library faculty"),
 ('S3','Professional qualifications of staff stated','कर्मियों की व्यावसायिक योग्यता',
  r"\bm\.?\s?lib\.?\s?(?:i\.?\s?)?sc\b|\bmlisc\b|\bmlis\b|\bb\.?\s?lib\.?\s?(?:i\.?\s?)?sc\b|\bblisc\b|ph\.?\s?d\.?\s*\(?(?:in )?(?:library|lis\b)|ugc[- ]?net|ugc[- ]?set|m\.?\s?phil\.?\s*\(?(?:in )?(?:library|lis\b)"),
 ('S4','Direct contact for library staff','पुस्तकालय कर्मियों से सीधा संपर्क',
  r"librarian@|library@|lib@|libr[a-z]*\.[a-z]+@|ask (?:a|the|our) librarian|contact (?:the )?librarian|librarian[^.]{0,40}(?:e-?mail|phone|tel|ext)"),
 ('S5','Staff training or professional development','कर्मियों का प्रशिक्षण एवं व्यावसायिक विकास',
  r"staff (?:training|development)|professional development|capacity building[^.]{0,30}(?:staff|librar)|training (?:programme|program|course)s? for (?:library )?(?:staff|professionals)|refresher (?:course|programme)|library professionals? (?:training|workshop|development)|continuing professional development|\bcpd\b"),
 ('S6','Staff strength or posts stated','कर्मियों की संख्या या स्वीकृत पद',
  r"\b\d{1,3}\s+(?:professional|semi-professional|non-professional|library|supporting|technical|qualified)\s+staff|staff strength|sanctioned (?:posts|strength)|no\.? of (?:library )?staff|number of (?:library )?staff|total staff|library manpower|manpower\s*:"),
]
if __name__=='__main__':
    C=json.load(open('../pipeline/crawl_merged.json'))
    ok=[x for x in C if x['status']=='captured' and x.get('quality')=='ok']
    for i,l,h,rx in ITEMS:
        R=re.compile(rx); n=0; ex=[]
        for x in ok:
            T=re.sub(r'\s+',' ',open(f"../pipeline/caps/{x['id']}.txt").read()).lower()
            m=R.search(T)
            if m: n+=1; ex.append(T[max(0,m.start()-30):m.end()+30]) if len(ex)<3 else None
        print(i,l,n,'/',len(ok),round(n/len(ok),3)); [print('   ',e.encode('ascii','replace').decode()) for e in ex]
