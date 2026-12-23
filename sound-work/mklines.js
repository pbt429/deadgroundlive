const fs=require('fs');const t=fs.readFileSync('/home/claude/t.html','utf8');const a=fs.readFileSync('/home/claude/api.js','utf8');
const R=eval('('+t.match(/const RADIO = (\{[\s\S]*?\n\});/)[1]+')');const z={};
for(const n of ['Brandt','Okafor'])z[n]=eval('('+a.match(new RegExp('z\\.'+n+'=(\\{.*?\\]\\})'))[1]+')');
Object.assign(R,z);let bad=0;for(const g in R)for(const k of ['took','held','lost'])R[g][k].forEach((l,i)=>{if(!fs.existsSync(`/home/claude/deadgroundlive/sound/${g.toLowerCase()}_${k}${i+1}.mp3`))bad++});
console.error(Object.keys(R),'missing',bad);
const J=JSON.stringify(R,null,1).replace(/\n\s+"/g,'\n  "');fs.writeFileSync('/home/claude/lines.json',JSON.stringify(R));
const REG=eval('('+t.match(/const REGIONS = (\[[\s\S]*?\n\]);/)[1]+')');fs.writeFileSync('/home/claude/regions.json',JSON.stringify(REG));
const m=eval('('+t.match(/const MISSIONS = (\[[\s\S]*?\n\]);/)[1]+')');console.error(m.map(x=>x.id));
