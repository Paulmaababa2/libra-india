Q1_ADD=r'|advisory committee for (the )?(central )?library'
I6_ADD=r'|virtual (library )?tour of the (central )?library|virtual library tour|library virtual tour'
NA_GLOBAL={'RS6':'Shodhganga is an Indian national service','AC1':'INFLIBNET is an Indian national service','AC2':'ONOS and N-LIST are Indian national schemes','AC4':'NDLI is an Indian national service','X3':'Hindi and regional-language content is specific to India','M10':'ILA, IASLIC and CALIBER are Indian bodies','S3':'the pattern looks for Indian qualifications (M.Lib.I.Sc., UGC-NET)','AC3':'question-paper archives are an Indian examination practice'}
import re
NEGPLAN=re.compile(r"\b(do(es)? not|don't|not (yet )?(available|provided|offered)|no (discussion|group|study|separate)|planning to|plans? to|working on|will be (started|made|provided|available|uploaded)|proposed|under process|initial stage|coming soon|yet to)\b",re.I)
XTRA={'A7':re.compile(r'telecast|satellite|channels?|swayam prabha|dth|respond|reply|within 24|after 24|turnaround|due date|fee|fine',re.I),
      'I4':re.compile(r'heritage library|digital library of (india|the commons)|world digital|million books|wiley|archive of|database',re.I),
      'G3':re.compile(r'provides|offers|indexes|access to (over|more)|items about|archive|gutenberg|digital library|open access|consortium|institutes|free|largest|database',re.I)}
STRICT={'I4':r'digital collections?|digiti[sz]ed|heritage|rare (books|manuscripts|collection)','R1':r'institutional repository|dspace|eprints|digital repository',
        'I2':r'artificial intelligence|generative ai|\bai[- ](tools?|based|literacy|powered)|chatgpt|quillbot|agentic',
        'L3':r'events? calendar|upcoming events|library events|events? (and|&) activities|programmes? calendar|classes (&|and) events|what.s on'}
G3PRE=re.compile(r'library (has|holds|possesses)|collection (includes|of the library)|section has|our collection|we have|holdings|established in|total collection|collections? of',re.I)
def guarded(iid,rx,C,url=''):
    """C is clean text. Returns the first match that is not negated, planned or off-topic."""
    r=STRICT.get(iid,rx)
    if iid=='L3' and re.search(r'event',url,re.I): r=rx
    for m in re.finditer(r,C,re.I):
        w=C[max(0,m.start()-90):m.end()+90]
        if NEGPLAN.search(w): continue
        if iid in XTRA and XTRA[iid].search(w): continue
        if iid=='G3' and not G3PRE.search(C[max(0,m.start()-140):m.start()]): continue
        return m
    return None
