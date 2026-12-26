const {createCanvas,GlobalFonts}=require('@napi-rs/canvas');
for(const w of [400,500,600,700])GlobalFonts.registerFromPath(`node_modules/@fontsource/fredoka/files/fredoka-latin-${w}-normal.woff2`,'Fredoka');
const C={ink:'#1C2B45',red:'#EF4B4B',green:'#12A66A',yel:'#FFC233',blue:'#2F6FED',org:'#FF7A3D',white:'#fff',grey:'#8A94A6',soft:'#E9EDF3',teal:'#17A2A6'};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>a+(b-a)*t;
const io=t=>{t=cl(t);return t*t*(3-2*t)},out=t=>1-Math.pow(1-cl(t),3),back=t=>{t=cl(t);return t<=0?0:1+2.2*Math.pow(t-1,3)+1.2*Math.pow(t-1,2)};
function mk(c){
 const G={c,C};
 G.at=(x,y,s,f,r=0,a=1)=>{if(s<=.001||a<=.003)return;c.save();c.globalAlpha*=a;c.translate(x,y);c.rotate(r);c.scale(s,s);f();c.restore()};
 G.rr=(x,y,w,h,r,fill,st,lw=6)=>{c.beginPath();c.roundRect(x,y,w,h,r);if(fill){c.fillStyle=fill;c.fill()}if(st){c.strokeStyle=st;c.lineWidth=lw;c.stroke()}};
 G.card=(x,y,w,h,fill='#fff',r=28)=>{G.rr(x,y+10,w,h,r,'rgba(28,43,69,.13)');G.rr(x,y,w,h,r,fill)};
 G.circ=(x,y,r,fill,st,lw=6)=>{c.beginPath();c.arc(x,y,Math.max(0,r),0,7);if(fill){c.fillStyle=fill;c.fill()}if(st){c.strokeStyle=st;c.lineWidth=lw;c.stroke()}};
 G.line=(pts,st,lw=8,dash)=>{c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.strokeStyle=st;c.lineWidth=lw;c.lineCap=c.lineJoin='round';c.setLineDash(dash||[]);c.stroke();c.setLineDash([])};
 G.poly=(pts,fill)=>{c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();c.fillStyle=fill;c.fill()};
 G.T=(s,x,y,sz,col=C.ink,w=600,al='center',max)=>{c.font=`${w} ${sz}px Fredoka, Inter`;if(max){const m=c.measureText(s).width;if(m>max)c.font=`${w} ${sz*max/m}px Fredoka, Inter`}c.textAlign=al;c.textBaseline='middle';c.fillStyle=col;c.fillText(s,x,y)};
 G.W=(s,sz,w=600)=>{c.font=`${w} ${sz}px Fredoka, Inter`;return c.measureText(s).width};
 G.arrow=(x1,y1,x2,y2,col,lw=12,p=1)=>{p=cl(p);if(p<=.02)return;const x=lerp(x1,x2,p),y=lerp(y1,y2,p),a=Math.atan2(y2-y1,x2-x1),h=lw*2.6;G.line([[x1,y1],[x-Math.cos(a)*h*.6,y-Math.sin(a)*h*.6]],col,lw);G.poly([[x,y],[x-h*Math.cos(a-.55),y-h*Math.sin(a-.55)],[x-h*Math.cos(a+.55),y-h*Math.sin(a+.55)]],col)};
 G.chip=(s,x,y,sz,bg,p=1,col='#fff')=>G.at(x,y,p,()=>{const w=G.W(s,sz)+sz*1.3;G.rr(-w/2,-sz*.85,w,sz*1.7,sz*.85,bg);G.T(s,0,2,sz,col)});
 G.coin=(x,y,r,s='€',col=C.yel)=>{G.circ(x,y+r*.12,r,'rgba(28,43,69,.18)');G.circ(x,y,r,col);G.circ(x,y,r*.78,null,'rgba(255,255,255,.55)',r*.09);G.T(s,x,y+r*.05,r*1.05,'#fff',700)};
 G.check=(x,y,r,ok=true)=>{G.circ(x,y,r,ok?C.green:C.red);ok?G.line([[x-r*.42,y],[x-r*.1,y+r*.34],[x+r*.45,y-r*.34]],'#fff',r*.22):(G.line([[x-r*.35,y-r*.35],[x+r*.35,y+r*.35]],'#fff',r*.22),G.line([[x+r*.35,y-r*.35],[x-r*.35,y+r*.35]],'#fff',r*.22))};
 G.warn=(x,y,r)=>{G.poly([[x,y-r],[x+r*1.05,y+r*.8],[x-r*1.05,y+r*.8]],C.yel);G.line([[x,y-r],[x+r*1.05,y+r*.8],[x-r*1.05,y+r*.8],[x,y-r]],C.yel,r*.25);G.line([[x,y-r*.35],[x,y+r*.2]],C.ink,r*.2);G.circ(x,y+r*.53,r*.12,C.ink)};
 G.candle=(x,o,cl2,h,l,w)=>{const up=cl2<=o,k=up?C.green:C.red;G.line([[x,h],[x,l]],k,Math.max(4,w*.12));G.rr(x-w/2,Math.min(o,cl2),w,Math.max(6,Math.abs(o-cl2)),Math.min(10,w*.2),k)};
 // personnage complet, pieds en (0,0), ~520 de haut
 const limb=(x0,y0,x1,y1,a,b,bend,col,lw)=>{let d=Math.hypot(x1-x0,y1-y0),m=a+b-1;if(d>m){x1=x0+(x1-x0)*m/d;y1=y0+(y1-y0)*m/d;d=m}const g=Math.atan2(y1-y0,x1-x0),k=Math.acos(cl((a*a+d*d-b*b)/(2*a*d),-1,1))*bend,ex=x0+a*Math.cos(g+k),ey=y0+a*Math.sin(g+k);c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo(ex,ey,x1,y1);c.strokeStyle=col;c.lineWidth=lw;c.lineCap='round';c.lineJoin='round';c.beginPath();c.moveTo(x0,y0);c.lineTo(ex,ey);c.lineTo(x1,y1);c.stroke();return[x1,y1]};
 G.person=(o)=>{const {t=0,top='#2F6FED',skin='#F2B98F',hair='#3A2418',pants='#33415C',shoe='#FF7A3D',girl,mouth=0,mood='ok',L=[-70,175],R=[70,175],look=0,ph=0,lean=0,walk=0,hood}=o;
  const br=Math.sin(t*2.1+ph)*3,sw=Math.sin(t*1.1+ph)*4;
  const w1=Math.sin(t*9+ph)*34*walk;
  c.beginPath();c.ellipse(0,4,105,15,0,0,7);c.fillStyle='rgba(28,43,69,.14)';c.fill();
  c.save();c.rotate(lean);
  for(const [sx,q] of [[-1,w1],[1,-w1]]){const fx=sx*34+q,fy=-14-Math.max(0,q)*.35;limb(sx*26+sw*.4,-185+br*.4,fx,fy,88,90,-sx*.6*(walk?1:.25),pants,44);G.rr(fx-24+(walk?6:sx*8),fy-14,58,28,14,shoe);G.rr(fx-24+(walk?6:sx*8),fy+6,58,9,4,'#fff')}
  c.translate(sw*.5,br);
  const sh=-318;if(girl){c.beginPath();c.ellipse(0,sh-66,90,112,0,0,7);c.fillStyle=hair;c.fill()} const arm=(sx,h)=>{const e=limb(sx*56,sh+16,sx*56+h[0],sh+16+h[1],88,88,sx*(h[1]<120?1:-1)*(o.flip?-1:1),top,36);G.circ(e[0],e[1],20,skin);return e};
  if(o.backArms){arm(-1,L);arm(1,R)}
  c.beginPath();c.moveTo(-64,sh+8);c.quadraticCurveTo(-60,sh-16,-26,sh-18);c.lineTo(26,sh-18);c.quadraticCurveTo(60,sh-16,64,sh+8);c.lineTo(60,-178);c.quadraticCurveTo(0,-160,-60,-178);c.closePath();c.fillStyle=top;c.fill();
  if(hood){c.beginPath();c.ellipse(0,sh-10,50,20,0,0,7);c.fillStyle='rgba(0,0,0,.16)';c.fill();G.line([[-14,sh+6],[-15,sh+42]],'#fff',4);G.line([[14,sh+6],[15,sh+36]],'#fff',4);c.beginPath();c.roundRect(-38,-232,76,38,14);c.fillStyle='rgba(0,0,0,.12)';c.fill()}
  else if(girl){G.poly([[-24,sh-18],[24,sh-18],[0,sh+22]],'#fff')}
  G.rr(-15,sh-40,30,36,12,skin);c.fillStyle='rgba(0,0,0,.08)';c.fillRect(-15,sh-22,30,8);
  c.save();c.translate(0,sh-96);c.rotate(Math.sin(t*1.4+ph)*.035+mouth*.03*Math.sin(t*7)+(o.tilt||0));
  G.circ(-70,8,15,skin);G.circ(70,8,15,skin);
  c.beginPath();c.ellipse(0,0,72,76,0,0,7);c.fillStyle=skin;c.fill();
  c.fillStyle=hair;c.beginPath();
  if(girl){c.moveTo(-76,6);c.bezierCurveTo(-84,-100,84,-100,76,6);c.bezierCurveTo(60,-30,30,-44,-8,-46);c.bezierCurveTo(-40,-40,-62,-24,-76,6)}
  else{c.moveTo(-76,-4);c.bezierCurveTo(-92,-70,-50,-98,-20,-92);c.bezierCurveTo(-4,-112,40,-104,48,-86);c.bezierCurveTo(80,-78,86,-36,76,-4);c.bezierCurveTo(66,-26,58,-38,44,-42);c.bezierCurveTo(20,-28,-10,-30,-26,-44);c.bezierCurveTo(-46,-38,-66,-26,-76,-4)}c.fill();
  const bl=((t*.9+ph*1.7)%3.7)<.13?.1:1,ex=look*7;
  for(const s of [-1,1]){const X=s*27+ex;
   if(mood==='happy'&&!mouth){c.beginPath();c.arc(X,8,11,Math.PI,0);c.strokeStyle=C.ink;c.lineWidth=6;c.lineCap='round';c.stroke()}
   else{c.beginPath();c.ellipse(X,3,8.5,(mood==='wow'?14:11)*bl,0,0,7);c.fillStyle=C.ink;c.fill();if(bl===1)G.circ(X+3,-1,3,'#fff')}
   const by=-22-(mood==='wow'?9:0),k=mood==='sad'?-6*s:mood==='mad'?7*s:0;G.line([[X-12,by+ (s<0?-1:1)*k*s*1],[X+12,by-(s<0?-1:1)*k*s*1]],hair,6);
   if(girl)G.circ(X,3,22,null,'#1C2B45',5)}
  if(girl)G.line([[-5+ex,3],[5+ex,3]],C.ink,5);
  G.circ(-46,28,11,'rgba(239,75,75,.2)');G.circ(46,28,11,'rgba(239,75,75,.2)');
  const mx=ex*.8;if(mouth>.08){c.beginPath();c.ellipse(mx,38,13+mouth*4,3+mouth*15,0,0,7);c.fillStyle='#7A2230';c.fill();c.beginPath();c.ellipse(mx,38+mouth*8,8,mouth*6,0,0,7);c.fillStyle='#F2788A';c.fill()}
  else{c.beginPath();if(mood==='sad'||mood==='mad')c.arc(mx,50,15,Math.PI*1.15,Math.PI*1.85);else if(mood==='wow')c.ellipse(mx,40,8,10,0,0,7);else if(mood==='think'){c.moveTo(mx-12,40);c.lineTo(mx+12,37)}else c.arc(mx,26,18,Math.PI*.18,Math.PI*.82);c.strokeStyle='#7A2230';c.lineWidth=5;c.lineCap='round';c.stroke()}
  c.restore();
  if(!o.backArms){arm(-1,L);arm(1,R)}
  c.restore()};
 G.phone=(x,y,s,f,r=0,a=1)=>G.at(x,y,s,()=>{G.rr(-150,-270,300,560,44,'rgba(28,43,69,.15)');G.rr(-150,-285,300,570,44,C.ink);c.save();c.beginPath();c.roundRect(-134,-268,268,536,32);c.clip();c.fillStyle='#fff';c.fillRect(-134,-268,268,536);f();c.restore();G.rr(-36,-258,72,16,8,C.ink)},r,a);
 return G}
module.exports={mk,C,cl,lerp,io,out,back,createCanvas};
