# Exports the brand assets for every project into out/<project>/.
import sys,os,math; sys.path.insert(0,os.path.dirname(__file__)); from icons import *
def oklch(L,C,h):
  a=C*math.cos(math.radians(h)); b=C*math.sin(math.radians(h))
  l_=L+0.3963377774*a+0.2158037573*b; m_=L-0.1055613458*a-0.0638541728*b; s_=L-0.0894841775*a-1.2914855480*b
  l,m,s=l_**3,m_**3,s_**3
  rgb=[4.0767416621*l-3.3077115913*m+0.2309699292*s,-1.2684380046*l+2.6097574011*m-0.3413193965*s,-0.0041960863*l-0.7034186147*m+1.7076147010*s]
  f=lambda x: 12.92*x if x<=0.0031308 else 1.055*x**(1/2.4)-0.055
  return '#'+''.join(f'{round(max(0,min(1,f(c)))*255):02X}' for c in rgb)
import re
def hexify(s): return re.sub(r"oklch\(([\d.]+) ([\d.]+) ([\d.]+)\)",lambda m: oklch(*map(float,m.groups())),s)
PROJ={'debkosh':('debkosh','debkosh','debkosh'),'memd':('memd','memd','memd'),'amarit':('amarit','amarit','amarit'),'termulaa':('termulaa','termulaa','termulaa'),
 'deskrig':('deskrig','deskrig','deskrig'),'keykosh':('keykosh','keykosh','keykosh'),'synckosh':('synckosh','synckosh','synckosh'),'gulal':('gulal','gulal','gulal'),'etchosts':('etchosts','etchosts','etchosts'),'project-b':('project-b','project-b','project-b'),'dlauncher':('dlauncher','dlauncher','dlauncher')}
TINK='#0F1419'; WHITE='#FFFFFF'
def icon_svg(ic,dark=True,size=512):
  bg,fg=(TINK,WHITE) if dark else (WHITE,TINK)
  return hexify(f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 100 100"><rect width="100" height="100" rx="22" fill="{bg}"/>{icon(ic,fg,SKY,bg)}</svg>')
def word_svg(proj,text,ink):
  inner,(x0,y0,x1,y1)=build(proj,text,ink,SKY); pad=S*0.1
  vb=(x0-pad,-(y1+pad),x1-x0+2*pad,y1-y0+2*pad); w=round(vb[2]*0.06); h=round(vb[3]*0.06)
  return hexify(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb[0]:.0f} {vb[1]:.0f} {vb[2]:.0f} {vb[3]:.0f}"><title>{text}</title><g transform="scale(1,-1)">{inner}</g></svg>')
def lockup_svg(ic,proj,text,dark):
  ink=WHITE if dark else TINK; tbg,tfg=(WHITE,TINK) if dark else (TINK,WHITE)
  inner,(x0,y0,x1,y1)=build(proj,text,ink,SKY)
  T=900; top=-(XH/2)-T/2; gap=260; wx=T+gap-x0
  icon_g=f'<g transform="translate(0,{top:.0f}) scale(9)"><rect width="100" height="100" rx="22" fill="{tbg}"/>{icon(ic,tfg,SKY,tbg)}</g>'
  word_g=f'<g transform="translate({wx:.0f},0) scale(1,-1)">{inner}</g>'
  ytop=min(top,-y1); ybot=max(top+T,-y0); W=wx+x1
  pad=40; vb=(-pad,ytop-pad,W+2*pad,ybot-ytop+2*pad); w=round(vb[2]*0.06); h=round(vb[3]*0.06)
  return hexify(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb[0]:.0f} {vb[1]:.0f} {vb[2]:.0f} {vb[3]:.0f}"><title>{text}</title>{icon_g}{word_g}</svg>')
if __name__=='__main__':
  out=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'out')
  for p,(ic,wp,text) in PROJ.items():
    d=os.path.join(out,p); os.makedirs(d,exist_ok=True)
    files={'icon.svg':icon_svg(ic),'icon-light.svg':icon_svg(ic,False),'wordmark.svg':word_svg(wp,text,TINK),'wordmark-dark.svg':word_svg(wp,text,WHITE),
      'lockup.svg':lockup_svg(ic,wp,text,False),'lockup-dark.svg':lockup_svg(ic,wp,text,True)}
    for n,s in files.items(): open(os.path.join(d,n),'w').write(s+'\n')
  print('ok',out)
