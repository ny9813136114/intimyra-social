const P='#2A1838',O='#FF9E6D',D='#E8602C',L='#E8DEF0',T='#1F9D8B',R='#D63C4A',W='#fff';
const c01=x=>Math.max(0,Math.min(1,x)),ease=x=>1-Math.pow(1-c01(x),3),
back=x=>{x=c01(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const pr=(t,a,d=.45)=>c01((t-a)/d);
const g=(x,y,s,inner,r=0,o=1)=>s<=0||o<=0?'':`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})" opacity="${o}">${inner}</g>`;
const tx=(x,y,z,s,f=P,a='middle')=>`<text x="${x}" y="${y}" font-size="${z}" fill="${f}" text-anchor="${a}">${s}</text>`;
const rr=(x,y,w,h,r,f,e='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${e}/>`;
const chk=(x,y,s,c=W)=>g(x,y,s,`<path d="M-22 2 L-6 18 L24 -18" fill="none" stroke="${c}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>`);
const K='#2A1230',ST=`stroke="${K}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"`;
const li=(d,w=8,c=K)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const sqz=(t,a,d=.5)=>{const x=(t-a)/d;return x<0||x>1?0:Math.sin(x*Math.PI*3)*(1-x)};
// munh: khula hua, daant aur jeebh ke saath
function mouth(x,y,w,o,m){if(o>.18){const h=10+o*46;return`<path d="M${x-w} ${y-6} Q${x} ${y-14} ${x+w} ${y-6} Q${x+w*.8} ${y+h} ${x} ${y+h} Q${x-w*.8} ${y+h} ${x-w} ${y-6}Z" fill="#7A1E33" ${ST}/><path d="M${x-w*.75} ${y-3} Q${x} ${y-9} ${x+w*.75} ${y-3} l-4 ${6+o*5} Q${x} ${y+4+o*4} ${x-w*.75+4} ${y+3+o*5}Z" fill="#fff"/>`+(o>.5?`<ellipse cx="${x}" cy="${y+h-10}" rx="${w*.45}" ry="9" fill="#FF7A8A"/>`:'')}
 return m=='sad'?li(`M${x-w*.8} ${y+16} Q${x} ${y-14} ${x+w*.8} ${y+16}`,9):m=='shock'?`<ellipse cx="${x}" cy="${y+10}" rx="${w*.5}" ry="${w*.62}" fill="#7A1E33" ${ST}/>`:m=='flat'?li(`M${x-w*.7} ${y+4} h${w*1.4}`,9):li(`M${x-w} ${y-4} Q${x} ${y+30} ${x+w} ${y-4}`,9)}
function eye(x,y,r,m,lx,ly,t,ph,lash){const b=((t+ph)%2.9)<.11;if(b)return li(`M${x-r} ${y} Q${x} ${y+r*.5} ${x+r} ${y}`,9);const R=m=='shock'?r*1.22:r;
 let s=`<ellipse cx="${x}" cy="${y}" rx="${R*.9}" ry="${R}" fill="#fff" ${ST}/>`;
 s+=m=='love'?`<path transform="translate(${x} ${y+4}) scale(${R/36*(1+Math.sin(t*12)*.12)})" d="M0 26 C-44 -6 -26 -34 0 -12 C26 -34 44 -6 0 26Z" fill="#FF3B6B"/>`:`<circle cx="${x+lx*R*.35}" cy="${y+ly*R*.35}" r="${m=='shock'?R*.34:R*.52}" fill="${K}"/><circle cx="${x+lx*R*.35-R*.16}" cy="${y+ly*R*.35-R*.2}" r="${R*.17}" fill="#fff"/>`;
 if(m=='smug')s+=`<path d="M${x-R*1.05} ${y-R*.12} A${R} ${R*1.05} 0 0 1 ${x+R*1.05} ${y-R*.12}Z" fill="${lash?'#C2559A':'#0003'}" ${ST}/>`;
 if(lash)for(const q of[-1,0,1])s+=li(`M${x+q*R*.6} ${y-R*(q?.82:1.02)} l${q*12} -18`,7);return s}
function conf(t,a){let h='';const u=t-a;if(u<0||u>2.6)return'';for(let i=0;i<46;i++){const an=i*2.4,v=380+(i*83)%520,x=540+Math.cos(an)*v*Math.min(u,.9)*1.1,y=760+Math.sin(an)*v*u*.8-300*u+520*u*u;h+=`<rect x="-11" y="-7" width="22" height="14" fill="${['#FFD84D','#7FE3FF','#fff','#8CF28A','#FF5C8A'][i%5]}" transform="translate(${x} ${y}) rotate(${u*400+i*40})" opacity="${c01(2.6-u)}"/>`}return h}
const tag=(x,y,s,n,c)=>g(x,y,s,`<path d="M-18 34 L0 66 L18 34Z" fill="${c}" ${ST}/>`+rr(-98,-40,196,78,20,c,ST)+tx(0,18,54,n));
const mark=(x,y,s,c,r)=>g(x,y,s,`<text font-size="190" text-anchor="middle" fill="${c}" stroke="${K}" stroke-width="22" paint-order="stroke" stroke-linejoin="round">${r}</text>`,-10);

let MO=0;const LX={};
const box=(x,y,w,h,r,f,e=ST)=>rr(x,y,w,h,r,f,e);
const out=(x,y,z,s,f,sw=20,a='middle')=>`<text x="${x}" y="${y}" font-size="${z}" fill="${f}" text-anchor="${a}" stroke="${K}" stroke-width="${sw}" paint-order="stroke" stroke-linejoin="round">${s}</text>`;
const drop=(x,y,s,o)=>`<path transform="translate(${x} ${y}) scale(${s})" d="M0 -18 Q15 6 0 14 Q-15 6 0 -18Z" fill="#7FD4FF" ${ST} opacity="${o}"/>`;
const sweat=(t,w=150)=>[0,1,2].map(i=>{const u=(t*1.4+i*.33)%1;return drop([-w,w,w+22][i],-90+u*130,1.2,1-u)}).join('');
// insaan: c = roop-rang
function hum(x,y,s,t,o,m,c,e={}){const q=e.sq||0,lx=e.lx||0,ly=e.ly||0,bob=Math.sin(t*3+(c.ph||0))*5;let b='',f='';
 if(c.hs=='long')b+=`<path d="M-132 -20 C-160 -196 160 -196 132 -20 L150 ${230+Math.sin(t*3)*6} Q100 262 60 226 L-60 226 Q-100 262 -150 ${230-Math.sin(t*3)*6}Z" fill="${c.hr}" ${ST}/>`;
 if(c.hs=='bun')b+=`<circle cx="${40+Math.sin(t*4)*3}" cy="-166" r="58" fill="${c.hr}" ${ST}/>`;
 if(e.legs)b+=[0,1].map(k=>{const w=Math.sin(t*16+k*3.14),fx=(k?70:-70)+w*150,fy=690-Math.max(0,w)*90;return li(`M${k?80:-80} 470 Q${(k?90:-90)+w*110} 590 ${fx} ${fy}`,84)+li(`M${k?80:-80} 470 Q${(k?90:-90)+w*110} 590 ${fx} ${fy}`,66,'#3A3350')+`<ellipse cx="${fx+18}" cy="${fy+34}" rx="58" ry="28" fill="#fff" ${ST}/>`}).join('');b+=`<path d="M-${e.legs?200:224} ${e.legs?510:900} L-212 336 C-206 236 -130 204 -62 194 L62 194 C130 204 206 236 212 336 L${e.legs?200:224} ${e.legs?510:900}Z" fill="${c.sh}" ${ST}/>`;
 b+=c.nk||'';b+=rr(-38,96,76,124,34,c.sk,ST)+`<path d="M-34 140 Q0 172 34 140 V120 H-34Z" fill="#0002"/>`;b+=c.over||'';
 f+=[-1,1].map(d=>`<ellipse cx="${d*118}" cy="18" rx="22" ry="29" fill="${c.sk}" ${ST}/>`).join('')+`<path d="M-116 -30 C-116 -150 116 -150 116 -30 C120 70 76 142 0 142 C-76 142 -120 70 -116 -30Z" fill="${c.sk}" ${ST}/>`;
 const H={short:`<path d="M-122 -8 C-150 -160 -50 -182 14 -166 C104 -180 146 -104 122 -8 C112 -46 100 -62 82 -70 C20 -48 -48 -54 -84 -74 C-104 -54 -114 -36 -122 -8Z"/>`,slick:`<path d="M-122 -14 C-140 -150 -30 -190 50 -172 C130 -160 138 -80 122 -14 C114 -60 96 -86 60 -92 C0 -88 -60 -92 -92 -72 C-108 -60 -116 -40 -122 -14Z"/><path d="M-60 -140 Q10 -176 80 -138" stroke="#fff5"/>`,mess:`<path d="M-124 -6 L-150 -70 L-118 -78 L-140 -140 L-84 -128 L-80 -184 L-30 -146 L10 -196 L36 -148 L92 -178 L96 -122 L148 -130 L122 -76 L150 -62 L122 -6 C110 -50 90 -66 70 -70 C10 -50 -50 -56 -84 -72 C-106 -54 -116 -36 -124 -6Z"/>`,up:`<path d="M-124 -10 L-176 -150 L-112 -118 L-120 -230 L-60 -146 L-34 -262 L4 -150 L44 -258 L66 -142 L128 -222 L114 -112 L178 -144 L122 -10 C110 -50 90 -66 70 -70 C10 -50 -50 -56 -84 -72 C-106 -54 -116 -36 -124 -10Z"/>`,long:`<path d="M-120 6 C-128 -160 128 -160 120 6 C104 -60 60 -88 14 -100 C-20 -70 -90 -50 -120 6Z"/>`,bun:`<path d="M-120 -4 C-130 -168 130 -168 120 -4 C100 -70 44 -96 0 -94 C-44 -96 -100 -70 -120 -4Z"/>`}[e.hs||c.hs];
 if(H)f+=H.replace(/<path d/,`<path fill="${c.hr}" ${ST} d`).replace('<path d="M-60 -140','<path fill="none" stroke-width="9" stroke-linecap="round" d="M-60 -140');
 for(const d of[-1,1]){f+=eye(d*47,8,29,m,lx,ly,t,c.ph||0,c.lash);const r=m=='angry'?1:m=='sad'||m=='shock'?-1:.25;f+=li(`M${d*47-28} ${-40-(m=='shock'?14:0)-d*-1*r*-9*1} L${d*47+28} ${-40-(m=='shock'?14:0)+d*-1*r*-9*-1}`,c.bw||10,c.br||c.hr)+`<ellipse cx="${d*76}" cy="58" rx="20" ry="11" fill="#E8483C" opacity=".28"/>`}
 f+=li('M-7 38 Q2 52 12 40',7,'#0006')+(c.pre||'')+mouth(0,c.my||84,c.mw||33,o,m)+(c.post||'');
 for(const[k,p]of[['armL',-1],['armR',1]])if(e[k]){const[ax,ay]=e[k],sx=p*180,w=`M${sx} 330 Q${sx+p*70} ${(330+ay)/2+60} ${ax} ${ay}`;b+=li(w,74)+li(w,58,c.sh)+`<circle cx="${ax}" cy="${ay}" r="36" fill="${c.sk}" ${ST}/>`+(e[k][2]?g(ax,ay,1,e[k][2]):'')}
 // haath chehre ke upar bhi aa sakte hain
 return`<g transform="translate(${x} ${y+bob}) scale(${s*(1+q*.1)} ${s*(1-q*.12)}) rotate(${e.r||0})">${b.replace('@@','')}${g(0,0,1,f,(e.tilt||0)+Math.sin(t*1.9+(c.ph||0))*1.5)}${e.sweat?sweat(t):''}${e.top||''}</g>`}
// phal, dibba, chadar jaise kirdaar: c = {bk, body, fr: peeche/sharir/aage ka svg, w: kandhe, ay: baazu ki unchai, fy: chehre ki unchai, ed, er: aankh, ac: baazu ka rang}
function toon(x,y,s,t,o,m,c,e={}){const q=e.sq||0,b=Math.sin(t*3.6+(c.ph||0))*6,w=c.w||150,ay=c.ay||90,fy=c.fy||0,d=c.ed||56,r=c.er||36;
 const arm=(p,i)=>{const sx=(i?1:-1)*w,ex=(sx+p[0])/2+(i?46:-46),v=`M${sx} ${ay} Q${ex} ${(ay+p[1])/2+50} ${p[0]} ${p[1]}`;return li(v,c.ac?40:20)+(c.ac?li(v,25,c.ac):'')+`<circle cx="${p[0]}" cy="${p[1]}" r="28" fill="${c.hc||'#fff'}" ${ST}/>`+(p[2]?g(p[0],p[1],1,p[2]):'')};
 const A=[e.armL||[-w-90,ay+110],e.armR||[w+90,ay+110]],up=A.map(p=>p[3]);
 const br=m=='angry'?[-16,14]:m=='sad'||m=='shock'?[12,-12]:[0,-6];
 return`<g transform="translate(${x} ${y+b}) scale(${s*(1+q*.13)} ${s*(1-q*.13)}) rotate(${(e.r||0)+Math.sin(t*2.1+(c.ph||0))*1.6})">`+(c.bk||'')+A.map((p,i)=>up[i]?'':arm(p,i)).join('')+c.body+`<g transform="translate(0 ${fy})">`+[-1,1].map(k=>eye(k*d,0,r,m,e.lx||0,e.ly||0,t,c.ph||0,c.lash)+li(`M${k*(d+r)} ${-r-20+br[0]} L${k*(d-r*.8)} ${-r-20+br[1]}`,c.bw||12)+`<ellipse cx="${k*(d+r*.9)}" cy="${r+18}" rx="19" ry="11" fill="#E8483C" opacity=".3"/>`).join('')+mouth(0,r+(c.my||40),c.mw||38,o,m)+(c.fc||'')+`</g>`+(c.fr||'')+A.map((p,i)=>up[i]?arm(p,i):'').join('')+(e.sweat?sweat(t,w+20):'')+(e.top||'')+`</g>`}
const mic=(c,s='')=>li('M0 10 L-14 110',26)+li('M0 10 L-14 110',14,'#444')+`<circle cy="-22" r="38" fill="#777" ${ST}/><path d="M-30 -34 H30 M-34 -14 H34 M-14 -54 V8 M14 -54 V8" stroke="${K}" stroke-width="4"/>`+box(-44,14,72,46,8,c)+tx(-8,48,30,s,'#fff');
const rays=(x,y,n,t,f,o)=>[...Array(n).keys()].map(i=>{const a=i*6.2832/n+t,b=a+3.1416/n;return`<path d="M${x} ${y} L${x+Math.cos(a)*2200} ${y+Math.sin(a)*2200} L${x+Math.cos(b)*2200} ${y+Math.sin(b)*2200}Z" fill="${f}" opacity="${o}"/>`}).join('');
const vg=`<radialGradient id="vg" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></radialGradient>`;
const foot=(u,a,c,f)=>rr(-20,1500,1120,440,0,f)+rr(-20,1500,1120,9,0,c)+g(540,1592,back(c01((u-a)/.4))*(1+Math.sin(u*6)*.015),rr(-300,-58,600,116,58,c,ST)+tx(0,23,68,'intimyra.com',K))+g(540,1712,1,tx(0,0,38,'18+ · सिर्फ़ जानकारी के लिए, डॉक्टर की सलाह नहीं','#fff'),0,ease(c01((u-a)/.4)));
function start(cfg){const TD=cfg.TD,LN=TD.ln,n=LN.length,TX=TD.cap.map(c=>{let hi=0;return c.split('|').map(l=>l.split(' ').map(w=>{const a=w.startsWith('*'),z=/\*[!?…,।:.]*$/.test(w)&&w.length>1;if(a)hi=1;const r=[w.replace(/\*/g,''),hi];if(z)hi=0;return r}))});
 const cut=LN.map((l,i)=>i?l[0]-(cfg.lead[i]||.07):0);LX.LN=LN;
 window.render=t=>{let i=0;while(i<n-1&&t>=cut[i+1])i++;MO=TD.env[Math.round(t*30)]||0;const u=t-LN[i][0],L=LN[i][1]-LN[i][0];let[c,b,noz]=cfg.SH[i](t,u,MO,L);let h=`<defs>${vg}${cfg.defs||''}</defs>`;
  if(c){const z=c[2]*(1+(cfg.push||.05)*c01(u/L))*(1+MO*.008);h+=`<g transform="translate(540 985) scale(${z}) translate(${-c[0]} ${-c[1]})">${b}</g>`}else h+=b;
  if(i<n-1&&!noz)h+=rr(0,0,1080,1920,0,'url(#vg)');h+=cfg.over?cfg.over(t,i,u,cut):'';
  const fl=1-c01((t-cut[i])/.1);if(i&&fl>0)h+=rr(0,0,1080,1920,0,cfg.flash||'#fff',`opacity="${fl*.35}"`);
  h+=rr(0,0,1080*t/TD.T,11,0,cfg.hi);
  if(cfg.title&&t<cfg.title.end)h+=g(540,265,t<.01?1:.94+.06*back(c01(t/.4)),cfg.title.f(t),cfg.title.r||0,1-c01((t-cfg.title.end+.25)/.25));
  document.getElementById('s').innerHTML=h;const el=document.getElementById('cap'),wl=w=>Math.max(1,w.replace(/[^\u0904-\u0939\u0958-\u0961a-z0-9]/gi,'').length+(/[0-9]/.test(w)?2:0)),tot=TX[i].flat().reduce((x,w)=>x+wl(w[0]),0);let k=0;
  el.style.top=(i==n-1?205:1385)+'px';el.innerHTML=TX[i].map(l=>`<div>${l.map(w=>{const a=LN[i][0]+L*k/tot-.06,d=L*wl(w[0])/tot;k+=wl(w[0]);const p=c01((t-a)/.15),on=t>=a&&t<a+d+.05;return`<span style="opacity:${c01(p*3)};transform:scale(${(.7+.3*back(p))*(on?1.06:1)});color:${w[1]?cfg.hi:'#fff'}">${w[0]}</span>`}).join('')}</div>`).join('');el.style.fontSize='84px';const mw=Math.max(...[...el.children].map(d=>[...d.children].reduce((a,x)=>a+x.offsetWidth+24,-24)));if(mw>960)el.style.fontSize=84*960/mw+'px'}}

// ---- nayi kahaniyon ka saajha saamaan ----
const bgf=(f,e='')=>rr(-600,-600,2280,3200,0,f,e);
const tw=(s,z)=>[...s].filter(c=>!/[\u0900-\u0903\u093A-\u094F\u0962\u0963\u200C\u200D\uFE0F]/.test(c)).reduce((a,c)=>a+(/[\u0900-\u097F]/.test(c)?.68:c==' '?.28:c.codePointAt(0)>0x2000?1.05:/[A-Z]/.test(c)?.76:.62),0)*z;
const sign=(x,y,s,u,a=0,f=K,bg='#fff',z=60,r=0)=>{const w=Math.min(1000,tw(s,z)+70);return g(x,y,back(c01((u-a)/.3)),box(-w/2,-z*.95,w,z*1.75,z*.3,bg)+tx(0,z*.27,z,s,f),r)};
const seal=(x,y,s,u,a,c,z=110,r=-10)=>{const k=c01((u-a)/.13),w=tw(s,z)+70;return k<=0?'':g(x,y,2.3-1.3*ease(k),box(-w/2,-z*.78,w,z*1.4,16,'#fff',`stroke="${c}" stroke-width="16"`)+tx(0,z*.3,z,s,c),r,k)};
const star=(x,y,s,c,r=0)=>g(x,y,s,`<path d="M0 -120 L30 -62 L92 -84 L74 -22 L132 0 L74 24 L92 86 L30 64 L0 122 L-30 64 L-92 86 L-74 24 L-132 0 L-74 -22 L-92 -84 L-30 -62Z" fill="${c}" ${ST}/>`,r);
const no=(x,y,s,i)=>g(x,y,s,`<circle r="150" fill="#fff" ${ST}/>${i}<circle r="150" fill="none" stroke="#D7263D" stroke-width="26"/>`+li('M-104 -104 L104 104',26,'#D7263D'));
const speed=(t,c='#fff',o=.5)=>[...Array(14).keys()].map(i=>rr(((i*317-t*2600)%1700+1700)%1700-400,430+i*68,260,9,4,c,`opacity="${o}"`)).join('');
const smoke=(x,y,t,n=6,c='#fff')=>[...Array(n).keys()].map(i=>{const v=(t*.5+i/n)%1;return`<circle cx="${x+Math.sin(i*2+t)*30*v}" cy="${y-v*260}" r="${16+v*46}" fill="${c}" opacity="${.5*(1-v)}"/>`}).join('');
const face4=(x,y,s,t,o,m,ph=0)=>g(x,y,s,eye(-56,0,36,m,0,0,t,ph)+eye(56,0,36,m,0,0,t,ph)+mouth(0,72,38,o,m));
const SPM=(c='#EAF4FF',cap='')=>({bk:`<path d="M0 120 C60 220 -70 280 10 360 C60 410 10 450 30 480" fill="none" stroke="${K}" stroke-width="52" stroke-linecap="round"/><path d="M0 120 C60 220 -70 280 10 360 C60 410 10 450 30 480" fill="none" stroke="${c}" stroke-width="36" stroke-linecap="round"/>`,body:`<path d="M0 -190 C120 -190 170 -80 160 20 C150 130 70 170 0 170 C-70 170 -150 130 -160 20 C-170 -80 -120 -190 0 -190Z" fill="${c}" ${ST}/><path d="M-110 -70 C-100 -120 -70 -145 -40 -152" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round"/>`+cap,w:150,ay:70,fy:-40,ph:.4});
const EGG={body:`<circle r="215" fill="#FFB3D1" opacity=".55"/><circle r="185" fill="#FF7FB2" ${ST}/><circle cx="-70" cy="-80" r="34" fill="#fff" opacity=".6"/>`,w:178,ay:50,fy:-10,ed:64,er:42,lash:1,ph:.9,mw:42};
const KIT=(l2=0,lab='')=>({fc:lab?tx(0,172,50,lab,'#1F6FEB'):'',body:box(-105,-270,210,540,70,'#fff')+box(-60,-205,120,110,18,'#EEF3F7')+rr(-36,-190,18,80,4,'#D81E5B')+(l2?rr(10,-190,18,80,4,'#D81E5B'):'')+box(-34,190,68,56,22,'#CDE8F5'),w:104,ay:60,fy:0,ed:44,er:30,mw:30,my:34,ph:1.7,lash:1});
