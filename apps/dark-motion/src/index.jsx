import {Parable} from "./Parable";
import {Series} from "./Series";
import films from "./timing.json";
import React from 'react';
import {AbsoluteFill, Composition, registerRoot, useCurrentFrame, interpolate, Easing} from 'remotion';

const FPS=30, LENGTH=450;
const palettes={discipline:['#0b0b0b','#f0f0ed'],strategy:['#eae9e5','#111111'],orbital:['#151515','#ececec']};
const scripts={
 discipline:[['O TEMPO','NÃO ESPERA.'],['NINGUÉM','VÊ O ESFORÇO.'],['CADA DIA','É UMA ESCOLHA.'],['FAÇA O','DIFÍCIL.'],['O RESULTADO','FALA.']],
 strategy:[['O JOGO','É MENTAL.'],['OBSERVE','ANTES DE AGIR.'],['PENSE','DOIS PASSOS.'],['CONTROLE','O IMPULSO.'],['AJA COM','PRECISÃO.']],
 orbital:[['IDEIAS','EM MOVIMENTO.'],['O CAOS','VIRA FORMA.'],['MENOS','DISTRAÇÃO.'],['MAIS','DIREÇÃO.'],['CRIE','SEM LIMITES.']]
};
const ease=Easing.bezier(.22,1,.36,1);
const clamp={extrapolateLeft:'clamp',extrapolateRight:'clamp'};
function Glyph({kind,scene,t,fg,bg}){
 const rot=t*2+scene*19;
 if(kind==='strategy')return <svg viewBox="0 0 800 800" width="800" height="800">
 <g transform={'translate(400 400) rotate('+rot/3+') translate(-400 -400)'}>
 {Array.from({length:64},(_,i)=><rect key={i} x={80+i%8*80} y={80+Math.floor(i/8)*80} width="80" height="80" fill={(Math.floor(i/8)+i%8)%2?fg:bg} stroke={fg} strokeWidth="1" opacity={.65}/>)}
 <g transform={'translate('+((scene%3)*80+320)+' '+(320+Math.sin(t/10)*18)+')'}><path d="M-68 164 L68 164 L48 120 L35 58 Q75 30 52 -20 Q28 -56 -8 -38 L-51 4 L-22 23 L-8 17 L-42 115Z" fill={fg} stroke={bg} strokeWidth="8"/></g></g></svg>;
 if(kind==='orbital')return <svg viewBox="0 0 800 800" width="800" height="800"><defs><radialGradient id="shine"><stop stopColor="#fff"/><stop offset=".38" stopColor="#a9a9a9"/><stop offset="1" stopColor="#181818"/></radialGradient></defs>{Array.from({length:5},(_,i)=><ellipse key={i} cx="400" cy="400" rx={350-i*28} ry={120+i*25} fill="none" stroke={fg} strokeWidth="2" opacity={.25+i*.12} transform={'rotate('+(rot+i*36)+' 400 400)'}/>)}<circle cx="400" cy="400" r={160+12*Math.sin(t/10)} fill="url(#shine)"/><circle cx={400+320*Math.cos(rot/30)} cy={400+260*Math.sin(rot/30)} r="19" fill={fg}/></svg>;
 return <svg viewBox="0 0 800 800" width="800" height="800">
 {scene===0?<g transform={'rotate('+rot+' 400 400)'}>{Array.from({length:60},(_,i)=><line key={i} x1="400" y1="61" x2="400" y2={i%5===0?108:78} stroke={fg} strokeWidth={i%5===0?5:2} opacity={i%5===0?1:.4} transform={'rotate('+(i*6)+' 400 400)'}/>)}<circle cx="400" cy="400" r="280" fill="none" stroke={fg} strokeWidth="2"/><path d="M400 400 L400 145 M400 400 L575 460" stroke={fg} strokeWidth="15" strokeLinecap="square"/><circle cx="400" cy="400" r="24" fill={fg}/></g>
 :scene===1?<g>{Array.from({length:13},(_,i)=><rect key={i} x={85+i*25} y={90+i*25} width={630-i*50} height={630-i*50} fill="none" stroke={fg} strokeWidth="3" opacity={.18+i*.05} transform={'rotate('+((i-6)*5+rot/7)+' 400 400)'}/>)}<circle cx="400" cy="400" r="38" fill={fg}/></g>
 :scene===2?<g>{Array.from({length:9},(_,i)=><rect key={i} x={75+i*72} y={680-(i+1)*60} width="48" height={(i+1)*60} fill={fg} opacity={i===Math.floor(t/10)%9?1:.24+i*.06}/>)}<path d="M75 695 H725" stroke={fg} strokeWidth="3"/></g>
 :scene===3?<g transform={'rotate('+rot/2+' 400 400)'}>{Array.from({length:12},(_,i)=><path key={i} d="M400 50 L470 340 L750 400 L470 460 L400 750 L330 460 L50 400 L330 340Z" transform={'rotate('+(i*15)+' 400 400)'} fill="none" stroke={fg} strokeWidth="2" opacity={.23}/>) }<circle cx="400" cy="400" r="55" fill={fg}/></g>
 :<g>{Array.from({length:8},(_,i)=><circle key={i} cx="400" cy="400" r={45+i*43+t%15} fill="none" stroke={fg} strokeWidth={i%2?2:5} opacity={1-i*.09}/>)}<path d="M290 400 L375 485 L540 312" fill="none" stroke={fg} strokeWidth="25" strokeLinecap="square"/></g>}
 </svg>;
}
export const Film=({template='discipline',lines})=>{
 const frame=useCurrentFrame(), scene=Math.min(4,Math.floor(frame/90)), t=frame%90;
 const [base,ink]=palettes[template]; const invert=scene===2||scene===4;
 const bg=invert?ink:base,fg=invert?base:ink;
 const words=lines??scripts[template]; const enter=interpolate(t,[0,18],[0,1],{...clamp,easing:ease}), exit=interpolate(t,[78,89],[1,0],clamp);
 const rise=interpolate(t,[0,22],[95,0],{...clamp,easing:ease});
 return <AbsoluteFill style={{background:bg,color:fg,fontFamily:'Arial, Helvetica, sans-serif',overflow:'hidden'}}>
 <div style={{position:'absolute',inset:0,opacity:.07,backgroundImage:'repeating-linear-gradient(0deg,transparent 0px,transparent 79px,currentColor 80px), repeating-linear-gradient(90deg,transparent 0px,transparent 79px,currentColor 80px)'}}/>
 <div style={{position:'absolute',top:115,left:85,right:85,display:'flex',justifyContent:'space-between',fontSize:28,fontWeight:700,letterSpacing:4}}><span>DARK SCHOOL</span><span>DM / 00{scene+1}</span></div>
 <div style={{position:'absolute',top:180,left:85,right:85,height:2,background:fg,opacity:.5}}/>
 <div style={{position:'absolute',top:260,left:140,width:800,height:800,opacity:.9*enter,transform:'scale('+(.93+.07*enter)+')'}}><Glyph kind={template} scene={scene} t={t} fg={fg} bg={bg}/></div>
 <div style={{position:'absolute',top:1120,left:85,right:85,opacity:enter*exit,transform:'translateY('+rise+'px)'}}>
 <div style={{fontFamily:'Arial, Helvetica, sans-serif',fontSize:40,fontWeight:400,letterSpacing:6,marginBottom:20}}>0{scene+1} / 05</div>
 {words[scene].map((word,i)=><div key={i} style={{fontSize:Math.min(122,900/(word.length*.59)),fontWeight:900,lineHeight:.96,letterSpacing:-4,whiteSpace:'nowrap'}}>{word}</div>)}
 </div>
 <div style={{position:'absolute',bottom:220,left:85,right:85,display:'flex',gap:10}}>{Array.from({length:5},(_,i)=><div key={i} style={{height:5,flex:1,background:fg,opacity:i<=scene?1:.22}}/>)}</div>
 <div style={{position:'absolute',bottom:145,left:85,right:85,display:'flex',justifyContent:'space-between',fontSize:25,fontWeight:700,letterSpacing:2}}><span>ALEX DES1GNER</span><span>PRODUTOS INFINITOS.</span></div>
 </AbsoluteFill>
};
function Root() {
  return <>
    {Object.entries(films).map(([name, data]) => (
      <Composition key={name} id={name} component={["Portao","Farol"].includes(name) ? Parable : Series}
        width={1080} height={1920} fps={24}
        durationInFrames={data.duration} defaultProps={{name}} />
    ))}
    {Object.keys(scripts).map(template => (
      <Composition key={template} id={template} component={Film}
        width={1080} height={1920} fps={FPS}
        durationInFrames={LENGTH} defaultProps={{template}} />
    ))}
  </>;
}
registerRoot(Root);
