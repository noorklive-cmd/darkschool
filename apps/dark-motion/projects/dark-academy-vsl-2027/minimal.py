from PIL import Image,ImageDraw,ImageFont,ImageChops,ImageFilter
from math import *
from functools import lru_cache
import json,sys,os,subprocess
from bisect import bisect_right
cues=json.load(open('timing.json'))['dark-academy-legendas']['cues']
green='#54ff94'
black='#080808'
white='#f7f7f5'
rgb=['#ff405c','#41f695','#477cff']
@lru_cache(None)
def font(sz,heavy):
 f=ImageFont.truetype('assets/'+('barlowcondensed' if heavy else 'inter')+'.ttf',sz)
 return f
def label(txt,y,size,c=None,x=510,bold=False):
 d.text((x,y),txt,font=font(size,bold),anchor='mm',fill=c or ink)
def line(points,w=5,c=None):
 d.line(points,fill=c or ink,width=w,joint='curve')
def ring(x,y,r,w=4,c=None):
 d.ellipse((x-r,y-r,x+r,y+r),outline=c or ink,width=w)
def triangle(x,y,s,c=None):
 line([(x-s,y+s*.73),(x,y-s),(x+s,y+s*.73),(x-s,y+s*.73)],5,c)
def eye(x,y,r):
 triangle(x,y,r)
 for sign in (-1,1):
  line([(x+r*u*.71,y+r*(.12+sign*.35*cos(pi*u/2))) for u in [i/50 for i in range(-50,51)]],6)
 ring(x+sin(t*4)*r*.12,y+.12*r,r*.16,6)
def icon(i):
 x,y=510,592
 if i<2 or i>=17:
  eye(x,y,134+12*sin(t*4))
 elif i<5:
  for j in range(60):
   a=j*pi/30
   line([(x+r*sin(a),y-r*cos(a)) for r in (126,102 if j%5==0 else 117)],4)
  for a,r in [(t*t,94),(t,62)]:line([(x,y),(x+r*sin(a),y-r*cos(a))],7)
 elif i==5:
  for j in range(6):
   a=t*2+j*pi/3
   triangle(x+104*sin(a),y+104*cos(a),32)
 elif i<8:
  d.rounded_rectangle((392,475,628,711),62,outline=ink,width=8)
  ring(x,y,57,8)
  ring(584,518,10,10)
  if i==7:line([(355,753),(355+310*ease,753-310*ease)],10)
 elif i==8:
  for j in range(3):triangle(x+64*(j-1)*(1-ease),y,98+j*23,rgb[j])
 elif i==9 or i==12:
  for j in range(-4,5):
   line([(x+j*39,560),(x+j*96,753)],2,'#565656')
   line([(170,560+(j+4)*24),(850,560+(j+4)*24)],2,'#565656')
  y+=int(sin(t*6)*13)
  d.polygon([(459,y),(561,y),(510,y+105)],rgb[2])
  ring(x,y-17,55,55,rgb[2]);ring(x,y-17,21,21,black)
 elif i<12:
  line([(308,514),(712,514),(544,655),(544,714),(476,714),(476,655),(308,514)],6)
  for j in range(3):
   p=((t*1.3+j/3)%1)
   ring(x+(j-1)*130*max(0,1-1.6*p),393+p*365,15,14,rgb[j] if p<.8 else white)
 elif i==13:
  d.rounded_rectangle((343,479,677,670),63,outline=rgb[1],width=8)
  line([(464,667),(407,722),(413,668)],7,rgb[1])
  for j in range(3):ring(453+j*57,571+sin(t*10+j)*8,10,10)
 elif i==14:
  # Orbit around an extruded phone
  a=(t-20)*3.55
  for z in range(-12,13,2):
   pts=[]
   for j in range(4):
    for u in range(13):
     b=j*pi/2+u*pi/24
     X=[55,-55,-55,55][j]+23*cos(b)
     Y=[140,140,-140,-140][j]+23*sin(b)
     k=800/(800+X*sin(a)-z*cos(a))
     pts.append((x+(X*cos(a)+z*sin(a))*k,y+Y*k))
   d.polygon(pts,black,ink,width=3)
 elif i==15:
  ring(x,y,117,6);label('R$',y,80);line([(379,725),(641,459)],8)
 else:
  triangle(x,y,141,'#555555');triangle(416,y+69,47+35*ease)
def headline(i,age):
 words=cues[i]['line'].rstrip('.,').split()
 last=words[-1].upper()
 top=' '.join(words[:-1])
 y=1010
 if top:label(top,875,min(68,int(760/font(68,False).getlength(top)*68)))
 size=min(226,int(780/font(180,True).getlength(last)*180))
 p=max(0,1-(age-2)/7)
 f=font(int(size*(1-.19*p)),True)
 layer=Image.new('L',(1080,350))
 pen=ImageDraw.Draw(layer)
 widths=[f.getlength(ch) for ch in last]
 left=510-sum(widths)/2
 for j,ch in enumerate(last):
  lag=max(0,1-(age-j*.45)/6)
  pen.text((left+widths[j]/2,175+lag*92),ch,font=f,fill=255,anchor='mm')
  left+=widths[j]
 if p:layer=layer.filter(ImageFilter.GaussianBlur(5*p))
 if 8<=i<=13 and p:
  for j in (0,2):im.paste(rgb[j],(int((j-1)*23*p),y-175),layer)
 for j in range(2):
  dx=int((1-j*2)*132*p*p)
  im.paste(ink,(dx,y-175+j*175),layer.crop((0,j*175,1080,175+j*175)))
 if i==5:line([(135,1112),(135+750*ease,925)],9)
demo=None
if os.path.isfile('assets/leadex.mp4'):
 demo=subprocess.Popen(['ffmpeg','-v','error','-i','assets/leadex.mp4','-vf','fps=30,scale=810:810:force_original_aspect_ratio=decrease,pad=810:810:(ow-iw)/2:(oh-ih)/2','-frames:v','240','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
for n in (range(900) if len(sys.argv)==1 else [39,111,241,298,379,495,573,622,709,871]):
 t=n/30
 i=max(0,bisect_right([q['start'] for q in cues],n)-1)
 if 360<=n<363:i=8
 if 600<=n<605:i=14
 age=max(0,n-cues[i]['start'])
 ease=1-(1-min(age/12,1))**3
 light=i in [1,4,6,15]
 bg,ink=(white,black) if light else (black,white)
 im=Image.new('RGB',(1080,1920),bg)
 d=ImageDraw.Draw(im)
 label('D A R K    A C A D E M Y',256,26)
 if demo and 360<=n<600:
  im.paste(Image.frombytes('RGB',(810,810),demo.stdout.read(810*810*3)),(105,300))
  # reserve lower region for copy
  label(cues[i]['line'],1240,48)
 else:
  icon(i)
  if i<19:headline(i,age)
  else:
   label('DARK ACADEMY',870,124,bold=True)
   d.rounded_rectangle((133,1040,887,1180),70,green)
   label('DESCUBRA SEU PLANO  ↗',1110,48,black)
 if 8<=i<=13 and not demo:
  for j in range(3):
   line([(310+j*139,1320),(428+j*139,1320)],6,rgb[j])
  label('Leadex   /   Como funciona',1386,32)
 elif i<17:
  line([(371,1353),(649,1353)],2,'#777777')
  ring(371+278*t/25,1353,8,8)
 if n==39:im.save('renders/dark-academy-poster.webp',quality=95)
 if len(sys.argv)>1:im.resize((180,320)).save('/tmp/new%d.png'%n)
 else:sys.stdout.buffer.write(im.tobytes())
