import React from 'react';

export function DarkAcademyPlayer({base = '/dark-academy'}) {
  return <video aria-label="Dark Academy — Descubra seu plano"
    style={{display:'block',width:'100%',aspectRatio:'9/16',background:'#000'}}
    width="720" height="1280" playsInline controls preload="none"
    poster={base+'/dark-academy-poster.webp'}
    src={base+'/dark-academy-vsl-web.mp4'}>
    <track kind="captions" srcLang="pt-BR" label="Português"
      src={base+'/dark-academy-legendas.vtt'}/>
  </video>;
}
