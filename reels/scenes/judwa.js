// मसाला फ़िल्म: मेले में बिछड़े PCOD और PCOS
const df=`<linearGradient id="sn" x2="0" y2="1"><stop offset="0" stop-color="#3A0CA3"/><stop offset=".55" stop-color="#F72585"/><stop offset="1" stop-color="#FFB703"/></linearGradient>`;
const OV=(c,n,hat)=>({body:`<path d="M-190 10 C-190 -130 -90 -190 10 -186 C130 -182 200 -110 190 20 C180 150 90 200 0 196 C-110 192 -190 130 -190 10Z" fill="${c}" ${ST}/>`+[[-110,-110],[-50,-146],[30,-150],[104,-116],[146,-50],[-150,-46]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="21" fill="#FFF3F8" stroke="${K}" stroke-width="5"/>`).join('')+box(-88,128,176,72,16,'#fff')+tx(0,182,56,n),w:186,ay:60,fy:-14,ed:58,er:40,hc:'#fff',bk:hat});
const muf=`<path d="M-120 150 L-190 330 L-120 310 L-90 160Z M120 150 L170 310 L110 330 L80 160Z" fill="#FFD23F" ${ST}/>`;
const PD=OV('#FF6B9D','PCOD',muf),PS=OV('#7B5CFF','PCOS',muf);PS.ph=.9;PD.my=78;PS.my=78;
PS.fc=`<path d="M0 44 Q-46 26 -80 40 Q-40 72 0 58 Q40 72 80 40 Q46 26 0 44Z" fill="#1A1420"/>`;
const MAA={sk:'#C68A5A',hr:'#ECEBF5',hs:'long',sh:'#fff',lash:1,ph:.5,bw:14,over:`<path d="M-150 215 Q40 420 190 560 V760 H-190 V300Z" fill="#E3E4F2" ${ST}/>`,mark:'<path d="M-124 -30 C-120 -110 -60 -128 0 -128 C60 -128 120 -110 124 -30" fill="none" stroke="#C9CBD6" stroke-width="12"/>'};
const RI={sk:'#D9A074',hr:'#3A241C',hs:'long',sh:'#06B6D4',lash:1,ph:1.2};
const mela=t=>{let h=bgf('url(#sn)');h+=g(860,560,1,`<g transform="rotate(${t*20})"><circle r="230" fill="none" stroke="#2B0A3D" stroke-width="16"/>${[0,1,2,3,4,5,6,7].map(i=>{const a=i*.7854;return li(`M0 0 L${Math.cos(a)*230} ${Math.sin(a)*230}`,8,'#2B0A3D')+`<circle cx="${Math.cos(a)*230}" cy="${Math.sin(a)*230}" r="30" fill="${['#FFD23F','#06D6A0','#fff','#F72585'][i%4]}" stroke="#2B0A3D" stroke-width="7"/>`}).join('')}</g>`)+li('M860 560 L740 1200 M860 560 L980 1200',14,'#2B0A3D');
 h+=`<path d="M-60 900 L130 690 L320 900Z" fill="#FFD23F" ${ST}/>`+box(-40,900,340,320,4,'#D7263D')+[0,2,4].map(i=>rr(-40+i*68,904,68,312,0,'#fff')).join('');for(let i=0;i<14;i++)h+=`<circle cx="${i*90-40}" cy="${430+Math.sin(i*.9)*26}" r="13" fill="${['#FFD23F','#fff','#06D6A0'][i%3]}" opacity="${.5+.5*Math.sin(t*6+i)}"/>`;return h+rr(-600,1210,2280,1500,0,'#5B2A6E')};
const lab=t=>bgf('#DDF3F5')+[...Array(12).keys()].map(i=>rr(-600,360+i*100,2280,3,0,'#BFE1E5')).join('')+rr(-600,1210,2280,1500,0,'#8CC7CF');
const petals=t=>[...Array(22).keys()].map(i=>`<ellipse cx="${(i*137)%1200-40+Math.sin(t*2+i)*30}" cy="${(i*211+t*260)%1700-100}" rx="16" ry="9" transform="rotate(${t*90+i*40} ${(i*137)%1200-40} ${(i*211+t*260)%1700-100})" fill="${i%2?'#FF9EC4':'#FFD23F'}"/>`).join('');
const scan=(x,y,s)=>g(x,y,s,box(-190,-150,380,300,20,'#22303C')+`<path d="M0 -110 L150 100 Q0 150 -150 100Z" fill="#5B6B78"/>`+[[-60,40],[-20,80],[40,70],[70,20],[0,20],[-30,-10]].map(([a,b])=>`<circle cx="${a}" cy="${b}" r="17" fill="#0E161D"/>`).join(''));
start({TD:TD_,defs:df,hi:'#FFE14D',flash:'#fff',lead:{3:.45,9:.45,10:.5},push:.06,
 title:{end:TD_.ln[1][0]-.05,r:-3,f:t=>out(0,-20,150,'PCOD या PCOS?','#FFE14D',24)+box(-330,30,660,92,12,'#D7263D')+tx(0,98,60,'मेले में बिछड़े भाई','#fff')},
 SH:[
 (t,u,o)=>[[540,900,1.12],mela(t)+rays(540,900,14,t*.3,'#fff',.14)+toon(540,900,1.2,t,o,'smug',PD,{armL:[-190,150,'',1],armR:[230,-140],sq:sqz(t,.15,.5)})],
 (t,u,o)=>[[540,900,1.12],mela(t)+rays(540,900,14,-t*.3,'#fff',.14)+toon(540,900,1.2,t,o,'smug',PS,{armR:[190,150,'',1],armL:[-230,-140],sq:sqz(u,-.1,.5)})],
 (t,u,o)=>[[540,900,1.08],mela(t)+toon(270,900,.95,t,o,'shock',PD,{armR:[230,-20],lx:1})+toon(810,900,.95,t,0,'flat',PS,{lx:-1,armL:[-190,150]})],
 (t,u,o)=>[[540,860,1.06+.3*Math.pow(1-c01((u+.4)/.35),2)],mela(t)+hum(540,880,1.12,t,o,'shock',MAA,{armR:[270,-60],armL:[-270,-60],sweat:0})+petals(t)],
 (t,u,o)=>[[540,880,1.14],mela(t)+hum(400,900,1.02,t,o,'happy',MAA,{armR:[250,130],lx:.6})+toon(850,960,.66,t,0,'sad',PD,{lx:-1})+sign(540,560,'PCOD = आम बोलचाल का लेबल',u,.8,'#D7263D','#fff',54)],
 (t,u,o)=>[[540,890,1.4],mela(t)+toon(540,900,1.15,t,o,'sad',PD,{armL:[-120,150,'',1],armR:[120,150,'',1],sweat:1})],
 (t,u,o)=>[[540,900,1.12],mela(t)+hum(370,900,1.02,t,o,'love',MAA,{armR:[340,60],lx:.8})+toon(800,960,.8,t,0,'happy',PD,{lx:-.6})],
 (t,u,o)=>[[540,900,1.1],lab(t)+hum(380,900,1.05,t,o,'shock',RI,{armR:[260,60],lx:.8,sweat:1})+scan(810,740,1+.03*Math.sin(t*6))],
 (t,u,o)=>[[540,900,1.05],lab(t)+toon(540,1010,.85,t,o,'happy',PS,{armR:[250,-120],armL:[-250,40]})+[['अनियमित ओव्यूलेशन',.25],['ज़्यादा एंड्रोजन',.55],['स्कैन या AMH',.85]].map(([s,a],i)=>{const k=back(c01((u-a)/.25));return k<=0?'':g(540,470+i*118,k,box(-380,-50,760,100,18,'#fff')+box(-352,-30,60,60,10,u>1.5+i*.25&&i<2?'#2E8B3A':'#fff')+(u>1.5+i*.25&&i<2?li('M-340 2 L-326 16 L-304 -14',10,'#fff'):'')+tx(40,18,52,s))}).join('')],
 (t,u,o)=>{const k=ease(c01((u+.4)/.5));return[[540,900,1.12],mela(t)+rays(540,900,14,t*.3,'#fff',.2)+toon(20+k*350,900,1,t,o,'love',PD,{armR:[230,60],r:6,lx:1})+toon(1060-k*350,900,1,t,0,'love',PS,{armL:[-230,60],r:-6,lx:-1})+petals(t)+conf(t,LX.LN[9][0])]},
 (t,u,o)=>[null,`<g transform="translate(540 985) scale(1.05) translate(-540 -985)">${lab(t)}</g>`+toon(190,1120,.62,t,0,'happy',PD,{lx:.6})+toon(895,1120,.62,t,0,'happy',PS,{lx:-.6})+hum(545,900,1.04,t,o,'happy',RI,{armR:[220,260],armL:[-220,320]})+foot(u,3.3,'#FFE14D','#3A0CA3')]]});
