from scipy.io.wavfile import write
from scipy.signal import butter,sosfilt
import numpy as n
r=48000
t=n.arange(r*30)/r
noise=n.random.default_rng(7).normal(size=len(t))
a=sosfilt(butter(2,135,fs=r,output='sos'),noise)*.23
for i in [.08,3,3.89,4.65,5.28,5.8,6.21,7,10,12,14.4,16.8,18.5,20,22,25,28,29.6]:
 u=t-i
 k=(u>=0)*n.exp(-n.maximum(u,0)*(14 if 3<=i<7 else 6))
 a+=k*(.21*n.sin(6.283*(46*u-2*n.exp(-35*n.maximum(u,0))))+.03*noise*n.exp(-90*n.maximum(u,0)))
 if i in [.08,12,25,28]:
  a+=k*.055*(n.sin(5400*u)+.7*n.sin(8150*u))
 if i in [7,12,20,25,28]:
  a+=.014*noise*n.exp(-abs(u)*8)
a[(t>6.53)&(t<7)]=0
import json
for cue in json.load(open("timing.json"))["dark-academy-legendas"]["cues"]:
 j=int(cue["start"]*r/30)
 u=t[:7200]
 a[j:j+7200]+=(.095*n.sin(6.283*(115*u-260*u*u))+.026*noise[j:j+7200])*n.exp(-32*u)
write('effects.wav',r,(a*30000).astype('int16'))
