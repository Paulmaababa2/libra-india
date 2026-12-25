const fs=require('fs');const M=require('/srv/libra/glpir-site/assets/measure.js');
const D=JSON.parse(fs.readFileSync('/srv/libra/glpir-site/build/previous/glpir_global.json'));
const S=JSON.parse(fs.readFileSync('scored.json'));const out={};
for(const r of S){ if(!r.TSC&&r.TSC!==0) continue; out[r.id]=M.plan({marks:r.marks,TSC:r.TSC,module:r.module},D.core,D.modules); }
fs.writeFileSync('plans.json',JSON.stringify(out));console.log(Object.keys(out).length);
