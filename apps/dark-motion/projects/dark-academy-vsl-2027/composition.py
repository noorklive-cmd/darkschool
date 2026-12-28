from PIL import Image,ImageDraw,ImageFont,ImageFilter
from math import *
from functools import lru_cache
import numpy as np,json,sys,random,os
R='#ff2028'
W='#ffffff'
G='#a4a4a4'
cues=json.load(open('timing.json'))['dark-academy-legendas']['cues']
@lru_cache(None)
def font(size,small):
 return ImageFont.truetype('assets/'+('inter' if small else 'barlowcondensed')+'.ttf',size)
def title(s,y,size,col=W,x=510,small=False):
 f=font(size,small)
 d.text((x,y),s,font=f,fill=col,anchor='mm')
def circle(x,y,r,c,w=0):
 d.ellipse((x-r,y-r,x+r,y+r),fill=None if w else c,outline=c,width=w)
def point(a,r,y=745):
 return 520+r*sin(a),y-r*cos(a)
def polar(a,b,r,c,w=2):
 d.line((point(a,b),point(a,r)),c,w)
def hood(t):
 # Parametric fabric strips and a faceted obsidian visor
 k=.85+.16*t
 def p(x,y):return 525+k*x,720+k*y
 def poly(pts,c):d.polygon([p(x,y) for x,y in pts],c)
 for side in [-1,1]:
  for i in range(210,-1,-1):
   h=i/210
   b=int(6+34*h**6+10*h*sin(i*.19)+5*sin(i*.06))
   l=int(190*h**18*(side>0))
   poly([(0,-479-95*h),(side*(172+h*128),-412-64*h),(side*(259+h*119),-312),(side*(339+98*h),-22),(side*(370+103*h),210),(side*(300+300*h),355),(side*760,612),(side*630,1050),(0,980)],(max(1,b+l),max(2,b),max(3,b+3)))
 poly([(0,-460),(182,-368),(293,-144),(322,180),(184,422),(0,548),(-201,407),(-324,141),(-280,-170),(-184,-361)],'#020203')
 a=50*sin(t*.69-.9)
 for side in [-1,1]:
  for i in range(161):
   h=1-i/161
   b=int(8+62*h**12+15*exp(-((h-.65)*14)**2)+9*cos(h*7+t))
   b=max(4,b)
   poly([(a,-326),(a+side*195*h,-253),(a+side*237*h,-106),(a+side*205*h,113),(a+side*130*h,275),(a+side*49*h,345),(a,354)],(min(255,b+int(185*h**9)*(side>0)),b,b+3))
  poly([(a+side*193,-65),(a+side*38,1),(a+side*81,39),(a+side*169,9)],'#010102')
  poly([(a,0),(a+side*49,126),(a,144)],'#27272b' if side<0 else '#060607')
  poly([(a+side*205,101),(a+side*55,179),(a+side*131,262)],'#121214')
 for i in range(4):
  u=a-138+20*t+i*6
  poly([(u,-178),(u+53,-161),(u+55,-139),(u+1,-155)],['#ff5054','#981219','#650a0f','#480808'][i]) if i==0 else None
  if i:
   d.line([p(u,-144+i*12),p(u+47,-129+i*12)],'#a5262c',4)
def clock(t):
 for i in range(120):
  a=i*pi/60+.22*t*t
  polar(a,347 if i%5 else 303,365,G if i%5 else W,2 if i%5 else 6)
 for i in range(6):
  circle(520,745,240+i*28+t*10,'#583134',1)
 polar(t*t*3,0,344,R,9)
 polar(t*t*.54,0,205,W,13)
 circle(520,745,20,R)
 for i in range(4):
  y=1100-i*215-t*480
  if y>250:d.rounded_rectangle((260,y,778,y+177),30,'#151517','#555559',2);circle(340,y+88,42,G,3);d.line((433,y+70,686,y+70),G,6)
def profiles(t):
 for i in range(15,-1,-1):
  z=(i%5)*1.35+4.9-.69*t if i else 5.6-.72*t
  s=2/z
  x=510+s*(((-1)**i)*(550+i*41) if i else 0)+60*sin(t)*(i!=0)
  y=722+s*((i%4-1.5)*568 if i else 0)
  c=R if not i and t>2.7 else '#737379'
  d.rounded_rectangle((x-332*s,y-191*s,x+332*s,y+191*s),39*s,'#101013',c,4)
  circle(x-225*s,y-81*s,58*s,c,5)
  circle(x-225*s,y-92*s,16*s,W)
  d.arc((x-259*s,y-70*s,x-191*s,y-6*s),192,348,W,5)
  for j in range(3):
   d.rounded_rectangle((x+(-285+200*j)*s,y+28*s,x+(-113+200*j)*s,y+146*s),8,'#2d2d32')
  if not i:title('SEM SITE?' if t>2.7 else 'EMPRESA',y-82*s,int(62*s),W,x+54*s)
  else:d.line((x-104*s,y-80*s,x+217*s,y-80*s),c,6)
def radar(t):
 # Perspective grid with a moving focal point
 for i in range(-16,17):
  d.line((520+i*38,415,520+i*194,1090),'#532025',2)
 for i in range(22):
  y=415+676*((i+t*2)%22/22)**2
  d.line((0,y,1080,y),'#562226',2)
 for i in range(9):
  r=30+(i*90+t*80)%800
  d.ellipse((520-r,814-r*.38,520+r,814+r*.38),'#0b0608' if i==0 and r<80 else None,'#922128',2)
 y=692+sin(t*4)*13
 d.polygon([(459,y+28),(581,y+28),(520,808)],R)
 circle(520,y,69,R);circle(520,y,28,'black')
 title('LEADEX',360,112)
 title('PROSPECÇÃO   /   VISÃO CONCEITUAL',1140,26,G,small=True)
def phone(t):
 a=1.49*cos(.85*t+.14)
 def project(x,y,z):
  b=z*cos(a)-x*sin(a)
  u=x*cos(a)+z*sin(a)
  v=y*cos(.23)-b*sin(.23)
  s=1370/(1470-y*sin(.23)-b*cos(.23))
  return 510+s*(u-.14*v),713+s*(v+.14*u)
 for z in range(-26,27,2):
  edge=[]
  for j in range(4):
   for i in range(11):
    b=j*pi/2+i*pi/20
    edge.append(project([161,-161,-161,161][j]+61*cos(b),[380,380,-380,-380][j]+61*sin(b),z))
  d.polygon(edge,'#09090b' if z==26 else ('#fc383e' if z%8==0 else '#5c1318'))
  if z==26:d.line(edge+[edge[0]],'#c6c4c4',4)
 for i in range(16):
  d.line([project(147*cos(b*.05+i*.12),147*sin(b*.05+i*.12),27) for b in range(85)],R,3)
 d.line([project(-46,-397,27),project(46,-397,27)],'#343437',18)
 d.line([project(-62,395,27),project(62,395,27)],W,5)
def logo(t):
 for i in range(6):
  r=270+i*22+14*sin(t)
  d.arc((510-r,639-r,510+r,639+r),i*60+t*31,i*60+t*31+97,'#64191e',2)
 title('D',627,354,W,435)
 d.line([(482,751),(589,511),(692,751)],R,39)
 title('DARK ACADEMY',971,101)
 if t>1.9:
  d.rounded_rectangle((164,1092,858,1213),15,R)
  title('DESCUBRA SEU PLANO',1147,59)
Y,X=np.mgrid[:480,:270]
rng=np.random.default_rng(13)
bg=[]
for i in range(30):
 v=np.exp(-((X-188-50*cos(i*pi/15))**2/12000+(Y-169)**2/15600))
 b=4+v*12+rng.normal(0,1.6,v.shape)
 bg.append(Image.fromarray(np.stack([b+v*128,b,b+2],-1).clip(0,255).astype('uint8')).resize((1080,1920)))
random.seed(12)
dust=[(random.uniform(-900,900),random.uniform(-900,900),random.random()*6) for i in range(260)]
import subprocess
demo=None
if os.path.exists('assets/leadex.mp4') and len(sys.argv)==1:
 demo=subprocess.Popen(['ffmpeg','-v','error','-i','assets/leadex.mp4','-vf','fps=30,scale=810:900:force_original_aspect_ratio=decrease,pad=810:900:(ow-iw)/2:(oh-ih)/2','-frames:v','240','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
for n in (range(900) if len(sys.argv)==1 else [45,145,338,482,681,837]):
 t=n/30
 im=bg[n//3%30].copy()
 d=ImageDraw.Draw(im)
 for x,y,z in dust:
  k=2/((z-t*.58)%6+.3)
  circle(510+x*k,748+y*k,min(k,3),'#ae7777')
 if t<3:hood(t)
 elif t<7:clock(t-3)
 elif t<12:profiles(t-7)
 elif t<20:
  if demo:
   im.paste(Image.frombytes('RGB',(810,900),demo.stdout.read(810*900*3)),(105,300))
  else:radar(t-12)
 elif t<25:phone(t-20)
 else:logo(t-25)
 im.paste((3,3,5),(0,1190,1080,1830),Image.linear_gradient("L").resize((1080,640)).point(lambda p:min(240,p*3))) if 7<=t<12 else None
 title('D A    /    P E R F I S   D A R K',193,24,G,small=True)
 if n==45:
  poster=im.copy()
  d=ImageDraw.Draw(poster)
  title('O LADO',1320,133)
  title('OCULTO',1490,204,R)
  title('D A R K    A C A D E M Y',1680,38,G,small=True)
  poster.save('renders/dark-academy-poster.webp',quality=94)
 for c in cues:
  if c['start']<=n<c['end']:
   f=min(1,(n-c['start']+1)/5)
   words=c['line'].upper().split()
   if n>=850:break
   layer=Image.new('RGBA',(1080,340))
   d=ImageDraw.Draw(layer)
   for j,s in enumerate([' '.join(words[:-1]),words[-1]]):
    size=int((90+10*j)*(.89+.11*f))
    while font(size,False).getlength(s)>794:size-=2
    title(s,96+j*107+38*(1-f),size,[W,R][j])
   if f<1:layer=layer.filter(ImageFilter.GaussianBlur(6*(1-f)))
   im.paste(layer,(0,1220),layer)
 fade=min(1,n/6,abs(n-210)/8 if n<210 else 1)
 if fade<1:im=Image.blend(Image.new('RGB',im.size),im,fade)
 if len(sys.argv)>1:im.resize((270,480)).save('/tmp/%s.jpg'%n)
 else:sys.stdout.buffer.write(im.tobytes())
