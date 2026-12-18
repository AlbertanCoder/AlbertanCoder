// The pipe's ring in play/arcsound.js is tuned to a real 8 inch pipe: its root sang at about 635 and 1291 Hz and no other pass did (research/four_passes_study.md, 17 Dec).
//   node tests/check_pipe_ring.js
const fs=require("fs"),path=require("path");const s=fs.readFileSync(path.join(__dirname,"../concepts/site/play/arcsound.js"),"utf8");
const i=s.indexOf("function pipe(d,sr,r){"),j=s.indexOf("\nfunction ",i+10),k=s.indexOf("\nconst ",i+10),e=Math.min(j<0?1e9:j,k<0?1e9:k);
const pipe=new Function("ECHO",s.slice(i,e)+";return pipe")({tail:.2,slap:.5,wet:1});/* checked with the echo on: the ring must hold its note */let x=7;const r=()=>(x=(x*16807)%2147483647)/2147483647,sr=48000,d=pipe(new Float32Array(sr*.35|0),sr,r);
let best=0,bf=0;for(let f=300;f<3000;f+=5){let a=0,b=0;for(let n=0;n<d.length;n++){a+=d[n]*Math.cos(6.283185*f*n/sr);b+=d[n]*Math.sin(6.283185*f*n/sr)}const m=a*a+b*b;if(m>best){best=m;bf=f}}
const ok=bf>=620&&bf<=650;console.log("strongest ring "+bf+" Hz (want 620 to 650, the note a real 8 inch pipe gave its root) "+(ok?"PASS":"FAIL"));process.exit(ok?0:1);
