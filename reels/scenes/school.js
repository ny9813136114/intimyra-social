// डिस्चार्ज क्लास की हाज़िरी
const MD={sk:'#D29A68',hr:'#1F1A2E',hs:'bun',sh:'#0B7A75',lash:1,ph:.3,mark:'<circle cy="-46" r="10" fill="#D7263D"/>',post:[-1,1].map(k=>`<circle cx="${k*46}" cy="2" r="44" fill="none" stroke="#1F1A2E" stroke-width="8"/>`).join('')+li('M-4 0 H4',8,'#1F1A2E'),over:`<path d="M-150 215 Q40 420 190 560 V760 H-190 V300Z" fill="#F4D35E" ${ST}/>`};
const DR=(c,hi,extra='',o={})=>({body:`<path d="M0 -240 C40 -140 170 -60 160 60 C150 170 70 210 0 210 C-70 210 -150 170 -160 60 C-170 -60 -40 -140 0 -240Z" fill="${c}" ${ST}/><path d="M-104 20 C-104 -30 -80 -60 -56 -84" fill="none" stroke="${hi}" stroke-width="18" stroke-linecap="round"/>`+extra,bk:box(-150,60,70,150,20,'#D7263D')+box(80,60,70,150,20,'#D7263D'),w:152,ay:80,fy:0,...o});
const SF=DR('#FFFDF6','#E4E0D2',`<path d="M-60 176 L0 196 L60 176 L0 214Z" fill="#1F6FEB" ${ST}/>`,{lash:1}),PN=DR('#FFF4CF','#fff',[[-90,-30],[80,-60],[100,60],[-110,90],[20,150],[-30,-130]].map(([x,y],i)=>`<path d="M${x-22} ${y-10} l22 -14 l24 12 l-6 24 l-30 4Z" fill="#fff" stroke="#D9C68A" stroke-width="5"/>`).join(''),{ph:.8}),MC=DR('#C4C8C4','#E8EAE8',`<path d="M150 90 l70 -44 v90Z" fill="#9BA39B" ${ST}/>`,{ph:1.4}),HR=DR('#A6CE39','#E3F59B',[[-90,-20,20],[90,-40,26],[70,120,18],[-70,130,24],[0,-140,16]].map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#F4FF9E" stroke="#6E8F1C" stroke-width="5"/>`).join(''),{bw:18,ph:.5});
const cls=(t,s='डिस्चार्ज क्लास')=>bgf('#F7E7C6')+box(60,430,960,520,14,'#8A5A34')+box(86,456,908,468,6,'#1F5B45')+tx(540,540,64,s,'#EAF7EF')+(s?li('M300 566 H780',5,'#EAF7EF'):'')+tx(240,880,40,'साफ़ = ठीक','#BFE3CF')+rr(-600,1180,2280,1500,0,'#B98A56')+rr(-600,1180,2280,14,0,'#7A5230');
const desk=(x,y,s)=>g(x,y,s,box(-230,0,460,56,10,'#C98B52')+box(-200,56,400,300,6,'#A66E3A'));
const stu=(C,x,y,s,t,o,m,e)=>toon(x,y,s,t,o,m,C,e)+desk(x,y+190*s,s);
const reg=g(20,-60,.7,box(-100,-130,200,250,8,'#D7263D')+tx(0,-10,46,'हाज़िरी','#fff'),8);
const itch=t=>[0,1,2].map(i=>li(`M${-250+i*6} ${-40+i*50} q-30 ${20*Math.sin(t*20)} -10 40`,9,'#D7263D')+li(`M${250-i*6} ${-40+i*50} q30 ${20*Math.sin(t*20)} 10 40`,9,'#D7263D')).join('');
const stink=(x,y,t)=>[0,1,2].map(i=>`<path d="M${x+i*60} ${y} q${26*Math.sin(t*3+i)} -40 0 -80 t0 -80" fill="none" stroke="#7E8F6A" stroke-width="12" stroke-linecap="round" opacity=".7"/>`).join('');
const mad=(m,ex,e={},s)=>(t,u,o)=>[[540,890,1.16],cls(t)+hum(540,900,1.1,t,o,m,MD,{armL:[-210,250,reg],armR:[250,60+Math.sin(t*8)*18],sq:sqz(u,-.05,.35),...e})+ex(t,u)];
start({TD:TD_,defs:'',hi:'#FFE14D',flash:'#fff',lead:{3:.35,5:.35,7:.4,9:.35,11:.4},push:.06,
 title:{end:TD_.ln[0][1]+.05,r:-2,f:t=>box(-460,-116,920,232,18,'#1F5B45')+box(-442,-98,884,196,12,'none','stroke="#fff" stroke-width="5" stroke-dasharray="14 12"')+tx(0,-10,82,'सफ़ेद पानी: नॉर्मल','#FFE14D')+tx(0,76,76,'या बीमारी? 🤔','#fff')},
 SH:[
 mad('angry',()=>''),
 (t,u,o)=>[[540,930,1.12],cls(t)+stu(SF,540,900,1.02,t,o,'happy',{armR:[190,-190],sq:sqz(u,-.1,.4)})],
 mad('happy',(t,u)=>seal(812,690,'नॉर्मल ✓',u,.7,'#2E8B3A',70)),
 (t,u,o)=>[[540,930,1.12],cls(t)+g(540,900,1.02,itch(t))+stu(PN,540+Math.sin(t*26)*5,900,1.02,t,o,'shock',{armL:[-110,60+Math.sin(t*24)*30,'',1],armR:[110,40-Math.sin(t*24)*30,'',1],sweat:1})],
 mad('flat',(t,u)=>seal(812,690,'यीस्ट?',u,.6,'#D7263D',90)),
 (t,u,o)=>[[540,930,1.12],cls(t)+stink(230,760,t)+stink(720,760,t+1)+stu(MC,540,900,1.02,t,o,'sad',{armL:[-150,170],armR:[150,170]})],
 mad('smug',(t,u)=>seal(812,690,'BV?',u,1.4,'#D7263D',100),{armR:[90,90,'',1]}),
 (t,u,o)=>[[540,930,1.12],cls(t)+`<rect x="-600" y="-600" width="2280" height="3200" fill="#36520B" opacity=".28"/>`+stu(HR,540,900,1.1,t,o,'angry',{armL:[-270,-80],armR:[270,-80],sq:sqz(u,-.2,.5)})],
 mad('angry',(t,u)=>seal(540,530,'जाँच कराओ!',u,.9,'#D7263D',92,-4),{armR:[290,150]}),
 (t,u,o)=>[[540,930,1.12],cls(t)+stu(SF,540,900,1.02+c01((u-1.2)/.5)*.14,t,o,'sad',{armR:[190,-190],lx:.3})],
 mad('happy',(t,u)=>seal(812,690,'सामान्य ✓',u,.5,'#2E8B3A',70)),
 (t,u,o)=>[null,`<g transform="translate(540 1110) scale(1.05) translate(-540 -985)">${cls(t,'')}</g>`+toon(180,1150,.56,t,0,'happy',SF,{lx:.6})+toon(900,1150,.56,t,0,'sad',HR,{lx:-.6})+hum(545,920,1.02,t,o,'happy',MD,{armR:[220,270],armL:[-220,320]})+foot(u,1.6,'#FFE14D','#123A2C')]]});
