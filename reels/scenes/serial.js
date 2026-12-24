// सास-बहू सीरियल: ज़ूम, ज़ूम, ज़ूम
const df=`<linearGradient id="hv" x2="0" y2="1"><stop offset="0" stop-color="#6D1B2B"/><stop offset="1" stop-color="#B4532A"/></linearGradient>`;
const SA={sk:'#D9A074',hr:'#4A3F46',hs:'bun',sh:'#6A0DAD',lash:1,bw:16,ph:.3,mark:`<path d="M0 -84 V-34" stroke="#D7263D" stroke-width="12" stroke-linecap="round"/><circle cy="-22" r="7" fill="#D7263D"/>`,post:[-1,1].map(k=>`<circle cx="${k*128}" cy="76" r="22" fill="#FFD23F" ${ST}/>`).join(''),over:`<path d="M-150 215 Q40 420 190 560 V760 H-190 V300Z" fill="#FFB703" ${ST}/>`+[0,1,2,3].map(i=>`<circle cx="${-110+i*70}" cy="${400+i*84}" r="13" fill="#6A0DAD"/>`).join('')+`<path d="M-70 200 Q0 330 70 200" fill="none" stroke="#FFD23F" stroke-width="16"/><circle cy="272" r="20" fill="#D7263D" ${ST}/>`};
const PA={sk:'#C68A5A',hr:'#15131C',hs:'slick',sh:'#2A6F97',ph:.8,over:`<path d="M-62 196 L0 260 L62 196" fill="#fff" ${ST}/>`+li('M0 260 V700',7)};
const BA={sk:'#E0AC7C',hr:'#2A1A28',hs:'long',sh:'#EF476F',lash:1,ph:1.2,mark:'<circle cy="-46" r="9" fill="#D7263D"/>',over:`<ellipse cx="0" cy="520" rx="160" ry="150" fill="#F56A8C" ${ST}/><path d="M-62 196 Q0 250 62 196" fill="#E0AC7C" ${ST}/>`};
const BK={body:`<path d="M-190 -230 H150 Q186 -230 186 -196 V220 H-190Z" fill="#0EAD69" ${ST}/><path d="M-190 220 H186 V250 H-176 Q-204 240 -190 220Z" fill="#fff" ${ST}/>`+rr(-190,-230,44,450,0,'#0A7F4D',ST)+tx(24,-160,50,'प्रेगनेंसी','#fff')+tx(24,-108,50,'गाइड','#FFE14D'),w:186,ay:70,fy:10,ed:52,ph:.5};
const hv=(t,c='')=>bgf('url(#hv)')+[70,1010].map(x=>box(x-60,300,120,920,8,'#E9C46A')+box(x-84,270,168,50,8,'#F4D58D')).join('')+(c=='x'?'':`<path d="M200 330 Q540 520 880 330 V280 H200Z" fill="#9D0208" ${ST}/>`+g(540,470,1,li('M0 -170 V-60',8,'#FFD23F')+`<path d="M-120 -40 H120 L70 40 H-70Z" fill="#FFD23F" ${ST}/>`+[-90,-30,30,90].map((x,i)=>`<circle cx="${x}" cy="60" r="16" fill="#FFF3C4" opacity="${.6+.4*Math.sin(t*5+i)}"/>`).join('')))+rr(-600,1200,2280,1500,0,'#5A1A12')+(c&&c!='x'?bgf(c,`opacity=".35"`):'');
const zm=u=>u<.0?1:1+.16*Math.min(3,Math.floor(u/.26)+1);
const dz=(C,m,x=540)=>(t,u,o)=>[[540,870,zm(u+.3)],hv(t,['','#D7263D','#1D3557','#D7263D'][Math.min(3,Math.floor((u+.3)/.26)+1)]||'')+speed(t,'#fff',.12)+hum(x,900,1.08,t,o,m,C,{armR:[140,-20],armL:[-230,330]})];
start({TD:TD_,defs:df,hi:'#FFE14D',flash:'#fff',lead:{1:.85,3:.6,5:.35,9:.3,10:.6},push:.05,
 title:{end:TD_.ln[0][1]+.05,r:0,f:t=>box(-480,-120,960,240,20,'#6A0DAD')+box(-460,-100,920,200,12,'none','stroke="#FFD23F" stroke-width="6"')+tx(0,-8,80,'प्रेगनेंसी में सेक्स:','#FFE14D')+tx(0,80,72,'सास का डर vs सच','#fff')},
 SH:[
 (t,u,o)=>[[540,880,t<.45?1.05:1.05+.12*Math.min(3,Math.floor((t-.45)/.24)+1)],hv(t)+hum(540,900,1.08,t,o,'angry',SA,{armR:[250,60],armL:[-230,330],sq:sqz(t,.4,.3)})],
 (t,u,o)=>u<-.4?dz(BA,'shock')(t,u+.55,o):dz(PA,'shock')(t,u+.1,o),
 (t,u,o)=>[[540,890,1.1],hv(t)+hum(540,900,1.08,t,o,'angry',SA,{armR:[240,40+Math.sin(t*9)*20],armL:[-240,240]})],
 (t,u,o)=>[[540,890,1.06+.3*Math.pow(1-c01((u+.55)/.4),2)],hv(t)+rays(540,880,16,t*.3,'#FFE14D',.3)+toon(540,890,1.2*back(c01((u+.55)/.4)),t,o,'happy',BK,{armR:[270,-80],armL:[-260,60],sq:sqz(u,-.2,.5)})],
 (t,u,o)=>[[540,890,1.12],hv(t)+toon(540,920,1.1,t,o,'happy',BK,{armR:[260,20],armL:[-260,120]})+seal(560,560,'लो-रिस्क = सुरक्षित ✓',u,1.6,'#2E8B3A',70,-4)],
 dz(SA,'shock'),
 (t,u,o)=>[[540,890,1.12],hv(t)+toon(370,920,1,t,o,'happy',BK,{armR:[250,-60],lx:.8})+hum(830,960,.86,t,0,'flat',SA,{lx:-1})],
 (t,u,o)=>[[540,890,1.18],hv(t)+hum(540,900,1.08,t,o,'happy',BA,{armL:[-150,420],armR:[230,170],lx:.5})],
 (t,u,o)=>[[540,900,1.05],hv(t)+toon(540,1060,.82,t,o,'flat',BK,{armR:[260,-20],armL:[-260,-20]})+[['ब्लीडिंग',.6],['पानी आना',1.3],['प्लेसेंटा नीचे',2.1]].map(([s,a],i)=>{const w=[250,270,350][i],x=[195,480,820][i];return u>a?g(x,560,back(c01((u-a)/.25)),box(-w/2,-60,w,120,18,'#fff')+tx(0,18,48,s,'#D7263D')):''}).join('')+seal(540,720,'पहले डॉक्टर!',u,3.6,'#D7263D',80,-4)],
 (t,u,o)=>[[540,890,1.08],hv(t)+hum(300,910,1,t,o,'smug',PA,{armR:[250,130],lx:.8})+hum(830,920,.98,t,0,'shock',SA,{lx:-1,armL:[-140,320]})],
 (t,u,o)=>[null,`<g transform="translate(540 1060) scale(1.05) translate(-540 -985)">${hv(t,'x')}</g>`+toon(180,1130,.58,t,0,'happy',BK,{lx:.6})+hum(890,1110,.7,t,0,'happy',SA,{lx:-.6})+hum(540,900,1.04,t,o,'happy',BA,{armR:[200,340],armL:[-200,360]})+foot(u,2.1,'#FFE14D','#3D0C11')]]});
