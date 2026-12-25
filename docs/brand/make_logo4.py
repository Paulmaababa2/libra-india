"""LIBRA India v4 identity: open book + ascending bars; wordmark outlined from Source Serif 4 / Source Sans 3 (SIL OFL)."""
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
NAVY='#142D40'; TEAL='#21665B'; GOLD='#B18B49'; SEC='#53616C'; WHITE='#FFFFFF'
def inst(path,**ax):
    f=TTFont(path); return instantiateVariableFont(f,ax)
SERIF=inst('fonts/SourceSerif4.ttf',wght=600,opsz=60); SANS=inst('fonts/SourceSans3.ttf',wght=600); SANSR=inst('fonts/SourceSans3.ttf',wght=400)
def text_path(font,s,x,y,size,track=0):
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font['head'].unitsPerEm; sc=size/upm; d=[]; cx=x
    for ch in s:
        g=cmap[ord(ch)]; pen=SVGPathPen(gs)
        gs[g].draw(TransformPen(pen,(sc,0,0,-sc,cx,y))); d.append(pen.getCommands())
        cx+=gs[g].width*sc+track
    return ' '.join(d), cx-track
def mark(pages=NAVY,b1=TEAL,b2=TEAL,b3=GOLD):
    return (f'<path d="M3 41C12 38.4 22.4 39 31 44V53C22.4 48 12 47.4 3 50Z" fill="{pages}"/>'
            f'<path d="M61 41C52 38.4 41.6 39 33 44V53C41.6 48 52 47.4 61 50Z" fill="{pages}"/>'
            f'<rect x="12" y="27" width="9" height="12.2" fill="{b1}"/><rect x="27.5" y="18" width="9" height="23.4" fill="{b2}"/><rect x="43" y="8" width="9" height="31.2" fill="{b3}"/>')
def svg(w,h,body,label='LIBRA India'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}"><title>{label}</title>{body}</svg>\n'
def horizontal(c1=NAVY,c2=TEAL,c3=GOLD,sub=SEC,pages=None):
    pages=pages or c1
    l,e1=text_path(SERIF,'LIBRA',80,40,34,1.2); i,e2=text_path(SANS,'India',e1+9,40,25,0.3)
    t,e3=text_path(SANSR,'Indian Government Library Service Ranking',81,62,13.2,0.15)
    W=int(max(e2,e3)+6)
    body=f'<g transform="translate(2 6)">{mark(pages,c2,c2,c3)}</g><path d="{l}" fill="{c1}"/><path d="{i}" fill="{c2}"/><rect x="81" y="47" width="{e3-81:.1f}" height="1" fill="{c3}"/><path d="{t}" fill="{sub}"/>'
    return svg(W,72,body,'LIBRA India, Indian Government Library Service Ranking')
def compact(c1=NAVY,c2=TEAL,c3=GOLD):
    l,e1=text_path(SERIF,'LIBRA',0,0,30,1); i,e2=text_path(SANS,'INDIA',0,0,13,4.2)
    # centre both lines under mark
    W=120; ox=(W-e1)/2; oi=(W-e2)/2
    l,_=text_path(SERIF,'LIBRA',ox,98,30,1); i,_=text_path(SANS,'INDIA',oi,117,13,4.2)
    body=f'<g transform="translate(28 4)">{mark(c1,c2,c2,c3)}</g><path d="{l}" fill="{c1}"/><path d="{i}" fill="{c2}"/>'
    return svg(W,124,body)
files={
 'libra_mark.svg':svg(64,64,mark()),
 'libra_mark_white.svg':svg(64,64,mark(WHITE,WHITE,WHITE,GOLD)),
 'libra_mark_mono.svg':svg(64,64,mark(NAVY,NAVY,NAVY,NAVY)),
 'libra_favicon.svg':svg(32,32,f'<rect width="32" height="32" rx="3" fill="{NAVY}"/><g transform="translate(0 1.5) scale(.5)">{mark(WHITE,"#9CC9BF","#9CC9BF",GOLD)}</g>'),
 'libra_logo_horizontal.svg':horizontal(),
 'libra_logo_horizontal_white.svg':horizontal(WHITE,'#BFDCD5',GOLD,'#D5DEE4',WHITE),
 'libra_logo_horizontal_mono.svg':horizontal(NAVY,NAVY,NAVY,NAVY),
 'libra_logo_compact.svg':compact(),
 'libra_logo_compact_mono.svg':compact(NAVY,NAVY,NAVY),
}
for k,v in files.items(): open(k,'w').write(v)
print(list(files))
