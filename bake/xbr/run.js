// run.js FILE : raw pictures (int32 count, then width, height, pixels) four times larger, edges rounded
global.window=global;
const fs=require('fs'),x=require('./xbr.js');const b=fs.readFileSync(process.argv[2]);let p=0;const n=b.readInt32LE(p);p+=4;const out=[];
for(let i=0;i<n;i++){const w=b.readInt32LE(p),h=b.readInt32LE(p+4);p+=8;const a=new Uint32Array(w*h);for(let k=0;k<w*h;k++)a[k]=b.readUInt32LE(p+k*4);p+=w*h*4;
 const r=(x.xbr4x||x.default.xbr4x)(a,w,h,{blendColors:true,scaleAlpha:true});out.push(Buffer.from(r.buffer,r.byteOffset,r.byteLength));}
fs.writeFileSync(process.argv[2]+'.out',Buffer.concat(out));
