// Scores every valid capture with LIBRA India criteria v3.2 (same engine as the portal's live measurement).
const fs=require('fs');const M=require('/srv/libra/glpir-site/assets/measure.js');
const FW=require('/srv/libra/verify/framework_v3.json');
const rows=JSON.parse(fs.readFileSync('/srv/libra/india/crawl_merged.json'));const plans={};
for(const v of rows){ if(v.status!=='captured'||v.quality!=='ok') continue;
  const t=fs.readFileSync(`/srv/libra/india/caps/${v.id}.txt`,'utf8');
  const m=M.measure(t,FW,v.module);
  Object.assign(v,{marks:m.marks,evidence:m.evidence,dims:m.dims,CSI:+m.CSI.toFixed(1),TMI:+m.TMI.toFixed(1),TSC:+m.TSC.toFixed(1),social:m.social,holdings:m.holdings});
  v.band=M.band(v.TSC); plans[v.id]=M.plan({marks:v.marks,TSC:v.TSC,module:v.module},FW); }
fs.writeFileSync('/srv/libra/india/scored.json',JSON.stringify(rows));fs.writeFileSync('/srv/libra/india/plans.json',JSON.stringify(plans));
const s=rows.filter(v=>v.TSC!==undefined);const by={};for(const v of s)(by[v.group]=by[v.group]||[]).push(v.TSC);
for(const [g,a] of Object.entries(by)){a.sort((x,y)=>y-x);console.log(g.slice(0,40),a.length,'mean',(a.reduce((p,q)=>p+q,0)/a.length).toFixed(1),'max',a[0]);}
console.log('bands',JSON.stringify(s.reduce((o,v)=>(o[v.band]=(o[v.band]||0)+1,o),{})));
const prev={};for(const it of FW.core.flatMap(d=>d.items).concat(FW.modules.Academic)){prev[it.id]=s.filter(v=>v.marks[it.id]!==undefined).length?(s.filter(v=>v.marks[it.id]).length/s.filter(v=>v.marks[it.id]!==undefined).length).toFixed(2):'-'}console.log(JSON.stringify(prev));
