// कुकिंग शो: आज की रेसिपी मेनोपॉज़
const df=`<linearGradient id="kt" x2="0" y2="1"><stop offset="0" stop-color="#FFF3E0"/><stop offset="1" stop-color="#FFD6A5"/></linearGradient>`;
const hat=`<path d="M-120 -80 C-210 -120 -190 -250 -90 -230 C-60 -310 60 -310 90 -230 C190 -250 210 -120 120 -80Z" fill="#fff" ${ST}/>`+box(-124,-116,248,56,14,'#fff');
const CH={sk:'#D29A68',hr:'#6E6A78',hs:'bun',sh:'#fff',lash:1,ph:.3,post:hat,over:`<path d="M-62 196 L0 260 L62 196" fill="#D7263D" ${ST}/>`+[0,1,2].map(i=>`<circle cx="-40" cy="${320+i*70}" r="10" fill="${K}"/><circle cx="40" cy="${320+i*70}" r="10" fill="${K}"/>`).join('')};
const CR={...CH,sk:'#E8825A'};
const HP={sk:'#B97F52',hr:'#15131C',hs:'mess',sh:'#3A86FF',ph:.9,over:`<path d="M-110 260 H110 V760 H-110Z" fill="#FFBE0B" ${ST}/>`+li('M-110 262 L-70 190 M110 262 L70 190',14,'#FFBE0B')};
const kit=(t,hot=0)=>{let h=bgf('url(#kt)');for(let y=0;y<7;y++)for(let x=-1;x<8;x++)h+=rr(x*150+(y%2)*0,430+y*110,144,104,8,(x+y)%2?'#FFE8CC':'#FFFaf2');h+=box(-40,440,300,250,12,'#8D5B4C')+li('M110 440 V690',7)+box(820,440,300,250,12,'#8D5B4C')+li('M970 440 V690',7);if(hot)h+=bgf('#FF3D00',`opacity="${.28+.12*Math.sin(t*8)}"`);return h};
const ctr=(t,fire=0)=>box(-200,1200,1480,900,10,'#6D4C41')+rr(-200,1200,1480,30,0,'#D7CCC8',ST)+g(210,1140,.9,box(-130,-60,260,130,20,'#455A64')+box(-170,-40,340,24,10,'#263238')+(fire?[-70,0,70].map((x,i)=>`<path d="M${x} 110 q-30 -${40+10*Math.sin(t*12+i)} 0 -60 q30 20 0 60Z" fill="#FF6D00"/>`).join(''):''));
const card=(u,rows,c='#D7263D')=>g(540,540,1,box(-430,-100,860,200,22,'#fff')+rows.map(([s,y,z,cc],i)=>tx(0,y,z,s,cc||c)).join(''));
const calr=(u)=>g(540,560,1,box(-450,-110,900,220,20,'#fff')+[...Array(12).keys()].map(i=>{const x=-412+(i%6)*140,y=-90+(i/6|0)*94,on=u>.25+i*.13;return rr(x,y,124,84,12,on?'#FFE0E6':'#F1F3F5',ST)+(on?li(`M${x+36} ${y+20} l52 44 M${x+88} ${y+20} l-52 44`,10,'#D7263D'):tx(x+62,y+58,44,String(i+1),'#8A93A3'))}).join(''));
start({TD:TD_,defs:df,hi:'#FFE14D',flash:'#fff',lead:{5:.45,6:.25,9:.2,10:.5},push:.06,
 title:{end:TD_.ln[1][0]-.05,r:2,f:t=>box(-460,-116,920,232,50,'#D7263D')+tx(0,-8,90,'मेनोपॉज़ क्या है?','#fff')+tx(0,80,70,'सबसे गरम रेसिपी 🔥','#FFE14D')},
 SH:[
 (t,u,o)=>[[540,900,1.08],kit(t)+hum(560,920,1.06,t,o,'happy',CH,{armR:[240,120,li('M10 40 L40 -130',18,'#8A5A34')+`<ellipse cx="44" cy="-150" rx="34" ry="46" fill="#8A5A34" ${ST}/>`],armL:[-230,160],sq:sqz(t,.1,.4)})+ctr(t)+smoke(210,1070,t,5)],
 (t,u,o)=>[[540,900,1.18],kit(t)+hum(540,920,1.08,t,o,'happy',HP,{armR:[180,190,g(0,-60,.6,box(-90,-110,180,220,10,'#fff')+[0,1,2].map(i=>rr(-60,-70+i*46,120,12,5,'#C5CEDC')).join('')),0]})+ctr(t)],
 (t,u,o)=>[[540,900,1.06],kit(t)+hum(540,1000,.92,t,o,'happy',CH,{armR:[240,60],armL:[-240,60]})+ctr(t)+calr(u)],
 (t,u,o)=>[[540,900,1.2],kit(t)+hum(540,920,1.08,t,o,'happy',HP,{armR:[130,60,'',1],lx:.6})+ctr(t)],
 (t,u,o)=>[[540,900,1.06],kit(t)+hum(540,1000,.92,t,o,'happy',CH,{armR:[240,60],armL:[-240,170]})+ctr(t)+card(u,u<2?[['45 – 55 साल',40,130]]:[['भारत में औसत',-14,64,K],['~46 साल',74,96]])],
 (t,u,o)=>[[540,890,1.2+.02*Math.sin(t*9)],kit(t,1)+hum(540,920,1.08,t,o,'shock',CR,{sweat:1,armR:[150,30+Math.sin(t*22)*40],armL:[-150,30-Math.sin(t*22)*40]})+smoke(420,620,t,5)+smoke(660,620,t+.6,5)+ctr(t)],
 (t,u,o)=>[[540,900,1.12],kit(t)+hum(660,920,1.02,t,o,'shock',HP,{armL:[-260,250],lx:-1,ly:.7})+ctr(t)+g(265,870,back(c01(u/.3)),box(-170,-60,340,120,20,'#fff')+tx(0,22,58,'गैस: बंद'))],
 (t,u,o)=>[[540,890,1.2],kit(t,1)+hum(540,920,1.08,t,o,'happy',CR,{sweat:1,armR:[170,20+Math.sin(t*22)*40],armL:[-230,190]})+ctr(t)+seal(540,530,'हॉट फ़्लैश',u,.75,'#D7263D',96,-5)],
 (t,u,o)=>[[540,900,1.2],kit(t)+hum(540,920,1.08,t,o,'smug',HP,{armR:[180,150],lx:.7})+ctr(t)],
 (t,u,o)=>[[540,900,1.1],kit(t)+hum(540,960,1,t,o,'angry',CH,{armR:[200,40],armL:[-230,190]})+ctr(t)+seal(540,540,'अभी भी मुमकिन!',u,1.4,'#D7263D',80,-4)],
 (t,u,o)=>[null,`<g transform="translate(540 1100) scale(1.05) translate(-540 -985)">${kit(t)}</g>`+hum(880,1110,.7,t,0,'happy',HP,{lx:-.6})+hum(470,930,1.02,t,o,'happy',CH,{armR:[220,270],armL:[-220,320]})+foot(u,3.4,'#FFE14D','#4E342E')]]});
