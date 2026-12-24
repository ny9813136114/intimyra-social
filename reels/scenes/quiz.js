// क्विज़ शो: टाइमिंग का सवाल
const df=`<radialGradient id="qz"><stop offset="0" stop-color="#3A3AFF"/><stop offset="1" stop-color="#0A0A3C"/></radialGradient>`;
const HO={sk:'#D29A68',hr:'#E8E8F0',hs:'slick',sh:'#1A1A40',ph:.2,bw:14,post:[-1,1].map(k=>`<circle cx="${k*46}" cy="2" r="42" fill="none" stroke="#111" stroke-width="7"/>`).join('')+li('M-4 0 H4',7,'#111'),over:`<path d="M-62 196 L0 420 L62 196Z" fill="#fff" ${ST}/><path d="M-60 214 L0 240 L60 214 L60 266 L0 240 L-60 266Z" fill="#D7263D" ${ST}/><path d="M-66 192 L-130 300 L-20 460Z M66 192 L130 300 L20 460Z" fill="#2D2D6B" ${ST}/>`};
const CN={sk:'#B97F52',hr:'#15131C',hs:'mess',sh:'#2EC4B6',ph:.8,over:li('M0 220 V760',8)+[0,1,2].map(i=>`<circle cx="22" cy="${300+i*90}" r="8" fill="#fff"/>`).join('')};
const GO={body:`<g transform="rotate(-18)"><rect x="-210" y="-120" width="420" height="240" rx="120" fill="#FFD60A" ${ST}/><path d="M0 -120 H90 A120 120 0 0 1 90 120 H0Z" fill="#D7263D" ${ST}/><path d="M-150 -70 H-40" stroke="#fff" stroke-width="18" stroke-linecap="round"/></g>`,w:190,ay:80,fy:-10,ph:.5,fc:`<path d="M-120 -52 Q0 -84 120 -52" stroke="#111" stroke-width="0" fill="none"/>`};
const set=(t,c='')=>bgf('url(#qz)')+[0,1,2,3,4,5].map(i=>`<path d="M540 -300 L${-300+i*330+Math.sin(t+i)*60} 1300 h150Z" fill="#8FA3FF" opacity=".13"/>`).join('')+[0,1,2].map(i=>`<ellipse cx="540" cy="1230" rx="${380+i*130}" ry="${50+i*24}" fill="none" stroke="#7DF9FF" stroke-width="8" opacity="${.35+.3*Math.sin(t*3+i)}"/>`).join('')+(c?bgf(c,`opacity="${.18+.12*Math.sin(t*9)}"`):'');
const hexa=(x,y,w,h,c,s,z,f='#fff')=>g(x,y,1,`<path d="M${-w/2} 0 L${-w/2+44} ${-h/2} H${w/2-44} L${w/2} 0 L${w/2-44} ${h/2} H${-w/2+44}Z" fill="${c}" stroke="#FFD60A" stroke-width="7"/>`+tx(0,z*.32,z,s,f));
const ques=(q,ops,u,sel=-1,ok=-1)=>hexa(540,470,980,130,'#14145A',q,54)+ops.map((s,i)=>u>.5+i*.22||sel>=0||ok>=0?hexa(i%2?785:295,610+(i/2|0)*110,470,92,i==ok?'#2E8B3A':i==sel?'#E8850C':'#14145A','ABCD'[i]+'. '+s,48):'').join('');
const Q1=['कभी-कभार जल्दी हो जाना?',['बीमारी','सामान्य']],Q2=['औसत समय कितना?',['1 घंटा','30 मिनट','5 मिनट','2 घंटे']];
const timer=(t,u)=>g(540,1130,1,`<circle r="78" fill="#14145A" stroke="#FFD60A" stroke-width="10"/>`+tx(0,28,80,String(Math.max(1,30-Math.floor(u*4)))));
start({TD:TD_,defs:df,hi:'#FFD60A',flash:'#fff',lead:{2:.6,3:.2,7:.5,8:.35,9:.1,10:.55},push:.06,
 title:{end:TD_.ln[0][0]+1.5,r:0,f:t=>box(-460,-110,920,220,110,'#FFD60A')+tx(0,-6,88,'शीघ्रपतन क्विज़')+tx(0,78,66,'क्या आप जीत पाएँगे? 🏆','#B0143F')},
 SH:[
 (t,u,o)=>[[540,900,1.04],set(t)+hum(540,980,.95,t,o,'happy',HO,{armR:[250,120],armL:[-230,330]})+(t>1.5?ques(...Q1,t-1.5):'')],
 (t,u,o)=>[[540,900,1.06],set(t)+hum(540,1000,.95,t,o,'smug',CN,{armR:[230,60],armL:[-220,330],sq:sqz(u,-.05,.4)})+ques(...Q1,9,0)],
 (t,u,o)=>[[540,900,1.04],set(t,u<1.4?'#D7263D':'#2E8B3A')+hum(540,1000,.92,t,o,u<1.4?'angry':'happy',HO,{armR:[250,100],armL:[-230,330]})+ques(...Q1,9,0,u>1.5?1:-1)],
 (t,u,o)=>[[540,880,1.35],set(t)+hum(540,920,1.08,t,o,'love',CN,{armL:[-120,140,'',1],armR:[120,140,'',1]})],
 (t,u,o)=>[[540,900,1.06],set(t)+[0,1,2].map(i=>g(250+i*290,640,back(c01((u-.2-i*.2)/.25)),`<circle cy="-90" r="66" fill="${i?'#8FA3FF':'#FFD60A'}" ${ST}/><path d="M-110 130 C-110 -10 110 -10 110 130Z" fill="${i?'#8FA3FF':'#FFD60A'}" ${ST}/>`)).join('')+sign(540,840,'3 में से 1',u,1,'#1A1A40','#FFD60A',80)+hum(540,1130,.72,t,o,'happy',HO,{armR:[250,60],armL:[-250,60]})],
 (t,u,o)=>[[540,900,1.04],set(t)+hum(540,1070,.86,t,o,'happy',HO,{armR:[250,120],armL:[-230,330]})+ques(...Q2,u)],
 (t,u,o)=>[[540,900,1.04],set(t)+hum(540,1070,.86,t,o,'smug',CN,{armR:[240,40],armL:[-240,40]})+ques(...Q2,9,0)],
 (t,u,o)=>[[540,900,1.04],set(t,u<.6?'#D7263D':'#2E8B3A')+hum(540,1070,.86,t,o,'happy',HO,{armR:[250,100],armL:[-230,330]})+ques(...Q2,9,0,u>.6?2:-1)+(u>.6?conf(t,LX.LN[7][0]+.6):'')],
 (t,u,o)=>{const k=ease(c01((u+.35)/.4));return[[540,900,1.1],set(t)+toon(-300+k*840,880,1.15,t,o,'smug',GO,{armR:[250,-60+Math.sin(t*12)*30],armL:[-250,60],sq:sqz(u,.05,.5)})+sign(540,540,'ऑनलाइन • बिना जाँच • ₹999',u,.4,'#D7263D','#fff',52)]},
 (t,u,o)=>{const k=c01((u-1.4)/.8);return[[540,900,1.08],set(t,'#D7263D')+hum(320,930,1,t,o,'angry',HO,{armR:[300,60],lx:1})+toon(810+k*600,900-k*300,.75,t,0,'shock',GO,{r:k*300,armL:[-230,-60],armR:[230,-60]})]},
 (t,u,o)=>[null,`<g transform="translate(540 985) scale(1.05) translate(-540 -985)">${set(t)}</g>`+hum(200,1110,.7,t,0,'happy',CN,{lx:.6})+hum(600,910,1.04,t,o,'happy',HO,{armR:[220,270],armL:[-220,320]})+foot(u,2.2,'#FFD60A','#0A0A3C')]]});
