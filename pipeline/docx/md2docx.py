#!/usr/bin/env python3
"""Format existing Markdown content into a .docx (create pass, untracked)."""
from __future__ import annotations
import contextlib, os, re, shutil, sys, json
import docbuilder
TRACK_AUTHOR = "Snehasish Paul"
KNOWN_BINDING_GAPS = frozenset({"MoveCursorTo","EnterText","InsertBlankPage","GoToPage","SelectCurrentWord","RemoveSelection"})
class BindingGapError(AttributeError): pass
def ext(v):
    if not isinstance(v, docbuilder.CDocBuilderValue): return v
    if v.IsNull() or v.IsUndefined(): return None
    if v.IsBool(): return v.ToBool()
    if v.IsInt(): return v.ToInt()
    if v.IsDouble(): return v.ToDouble()
    if v.IsString(): return v.ToString()
    if v.IsArray(): return [ext(v[i]) for i in range(ext(v.GetLength()))]
    return v
def safe_call(obj, method, *args):
    try: return getattr(obj, method)(*args)
    except AttributeError: pass
    try: return obj.Call(method, *args)
    except AttributeError as e: raise BindingGapError(method) from e
@contextlib.contextmanager
def doc_session(path=None, fmt="docx", save_to=None, track=False):
    builder = docbuilder.CDocBuilder()
    if path: builder.OpenFile(path, "")
    else: builder.CreateFile(fmt)
    try:
        api = builder.GetContext().GetGlobal()["Api"]; doc = api.GetDocument()
        if track: safe_call(doc, "SetAssistantTrackRevisions", True, TRACK_AUTHOR)
        yield api, doc
        builder.SaveFile(fmt, os.path.abspath(save_to or path))
    finally:
        builder.CloseFile()
def get_style(doc, name):
    for cand in (name, name.title()):
        st = doc.GetStyle(cand)
        if isinstance(st, docbuilder.CDocBuilderValue) and not (st.IsUndefined() or st.IsNull()): return st
    al = doc.GetAllStyles(); t=(name or "").strip().lower()
    for i in range(ext(al.GetLength())):
        st=al[i]
        if (ext(st.GetName()) or "").strip().lower()==t: return st
    return None
def apply_style(para, doc, style_name):
    if not style_name: return
    st=get_style(doc, style_name)
    if st is None: raise ValueError(style_name)
    para.SetStyle(st)

FONT="Times New Roman"; BODY=22; SMALL=18
NAVY=(0x1E,0x4A,0x44)
def runs(api, para, text, size=BODY, bold_all=False, color=None):
    # **bold**, *italic*, `code` -> runs
    text=text.replace('`','')
    for part in re.split(r'(\*\*[^*]+\*\*|\*[^*]+\*)', text):
        if not part: continue
        r=api.CreateRun(); b=bold_all; it=False
        if part.startswith('**') and part.endswith('**'): part=part[2:-2]; b=True
        elif part.startswith('*') and part.endswith('*') and len(part)>2: part=part[1:-1]; it=True
        r.AddText(part); r.SetFontFamily('Nirmala UI' if re.search('[\u0900-\u097F]',part) else FONT); r.SetFontSize(size); r.SetBold(b); r.SetItalic(it)
        if color: r.SetColor(*color, False)
        para.AddElement(r)
def heading(api, doc, text, level):
    p=api.CreateParagraph(); apply_style(p, doc, f"Heading {level}")
    runs(api,p,text.replace('**',''),size={1:32,2:26,3:23}[level],bold_all=True,color=NAVY)
    p.SetSpacingBefore(240 if level>1 else 0); p.SetSpacingAfter(120); doc.Push(p)
def para(api, doc, text, size=BODY, indent=0, after=120):
    p=api.CreateParagraph(); runs(api,p,text,size=size); p.SetSpacingAfter(after)
    if indent: p.SetIndLeft(indent)
    doc.Push(p); return p
def table(api, doc, rows):
    head,data=rows[0],rows[1:]; nc=len(head)
    t=api.CreateTable(1,1); t.SetWidth("percent",100)
    r0=t.GetRow(0)
    for _ in range(nc-1): t.AddColumn(r0.GetCell(0), False)
    if data: t.AddRows(t.GetRow(0).GetCell(0), len(data), False)
    t.SetTableBorderAll("single",4,0,0x99,0x99,0x99)
    t.SetTableCellMarginLeft(80); t.SetTableCellMarginRight(80); t.SetTableCellMarginTop(30); t.SetTableCellMarginBottom(30)
    for ri,row in enumerate([head]+data):
        R=t.GetRow(ri)
        for ci in range(nc):
            v=row[ci] if ci<len(row) else ''
            c=R.GetCell(ci); p=c.GetContent().GetElement(0)
            if ri==0:
                c.SetShd("clear",*NAVY); runs(api,p,str(v).replace('**',''),size=SMALL,bold_all=True,color=(255,255,255))
            else:
                runs(api,p,str(v),size=SMALL)
            p.SetSpacingAfter(0); p.SetJc("left")
    t.GetRow(0).SetTableHeader(True)
    doc.Push(t)
    sp=api.CreateParagraph(); sp.SetSpacingAfter(0); sp.SetSpacingBefore(0); sp.SetFontSize(8); doc.Push(sp)
def parse_table(lines):
    rows=[]
    for l in lines:
        cells=[c.strip() for c in l.strip().strip('|').split('|')]
        if all(re.fullmatch(r':?-{2,}:?',c) for c in cells if c): continue
        rows.append(cells)
    return rows
def render(md, out, footer_text, title_page=None):
    lines=md.splitlines()
    with doc_session(path=None, save_to=out) as (api, doc):
        sec=doc.GetFinalSection(); sec.SetPageSize(11906,16838); sec.SetPageMargins(1418,1247,1418,1247)
        f=sec.GetFooter("default",True); fp=f.GetElement(0)
        r=fp.AddText(footer_text+"   Page "); fp.AddPageNumber(); fp.SetJc("center"); fp.SetFontSize(16); fp.SetFontFamily(FONT); fp.SetColor(0x55,0x55,0x55,False)
        i=0
        while i<len(lines):
            l=lines[i]
            if not l.strip(): i+=1; continue
            if l.startswith('<!--'):
                while '-->' not in lines[i]: i+=1
                i+=1; continue
            if l.strip()=='\\pagebreak':
                p=api.CreateParagraph(); p.AddPageBreak(); doc.Push(p); i+=1; continue
            m=re.match(r'^(#{1,3}) (.*)',l)
            if m: heading(api,doc,m.group(2),len(m.group(1))); i+=1; continue
            if l.lstrip().startswith('|'):
                blk=[]
                while i<len(lines) and lines[i].lstrip().startswith('|'): blk.append(lines[i]); i+=1
                table(api,doc,parse_table(blk)); continue
            m=re.match(r'^(\s*)[-*] (.*)',l)
            if m: para(api,doc,'\u2022  '+m.group(2),indent=360+180*(len(m.group(1))//2),after=60); i+=1; continue
            m=re.match(r'^(\s*)(\d+)\. (.*)',l)
            if m: para(api,doc,m.group(2)+'.  '+m.group(3),indent=360,after=60); i+=1; continue
            buf=[l.strip()]; i+=1
            while i<len(lines) and lines[i].strip() and not re.match(r'^(#|\||\s*[-*] |\s*\d+\. |\\pagebreak)',lines[i]): buf.append(lines[i].strip()); i+=1
            para(api,doc,' '.join(buf))
if __name__=='__main__':
    src,out,foot=sys.argv[1],sys.argv[2],sys.argv[3]
    render(open(src,encoding='utf-8').read(), out, foot)
    print('saved',out)
