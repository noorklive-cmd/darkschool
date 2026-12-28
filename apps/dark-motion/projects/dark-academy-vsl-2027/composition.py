from PIL import Image,ImageDraw,ImageFont,ImageOps
from functools import lru_cache
from math import sin,cos,pi
from bisect import bisect_right
import sys,json,random,os,subprocess
cues=json.load(open('timing.json'))['dark-academy-legendas']['cues']
art=Image.open('assets/cidade.png').convert('L')
w=art.width//2
colors=['#ff5023','#ffc01e','#ac8aff','#25dfef','#c7fa24','#ff669c']
dark='#100c16'
paper='#fff5dc'
@lru_cache(None)
def plate(a,c):
 x,y=a%2*w,a//2*w
 pic=art.crop((x+6,y+6,x+w-6,y+w-6)).resize((1340,1340))
 return ImageOps.colorize(pic,dark,paper,c,blackpoint=19,whitepoint=247,midpoint=142)
@lru_cache(None)
def lettering(s,h,width):
 f=ImageFont.truetype('assets/barlowcondensed.ttf',270)
 m=Image.new('L',(int(f.getlength(s))+70,450))
 ImageDraw.Draw(m).text((28,38),s,fill=255,font=f,stroke_width=5)
 m=m.crop(m.getbbox())
 return m.resize((min(width,int(m.width*h/m.height*1.18)),h),Image.Resampling.LANCZOS)
def typeblock(text,y,h,width,fg,dx=0):
 mask=lettering(text,h,width)
 x=int(510-mask.width/2+dx)
 frame.paste(fg,(x,y),mask)
def tag(s,x,y,c):
 draw.text((x,y),s,font=small,fill=c,anchor='lm',stroke_width=1)
small=ImageFont.truetype('assets/inter.ttf',28)
pages=[0,2,0,1,2,2,2,3,3,2,2,3,0,2,0,3,1,1,1]
inks=[0,1,2,0,1,3,0,4,3,5,1,3,4,0,2,1,0,1,4]
random.seed(7)
dust=[(random.random(),random.random(),random.random()) for _ in range(95)]
edge=[random.randint(-10,10) for _ in range(110)]
demo=None
if os.path.exists('assets/leadex.mp4'):
 demo=subprocess.Popen(['ffmpeg','-v','error','-i','assets/leadex.mp4','-vf','fps=30,scale=810:810:force_original_aspect_ratio=decrease,pad=810:810:(ow-iw)/2:(oh-ih)/2','-frames:v','240','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
for n in (range(900) if len(sys.argv)==1 else [26,124,177,330,418,508,579,877]):
 t=n/30
 i=max(0,bisect_right([q['start'] for q in cues],n)-1)
 age=max(0,n-cues[i]['start'])
 impact=max(0,1-(age+2)/9)**3
 c=colors[inks[i]]
 x=int(130+112*sin(t*.73+i))
 y=int(98+79*cos(t*.68))
 frame=Image.new('RGB',(1080,1920),dark)
 frame.paste(plate(pages[i],c).crop((x,y,x+1080,y+1130)))
 draw=ImageDraw.Draw(frame)
 for u,v,z in dust:
  k=1/((z*4-t*.3)%4+.32)
  a=510+(u-.5)*1680*k
  b=582+(v-.5)*1740*k
  draw.line((a,b,a+3*k,b-10*k),paper,max(1,int(2*k)))
 if i in (2,7,8,11):
  cx,cy=(530,495) if i!=2 else (706,733)
  for j in range(3):
   r=110+j*39
   a=90*t+j*120
   draw.arc((cx-r,cy-r,cx+r,cy+r),a,a+98,paper,7)
 if i in (9,10):
  for j in range(12):
   a=2*pi*j/12
   r=410-((n*6+j*74)%390)
   p=510+cos(a)*r
   q=601+sin(a)*r
   draw.ellipse((p-19,q-19,p+19,q+19),colors[j%6],dark,4)
 if demo and 360<=n<600:
  frame.paste(Image.frombytes('RGB',(810,810),demo.stdout.read(810*810*3)),(105,237))
 draw.rectangle((0,0,1080,122),dark)
 draw.rectangle((76,167,429,229),dark)
 tag('DARK  /  ACADEMY',101,197,paper)
 for j in range(7):
  a=715+25*j
  draw.polygon([(a,168),(a+14,168),(a-13,227),(a-27,227)],c if j<1+t/5 else dark)
 draw.polygon([(j*10,1054-j*.68+e) for j,e in enumerate(edge)]+[(1080,1920),(0,1920)],dark)
 words=cues[i]['line'].rstrip('.,').upper().split()
 split=2 if i==0 else len(words)-1
 top=' '.join(words[:split])
 bottom=' '.join(words[split:])
 typeblock(top,1105,83,780,paper,-120*impact)
 typeblock(bottom,1222,217,805,c,140*impact)
 band=Image.new('RGB',(1380,104),c)
 bd=ImageDraw.Draw(band)
 f=ImageFont.truetype('assets/barlowcondensed.ttf',58)
 s=('RENDA EXTRA' if i<7 else 'LEADEX' if i<13 else 'PERFIS DARK' if i<16 else 'DARK ACADEMY')+'   ✦   '
 s=s.replace('✦','///')
 bd.text((-int(n*4%f.getlength(s)),13),s*10,font=f,fill=dark)
 band=band.rotate(-4 if i%2 else 4,expand=True,resample=Image.Resampling.BILINEAR,fillcolor=dark)
 frame.paste(band,(-145,1510))
 draw.rectangle((0,1840,1080,1920),c)
 if n==26:frame.save('renders/dark-academy-poster.webp',quality=95)
 if len(sys.argv)>1:frame.resize((180,320)).save('/tmp/br%d.png'%n)
 else:sys.stdout.buffer.write(frame.tobytes())
