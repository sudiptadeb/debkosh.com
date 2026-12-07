"""Wordmarks for the project family: Space Grotesk 700 outlines plus one idea per project.
Units are font units (1000 per em), y up; build() returns SVG markup and bounds."""
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
import os
from fontTools.varLib.instancer import instantiateVariableFont
F=instantiateVariableFont(TTFont(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','public','fonts','space-grotesk-var.woff2')),{'wght':700}); GS=F.getGlyphSet(); CM=F.getBestCmap(); HM=F['hmtx']
INK='#0F1419'; SKY='#0EA5E9'
def gb(n):
  p=BoundsPen(GS); GS[n].draw(p); return p.bounds
S=round(gb(CM[ord('l')])[2]-gb(CM[ord('l')])[0])
XH=F['OS/2'].sxHeight; ASC=round(gb(CM[ord('d')])[3]); DESC=round(gb(CM[ord('y')])[1])
TR=-14
_cid=0
def contours(n):
  r=RecordingPen(); GS[n].draw(r); cs=[]; cur=[]
  for op,a in r.value:
    cur.append((op,a))
    if op in('closePath','endPath'): cs.append(cur); cur=[]
  out=[]
  for c in cs:
    sp=SVGPathPen(GS); bp=BoundsPen(GS)
    for op,a in c: getattr(sp,op)(*a); getattr(bp,op)(*a)
    out.append((sp.getCommands(),bp.bounds))
  return out
def layout(text,gaps={}):
  x=0; L=[]
  for i,ch in enumerate(text):
    x+=gaps.get(i,0)
    n=CM[ord(ch)]
    if ch=='i' and '_dotless' in gaps: n=CM.get(0x131,n)
    sp=SVGPathPen(GS); GS[n].draw(sp); b=gb(n)
    L.append(dict(ch=ch,n=n,x=x,d=sp.getCommands(),b=(b[0]+x,b[1],b[2]+x,b[3]),cx=x+(b[0]+b[2])/2))
    x+=HM[n][0]+TR
  return L,x
def poly(pts,fill): return f'<path d="M{" L".join(f"{a:.0f},{b:.0f}" for a,b in pts)}Z" fill="{fill}"/>'
def rect(x0,y0,x1,y1,fill): return poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],fill)

def build(proj,text,ink,sky):
  """returns (inner svg in font units y-up, bounds)"""
  gaps={}
  if proj in('deskrig','amarit'): gaps['_dotless']=1
  if proj=='etchosts' and 'c' in text and 'h' in text: gaps[text.index('h')]=S*2.6
  if proj=='synckosh' and 'o' in text: gaps[text.index('o')+1]=(gb(CM[ord('o')])[2]-gb(CM[ord('o')])[0])/2*1.3+30
  L,W=layout(text,gaps); ex=[]; bx=[]; XL=[]
  by={l['ch']:l for l in L}; idx=lambda c,k=0:[l for l in L if l['ch']==c][k]
  G=lambda l:l
  if proj=='memd':
    m=L[0]; d=L[-1]
    top=ASC+S*2.5
    ex.append(rect(m['b'][0],top-S,d['b'][2],top,ink)); ex.append(rect(d['b'][2]-S,XH,d['b'][2],top,ink))
    for l in L[:-1]:
      ex.append(rect(l['cx']-S/2,XH+S*0.6,l['cx']+S/2,top-S,ink))
    bx.append(top)
  if proj=='memd-m':
    m=L[0]; top=XH+S*2.3
    ex.append(rect(m['b'][0],top-S,m['b'][2],top,ink))
    for x in (m['b'][0],(m['b'][0]+m['b'][2])/2-S/2,m['b'][2]-S):
      ex.append(rect(x,XH+S*0.5,x+S,top-S,ink))
    bx.append(top)
  if proj=='keykosh':
    k=L[0]; r=S*1.9; sw=S*0.9; cx=k['b'][0]+S/2; cy=ASC+r-sw*0.6
    ex.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r-sw/2:.0f}" fill="none" stroke="{sky}" stroke-width="{sw:.0f}"/>'); bx.append(cy+r); XL.append(cx-r)
  if proj=='project-b':  # the b drawn as in the icon: its bowl is a window whose top bar is the shell
    b=L[-1]; b['skip']=True; x0=b['b'][0]; W=b['b'][2]-b['b'][0]; H=XH+S*0.15
    ex.append(rect(x0,0,x0+S,ASC,ink))
    ex.append(f'<path d="M{x0:.0f},0H{x0+W:.0f}V{H:.0f}H{x0:.0f}Z M{x0+S:.0f},{S:.0f}V{H-S:.0f}H{x0+W-S:.0f}V{S:.0f}Z" fill="{ink}" fill-rule="evenodd"/>')
    ih=H-2*S; ex.append(rect(x0+S,H-S-ih*0.28,x0+W-S,H-S,sky))
  if proj=='debkosh':
    asc=[l for l in L if l['ch'] in 'dbkh']
    ex.append(rect(asc[0]['b'][0],ASC-2,asc[-1]['b'][2],ASC+S*0.8,ink)); bx.append(ASC+S*0.8)
  if proj=='amarit' and 'i' in text:
    i=[l for l in L if l['ch']=='i'][0]; r=S*0.95; cx=i['cx']; cy=XH+S*0.75+r; w=S*0.62
    import math
    a1,a2=math.radians(70),math.radians(70+290)
    p1=(cx+r*math.cos(a1),cy+r*math.sin(a1)); p2=(cx+r*math.cos(a2),cy+r*math.sin(a2))
    ex.append(f'<path d="M{p1[0]:.0f},{p1[1]:.0f} A{r:.0f},{r:.0f} 0 1 1 {p2[0]:.0f},{p2[1]:.0f}" fill="none" stroke="{sky}" stroke-width="{w:.0f}"/>')
    hx,hy=p2; ex.append(poly([(hx-S*0.55,hy+S*0.25),(hx+S*0.35,hy+S*0.6),(hx+S*0.1,hy-S*0.45)],sky)); bx.append(cy+r+w)
  if proj=='termulaa':
    x0=L[-1]['b'][2]+S*0.7; ex.append(rect(x0,0,x0+S*2.1,XH,sky)); W=x0+S*2.1
  if proj=='deskrig':
    i=[l for l in L if l['ch']=='i'][0]; h=S*3.0; tx=i['cx']-S*0.5; ty=XH+S*0.5+h
    ex.append(poly([(tx,ty),(tx,ty-h),(tx+h*0.3,ty-h*0.72),(tx+h*0.72,ty-h*0.72)],sky)); bx.append(ty)
  if proj=='synckosh':
    o=[l for l in L if l['ch']=='o'][0]; cs=contours(o['n']); outer=max(cs,key=lambda c:c[1][2]-c[1][0])[1]; inner=min(cs,key=lambda c:c[1][2]-c[1][0])[1]
    R=(outer[2]-outer[0])/2; sw=(outer[2]-outer[0]-(inner[2]-inner[0]))/2; rc=R-sw/2; cx=o['x']+(outer[0]+outer[2])/2; cy=(outer[1]+outer[3])/2
    o['skip']=True
    ex.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{rc:.0f}" fill="none" stroke="{ink}" stroke-width="{sw:.0f}"/>')
    ex.append(f'<circle cx="{cx+R*1.3:.0f}" cy="{cy:.0f}" r="{rc:.0f}" fill="none" stroke="{sky}" stroke-width="{sw:.0f}"/>')
  if proj=='gulal':
    a=[l for l in L if l['ch']=='g'][0]; cs=contours(a['n']); inner=min(cs,key=lambda c:(c[1][2]-c[1][0])*(c[1][3]-c[1][1]))
    global _cid; _cid+=1; ib=inner[1]; mid=(ib[1]+ib[3])/2; hgt=ib[3]-mid
    cols=['oklch(0.58 0.15 240)','oklch(0.72 0.14 232)','oklch(0.86 0.09 230)']
    bands=''.join(f'<rect x="{ib[0]-5:.0f}" y="{mid+hgt*i/3:.0f}" width="{ib[2]-ib[0]+10:.0f}" height="{hgt/3+2:.0f}" fill="{cols[i]}"/>' for i in range(3))
    ex.append(f'<clipPath id="gc{_cid}"><path d="{inner[0]}"/></clipPath><g transform="translate({a["x"]:.0f},0)"><g clip-path="url(#gc{_cid})">{bands}</g></g>')
  if proj=='etchosts' and 'h' in text and 'c' in text:
    h=[l for l in L if l['ch']=='h'][0]; x0=h['x']-S*2.6+S*0.2; sl=S*0.9
    ex.append(poly([(x0,DESC*0.6),(x0+S,DESC*0.6),(x0+S+sl*2.2,ASC),(x0+sl*2.2,ASC)],sky))
  glyphs=''.join(f'<path transform="translate({l["x"]:.0f},0)" d="{l["d"]}" fill="{ink}"/>' for l in L if not l.get('skip'))
  top=max([ASC]+bx); bot=min(l['b'][1] for l in L)
  if proj=='synckosh': bot=min(bot,DESC)
  x0=min([l['b'][0] for l in L]+XL); x1=max([l['b'][2] for l in L]+[W if proj=='termulaa' else 0])
  return glyphs+''.join(ex),(x0,bot,x1,top)

