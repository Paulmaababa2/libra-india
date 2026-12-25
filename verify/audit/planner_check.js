const fs=require('fs');global.D=JSON.parse(fs.readFileSync('/srv/libra/glpir-site/data/libra.json'));global.window={};global.LANG='en';
eval(fs.readFileSync('/srv/libra/glpir-site/assets/planner.js','utf8'));
const S=window.LIBRAPlan.score;let bad=[],dbad=[];
for(const l of D.libraries){const s=S(l.marks,l.module);if(s.TSC!==l.TSC||s.CSI!==l.CSI||s.TMI!==l.TMI)bad.push([l.key,s.TSC,l.TSC]);
 for(const d of D.core){if(Math.abs(Math.floor(s.dims[d.id]*10+0.5+1e-9)/10-l.dims[d.id])>1e-9)dbad.push(l.key)}}
// rank rule: place of current score equals published rank
let rb=D.libraries.filter(l=>1+D.libraries.filter(x=>x.type===l.type&&x.key!==l.key&&x.TSC>l.TSC).length!==l.rank).map(l=>l.key);
console.log(JSON.stringify({n:D.libraries.length,score_mismatch:bad.length,dim_mismatch:dbad.length,rank_mismatch:rb.length,ex:bad.slice(0,3)}));
// projection check: adding the published plan steps reproduces the published projected score
let pb=[];for(const l of D.libraries){const p=l.plan;if(!p||!p.steps||!p.steps.length)continue;const m=Object.assign({},l.marks);p.steps.forEach(s=>m[s[0]]=1);const s=S(m,l.module);if(Math.abs(s.TSC-p.projected)>0.051)pb.push([l.key,s.TSC,p.projected]);}
// every item gain equals 0.75*w/n (core) or 25/n (module)
const core=D.core,ws=core.reduce((a,d)=>a+d.weight,0);let gb=0;
for(const l of D.libraries.slice(0,40)){for(const d of core)for(const it of d.items){if(l.marks[it.id])continue;const m=Object.assign({},l.marks);m[it.id]=1;const dv=S(m,l.module).raw-S(l.marks,l.module).raw;if(Math.abs(dv-0.75*d.weight/ws*100/d.items.length)>1e-9)gb++;}}
console.log(JSON.stringify({plan_projection_mismatch:pb.length,plans_checked:D.libraries.filter(l=>l.plan&&l.plan.steps&&l.plan.steps.length).length,gain_mismatch:gb,ex:pb.slice(0,3)}));
