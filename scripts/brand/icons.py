"""Project icons on a 100-unit grid: icon(name, fg, sky, bg) returns SVG markup."""
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from wm import *
def P(pts): return 'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)+'Z'
def glyphicon(proj,text,fg,sky):
  inner,(x0,y0,x1,y1)=build(proj,text,fg,sky)
  w=x1-x0; h=y1-y0; s=(70 if proj=='debkosh' else 58)/max(w,h); cx=(x0+x1)/2; cy=(y0+y1)/2
  return f'<g transform="translate(50,50) scale({s:.4f},{-s:.4f}) translate({-cx:.0f},{-cy:.0f})">{inner}</g>'
def band_poly(cx,base,r,ya,yb,n=24):
  # region of dome (circle centre cx,base radius r, y<base) between ya<yb
  def xh(y): d=r*r-(base-y)**2; return math.sqrt(max(d,0))
  L=[(cx-xh(ya+(yb-ya)*i/n),ya+(yb-ya)*i/n) for i in range(n+1)]
  R=[(cx+xh(yb-(yb-ya)*i/n),yb-(yb-ya)*i/n) for i in range(n+1)]
  return P(L+R)
def icon(p,fg,sky,bg):
  sw=10
  if p=='project-b':  # leaf window: a stem, a sky top pane with two dots, and a leaf-shaped page below
    return (f'<path d="M21 22Q21 19 24 19H35Q38 19 38 22V53Q29 58 24.5 76.5Q23.5 79 21 77Z" fill="{fg}"/>'
      f'<path d="M27 82Q32 60 44 53H79Q82 53 82 56V63Q82 82 63 82Z" fill="{fg}"/>'
      f'<path d="M44 22Q44 19 47 19H57Q80 19 82 43Q82 48 78 48H44Z" fill="{sky}"/>'
      f'<circle cx="50" cy="27.5" r="2.2" fill="#FFFFFF"/><circle cx="50" cy="36.5" r="2.8" fill="#FFFFFF"/>')
  if p=='dlauncher':  # home: a roof over a 2x2 grid of app tiles, the door tile in sky
    def t(x,y,w,h,c): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}"/>'
    return (f'<path d="M50 18L82 44H18Z" fill="{fg}" stroke="{fg}" stroke-width="4" stroke-linejoin="round"/>'
      +t(27,51,20,12,fg)+t(53,51,20,12,fg)+t(27,67,20,13,fg)+t(53,67,20,13,sky))
  if p=='debkosh': return glyphicon('debkosh','deb',fg,sky)
  if p=='memd': return glyphicon('memd-m','m',fg,sky)
  if p=='amarit':
    r=29; a1,a2=math.radians(-60),math.radians(-60+300)
    p1=(50+r*math.cos(a1),50+r*math.sin(a1)); p2=(50+r*math.cos(a2),50+r*math.sin(a2))
    hx,hy=p1; t=(math.sin(a1),-math.cos(a1)); n=(math.cos(a1),math.sin(a1))
    tri=[(hx+t[0]*11,hy+t[1]*11),(hx-t[0]*1+n[0]*10,hy-t[1]*1+n[1]*10),(hx-t[0]*1-n[0]*10,hy-t[1]*1-n[1]*10)]
    return (f'<path d="M{p2[0]:.1f},{p2[1]:.1f} A{r},{r} 0 1 0 {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{fg}" stroke-width="{sw}"/>'
      f'<path d="{P(tri)}" fill="{fg}"/>'
      f'<path d="M50 36C50 36 39.5 49 39.5 56.5a10.5 10.5 0 0 0 21 0C60.5 49 50 36 50 36z" fill="{sky}"/>')
  if p=='termulaa':
    return f'<path d="M26 32L44 50L26 68" fill="none" stroke="{fg}" stroke-width="{sw+1}" stroke-linejoin="miter"/><rect x="54" y="36" width="18" height="32" fill="{sky}"/>'
  if p=='deskrig':
    a=14; c=[]
    for (x,y,dx,dy) in [(22,22,1,1),(78,22,-1,1),(22,78,1,-1),(78,78,-1,-1)]:
      c.append(f'<path d="M{x},{y+dy*a} L{x},{y} L{x+dx*a},{y}" fill="none" stroke="{fg}" stroke-width="8"/>')
    cur=[(0,0),(0,26),(6.5,20),(11,29.5),(16,27.5),(11.5,18.5),(20,18.5)]
    return ''.join(c)+f'<path d="{P([(x+41,y+36) for x,y in cur])}" fill="{sky}"/>'
  if p=='keykosh':  # the k is a key: font k with a sky bow on the ascender
    return glyphicon('keykosh','k',fg,sky)
  if p=='gulal':  # the heap of colour is the top of the g; the plate is its bar
    cx,cy,R=48,40,21; sw=9; rc=R-sw/2
    bands=[(cy-R,cy-R+8,'oklch(0.86 0.09 230)'),(cy-R+8,cy-R+15,'oklch(0.72 0.14 232)'),(cy-R+15,cy,'oklch(0.58 0.15 240)')]
    out=''.join(f'<path d="{band_poly(cx,cy,R,a,b)}" fill="{c}"/>' for a,b,c in bands)
    out+=f'<rect x="{cx-R}" y="{cy}" width="{2*R}" height="8" fill="{fg}"/>'
    out+=f'<path d="M{cx+rc},{cy+4} A{rc},{rc} 0 0 1 {cx-rc},{cy+4}" fill="none" stroke="{fg}" stroke-width="{sw}"/>'
    out+=f'<path d="M{cx+rc},{cy} V{cy+30} Q{cx+rc},{cy+44} {cx},{cy+44} H{cx-rc-2}" fill="none" stroke="{fg}" stroke-width="{sw}"/>'
    return out
  if p=='synckosh':
    r=19; L=(38,50); R=(62,50)
    def arc(c,a,b,col,w): 
      x1,y1=c[0]+r*math.cos(math.radians(a)),c[1]+r*math.sin(math.radians(a)); x2,y2=c[0]+r*math.cos(math.radians(b)),c[1]+r*math.sin(math.radians(b))
      return f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 0 1 {x2:.1f},{y2:.1f}" fill="none" stroke="{col}" stroke-width="{w}"/>'
    return (f'<circle cx="{L[0]}" cy="50" r="{r}" fill="none" stroke="{fg}" stroke-width="9"/>'
      f'<circle cx="{R[0]}" cy="50" r="{r}" fill="none" stroke="{sky}" stroke-width="9"/>'
      +arc(L,-75,-25,bg,15)+arc(L,-80,-20,fg,9))
  if p=='etchosts':
    return (f'<path d="{P([(22,76),(31,76),(45,24),(36,24)])}" fill="{sky}"/>'
      f'<rect x="52" y="27" width="28" height="9" fill="{fg}"/><rect x="52" y="45.5" width="28" height="9" fill="{fg}"/><rect x="52" y="64" width="18" height="9" fill="{fg}"/>')
