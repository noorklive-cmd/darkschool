import numpy as np,json,subprocess
from scipy.io.wavfile import write,read
from piper import PiperVoice
from piper.config import SynthesisConfig
v=PiperVoice.load('/tmp/voice.onnx')
r=v.config.sample_rate
a=np.zeros(30*r)
cues=[]
for start,end,words in [
(0,3,'Quer uma renda extra?|Olhe pra sua rua.'),
(3,7,'Você espera o algoritmo.|Mas já passou pela porta'),
(7,12,'de um possível cliente.|Tem loja no Instagram|que ainda precisa de site.'),
(12,20,'Com a Leadex,|escolha cidade e segmento.|Filtre empresas|sem site identificado.|Veja o mapa.|Chame pelo WhatsApp.'),
(20,25,'Ofereça um site.|Sem gastar em anúncios.|A assinatura é paga.'),
(25,30,'Abra a primeira porta.|Faça o quiz.|Descubra seu plano.')]:
 lines=words.split('|')
 parts=[]
 for s in lines:
  x=np.frombuffer(b''.join(i.audio_int16_bytes for i in v.synthesize(s.replace('Leadex','Lídex'),syn_config=SynthesisConfig(length_scale=.94))),'<i2')
  ix=np.where(abs(x)>250)[0]
  parts.append(x[max(0,ix[0]-900):ix[-1]+1400])
 speed=max(.93,sum(map(len,parts))/r/(end-start-.12*len(parts)))
 print(start,speed,flush=True)
 blocks=[]
 for x in parts:
  write('/tmp/raw.wav',r,x)
  subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/raw.wav','-af',f'atempo={speed}','/tmp/block.wav'],check=True)
  blocks.append(read('/tmp/block.wav')[1])
 gap=((end-start)*r-sum(map(len,blocks)))//len(blocks)
 j=start*r+gap//3
 for line,x in zip(lines,blocks):
  a[j:j+len(x)]=x
  cues.append(dict(line=line,start=round(j*30/r),end=round((j+len(x)+gap*.66)*30/r)))
  j+=len(x)+gap
write('renders/dark-academy-narracao.wav',r,(a*26000/max(abs(a))).astype('int16'))
json.dump({'dark-academy-legendas':dict(cues=cues)},open('timing.json','w'))
