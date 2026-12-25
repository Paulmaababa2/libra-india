const CO=['#21665B','#21665B','#21665B','#21665B','#21665B','#21665B','#21665B','#21665B','#21665B','#21665B','#21665B'];
const RELEASE='3.3',RELEASE_DATE='2026-12-24',SITE_URL='https://YOUR-USERNAME.github.io/libra-india',AUTHOR='Snehasish Paul';
const STATUS_LINE=()=>tr('Research prototype · pilot assessment · independent research initiative, not an official government ranking','शोध प्रोटोटाइप · प्रायोगिक मूल्यांकन · स्वतंत्र शोध पहल, आधिकारिक सरकारी श्रेणीकरण नहीं');
function scoreBar(L,size='sm'){
  if(!L||L.TSC===undefined||L.TSC===null)return `<div class="score score--na score--${size}"><b>${tr('Not scored','अंकित नहीं')}</b></div>`;
  const v=+L.TSC,b=L.band||LIBRAMeasure.band(v);
  return `<div class="score score--${size}" role="img" aria-label="${tr('Score','अंक')} ${fmt(v)} ${tr('out of 100','100 में से')}; ${tr('band','श्रेणी')} ${LANG==='hi'?BH[b]||b:b}"><span><b>${fmt(v)}</b> <small>/ 100</small></span><span class="sb" aria-hidden="true"><i style="width:${Math.max(0,Math.min(100,v))}%"></i><s style="left:45%"></s><s style="left:60%"></s><s style="left:75%"></s></span></div>`;
}
function ring(L,size=64){return scoreBar(L,size>100?'lg':'sm');}
/* ---------- Chart system: SVG charts with SVG, PNG and CSV export ---------- */
const CHARTS={};let CHN=0;
const FONT="'Source Sans 3','Noto Sans Devanagari',Arial,sans-serif";
const sT=(x,y,t,o={})=>`<text x="${x}" y="${y}"${o.a?` text-anchor="${o.a}"`:''} font-size="${o.s||12}" fill="${o.c||'#142D40'}"${o.w?` font-weight="${o.w}"`:''}>${esc(t)}</text>`;
const svgWrap=(W,H,title,g)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" font-family="${FONT}" role="img" aria-label="${esc(title)}"><title>${esc(title)}</title><rect width="${W}" height="${H}" fill="#FFFFFF"/>${g}</svg>`;
function hbarSVG(rows,o={}){
  const max=o.max||100,W=o.W||720,lw=o.lw||220,rh=o.rh||26,top=8,pw=W-lw-70,n=rows.length,H=top+n*rh+40;
  const x=v=>lw+pw*Math.max(0,Math.min(max,v))/max;let g='';
  for(let k=0;k<=4;k++){const t=max*k/4;g+=`<line x1="${x(t)}" x2="${x(t)}" y1="${top}" y2="${top+n*rh}" stroke="#E3E7EA"/>`+sT(x(t),top+n*rh+15,fmt(t,0),{a:'middle',s:11,c:'#53616C'});}
  g+=sT(lw+pw/2,H-6,o.axis||tr('Score (0 to 100)','अंक (0 से 100)'),{a:'middle',s:11,c:'#53616C'});
  rows.forEach((r,i)=>{const y=top+i*rh,cy=y+rh/2+4;g+=sT(lw-10,cy,r.label,{a:'end',s:12});
    if(r.v===null||r.v===undefined||!Number.isFinite(+r.v))g+=sT(lw+4,cy,r.na||tr('Not applicable','लागू नहीं'),{s:11,c:'#53616C'});
    else g+=`<rect class="hb" data-id="${esc(r.id||'')}" data-v="${r.v}" x="${lw}" y="${y+7}" width="${(x(r.v)-lw).toFixed(2)}" height="${rh-14}" fill="${r.c||'#21665B'}"/>`+sT(x(r.v)+6,cy,o.pct?fmt(r.v,1)+'%':fmt(r.v,o.dp??0),{s:11,w:600});
    if(r.m!==null&&r.m!==undefined&&Number.isFinite(+r.m))g+=`<line class="hm" x1="${x(r.m).toFixed(2)}" x2="${x(r.m).toFixed(2)}" y1="${y+3}" y2="${y+rh-3}" stroke="#B18B49" stroke-width="3"/>`;});
  return svgWrap(W,H,o.title||'',g);
}
function stripSVG(P,me,o={}){
  const W=720,H=118,l=36,pw=W-l-24,x=v=>l+pw*v/100,base=78;let g='';
  [45,60,75].forEach(t=>{g+=`<line x1="${x(t)}" x2="${x(t)}" y1="18" y2="${base+8}" stroke="#C9D1D6" stroke-dasharray="3 3"/>`+sT(x(t),13,t===45?tr('Developing 45','विकासशील 45'):t===60?tr('Strong 60','सुदृढ़ 60'):tr('Exemplary 75','उत्कृष्ट 75'),{a:'middle',s:10,c:'#53616C'});});
  g+=`<line x1="${l}" x2="${l+pw}" y1="${base+8}" y2="${base+8}" stroke="#8D99A3"/>`;
  for(let t=0;t<=100;t+=25)g+=`<line x1="${x(t)}" x2="${x(t)}" y1="${base+8}" y2="${base+12}" stroke="#8D99A3"/>`+sT(x(t),base+25,t,{a:'middle',s:11,c:'#53616C'});
  g+=sT(l+pw/2,H-2,tr('Score (0 to 100)','अंक (0 से 100)'),{a:'middle',s:11,c:'#53616C'});
  P.forEach((p,i)=>{if(p.key===me.key)return;g+=`<circle class="pd" cx="${x(p.TSC).toFixed(1)}" cy="${30+(i%8)*6}" r="3.2" fill="#53616C" fill-opacity=".55"/>`;});
  const mn=mean(P.map(p=>p.TSC)),md=median(P.map(p=>p.TSC));
  g+=`<line x1="${x(mn)}" x2="${x(mn)}" y1="22" y2="${base+8}" stroke="#B18B49" stroke-width="2.5"/>`;
  g+=`<line x1="${x(md)}" x2="${x(md)}" y1="22" y2="${base+8}" stroke="#21665B" stroke-width="2" stroke-dasharray="5 3"/>`;
  g+=`<circle class="me" cx="${x(me.TSC).toFixed(1)}" cy="52" r="7" fill="#142D40" stroke="#FFFFFF" stroke-width="2"/>`;
  return svgWrap(W,H,o.title||'',g);
}
function vbarGroupSVG(rows,o={}){ /* horizontal grouped bars: rows [{label, a, b, c}] values in % */
  const W=720,lw=200,rh=46,top=8,pw=W-lw-70,n=rows.length,H=top+n*rh+40,x=v=>lw+pw*v/100;let g='';
  for(let k=0;k<=4;k++){const t=25*k;g+=`<line x1="${x(t)}" x2="${x(t)}" y1="${top}" y2="${top+n*rh}" stroke="#E3E7EA"/>`+sT(x(t),top+n*rh+15,t+'%',{a:'middle',s:11,c:'#53616C'});}
  g+=sT(lw+pw/2,H-6,o.axis||'',{a:'middle',s:11,c:'#53616C'});
  const cols=['#21665B','#142D40','#B18B49'];
  rows.forEach((r,i)=>{const y=top+i*rh;g+=sT(lw-10,y+rh/2+4,r.label,{a:'end',s:12});
    [r.a,r.b,r.c].forEach((v,j)=>{const yy=y+5+j*12;g+=`<rect x="${lw}" y="${yy}" width="${Math.max(v>0?1.5:0,x(v)-lw).toFixed(2)}" height="10" fill="${cols[j]}"/>`+sT(x(v)+5,yy+9,fmt(v,1)+'%',{s:10,c:'#142D40'});});});
  return svgWrap(W,H,o.title||'',g);
}
function chartFig(svg,cap,src,csv,name){
  const id='chart-'+(++CHN);CHARTS[id]={csv,name:name||id};
  return `<figure class="chart" id="${id}">${svg}<figcaption><span>${cap}${src?`<br><span class="tiny">${tr('Source','स्रोत')}: ${src}</span>`:''}</span><span class="exp noprint" role="group" aria-label="${tr('Download this chart','यह चार्ट डाउनलोड करें')}"><button type="button" class="btn btn--sm" data-exp="svg" data-ch="${id}">SVG</button><button type="button" class="btn btn--sm" data-exp="png" data-ch="${id}">PNG</button>${csv?`<button type="button" class="btn btn--sm" data-exp="csv" data-ch="${id}">CSV</button>`:''}</span></figcaption></figure>`;
}
function saveBlob(blob,name){const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),1500);}
function exportChart(id,kind){
  const c=CHARTS[id]||{},svg=$('#'+id+' svg');if(!svg)return;const name='libra_india_'+(c.name||id);
  if(kind==='csv'&&c.csv)return download(name+'.csv',c.csv);
  const s='<?xml version="1.0" encoding="UTF-8"?>\n'+new XMLSerializer().serializeToString(svg);
  if(kind==='svg')return saveBlob(new Blob([s],{type:'image/svg+xml;charset=utf-8'}),name+'.svg');
  const vb=svg.viewBox.baseVal,k=3,img=new Image();
  img.onload=()=>{const cv=document.createElement('canvas');cv.width=vb.width*k;cv.height=vb.height*k;const x=cv.getContext('2d');x.fillStyle='#FFFFFF';x.fillRect(0,0,cv.width,cv.height);x.drawImage(img,0,0,cv.width,cv.height);cv.toBlob(b=>b&&saveBlob(b,name+'.png'),'image/png');};
  img.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(s);
}
function wireCharts(){$$('[data-exp]').forEach(b=>b.onclick=()=>exportChart(b.dataset.ch,b.dataset.exp));}
const tblH=(h,rows,cap,num=[])=>`<div class="tblwrap"><table class="tbl">${cap?`<caption>${cap}</caption>`:''}<thead><tr>${h.map((x,i)=>`<th scope="col"${num.includes(i)?' class="n"':''}>${x}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map((c,i)=>`<td${num.includes(i)?' class="n"':''}>${c}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
const cleanEx=s=>{s=String(s||'').replace(/\[([^\]]*)\]\([^)]*\)/g,'$1').replace(/\]\([^)]*\)/g,' ').replace(/\(?javascript:void\(0\)\)?/g,' ').replace(/https?:\/\/\S+/g,' ').replace(/[\[\]*#|]+/g,' ').replace(/\s+/g,' ').trim();s=s.replace(/^[^\s]{0,14}[)\]]?\s/,'');return s?'… '+s.slice(0,240)+' …':'';};
function coverageOf(L){const ds=FW.core.filter(d=>LIBRAMeasure.applies(d,L.module));const items=ds.flatMap(d=>d.items).concat(FW.modules[L.module]||[]);return {m:items.length,k:items.filter(i=>L.marks[i.id]).length,nd:ds.length,na:FW.core.length-ds.length};}
function dimPlace(L,P,id){const v=L.dims[id];if(v===null||v===undefined)return null;const a=P.filter(x=>x.dims[id]!==null&&x.dims[id]!==undefined);return {r:1+a.filter(x=>x.dims[id]>v+1e-9).length,n:a.length,tie:a.filter(x=>Math.abs(x.dims[id]-v)<1e-9).length>1};}
const placeTxt=(r,n,tie)=>`${tie?'='+r:'#'+r} ${tr('of','/')} ${n}`;
const ext=(u,t)=>u?`<a href="${esc(u)}" target="_blank" rel="noopener noreferrer">${t||esc(u.replace(/^https?:\/\//,'').replace(/\/$/,''))}<span class="sr"> ${tr('(opens in a new tab)','(नए टैब में खुलता है)')}</span></a>`:`<span class="muted">${tr('Not available','उपलब्ध नहीं')}</span>`;
const capDate=s=>{if(!s)return '—';const d=new Date(s);return isNaN(d)?esc(s):d.toLocaleDateString(LANG==='hi'?'hi-IN':'en-GB',{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'});};
function basis(){return `<div class="note">${tr('<b>What a score means.</b> A mark means that a service or resource is visible on the captured library page. It does not verify delivery, use or impact, and missing evidence is not proof that a service is absent. User ratings and satisfaction scores do not enter the score; user-feedback signals are reported separately as context.','<b>अंक का अर्थ।</b> चिह्न का अर्थ है कि कैप्चर किए गए पुस्तकालय पृष्ठ पर सेवा या संसाधन दिखाई देता है। इससे सेवा-प्रदान, उपयोग या प्रभाव की पुष्टि नहीं होती, और प्रमाण न मिलना सेवा के अभाव का प्रमाण नहीं है। उपयोगकर्ता रेटिंग और संतुष्टि अंक, अंक में नहीं जुड़ते; उपयोगकर्ता-प्रतिक्रिया संकेत अलग से संदर्भ के रूप में दिए गए हैं।')}</div>`;}
