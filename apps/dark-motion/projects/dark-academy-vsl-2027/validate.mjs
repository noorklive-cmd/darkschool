import {execFileSync} from 'node:child_process';
import {statSync} from 'node:fs';
const file=process.argv[2];
if(!file) throw Error('Informe o caminho do MP4.');
const data=JSON.parse(execFileSync('ffprobe',['-v','error','-count_frames','-show_streams','-show_format','-of','json',file],{encoding:'utf8'}));
const v=data.streams.find(s=>s.codec_type==='video');
if(!v||v.codec_name!=='h264'||v.width!==(file.includes("web")?720:1080)||v.height!==(file.includes("web")?1280:1920)||v.avg_frame_rate!=='30/1'||Number(v.nb_read_frames)!==900||Math.abs(Number(data.format.duration)-30)>.05||v.pix_fmt!=='yuv420p')throw Error('Especificação inválida: '+JSON.stringify(v));
execFileSync('ffmpeg',['-v','error','-xerror','-i',file,'-f','null','-'],{stdio:'inherit'});
console.log(JSON.stringify({status:'PASS',codec:v.codec_name,width:v.width,height:v.height,fps:v.avg_frame_rate,frames:Number(v.nb_read_frames),duration:Number(data.format.duration),pixel_format:v.pix_fmt,audio:data.streams.some(s=>s.codec_type==='audio'),bytes:statSync(file).size},null,2));
