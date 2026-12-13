const hue=['#196d62','#a34b25','#465e88'],fg='#193535',mid='#c8d7d2';
const round=(x,n=3)=>Number(x.toFixed(n)).toString();
function lab(id,v){
let s='',caption='',col=hue[0],alt=hue[1],blue=hue[2];
const line=(x,y,a,b,c=mid,w=1.3,dash='')=>s+='<line x1="'+x+'" y1="'+y+'" x2="'+a+'" y2="'+b+'" stroke="'+c+'" stroke-width="'+w+'" stroke-dasharray="'+dash+'"/>',
text=(x,y,t,c=fg,size=17,anchor='middle')=>s+='<text text-anchor="'+anchor+'" x="'+x+'" y="'+y+'" fill="'+c+'" font-size="'+size+'">'+t+'</text>',
dot=(x,y,r,c)=>s+='<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'"/>',
box=(x,y,w,h,c)=>s+='<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="3" fill="'+c+'"/>',
trace=(n,fn,c)=>s+='<polyline fill="none" stroke="'+c+'" stroke-width="3.1" points="'+Array.from({length:n+1},(_,j)=>fn(j/n).join(',')).join(' ')+'"/>';
if(id==='s9_3'){
 const X=c=>50+158*(c-1),Y=a=>156-92*a,F=c=>25/11-c;
 for(const k of [-1,0,1]){line(50,Y(k),445,Y(k),k===0?fg:mid);text(29,Y(k)+6,k)}
 for(let j=1;j<=3.5;j+=.5)text(X(j),285,j);
 text(118,28,'一次改进的净收益');text(250,311,'维修费用');
 line(X(25/11),36,X(25/11),266,blue,1.6,'5 5');
 line(X(1),Y(F(1)),X(3.5),Y(F(3.5)),col,3);
 dot(X(v),Y(F(v)),7,alt);text(548,76,'临界费用',blue,18);text(548,110,'25 / 11',blue,23);
 text(548,174,'净收益',fg,18);text(548,212,F(v).toFixed(4),alt,24);
 caption='以从不维修为基准，先维修一次再沿用原策略的净收益为 '+F(v).toFixed(4)+'。'+(F(v)>0?'维修能够改进策略。':'继续运行已达到最优。')
}
if(id==='s14_2'){
 const p=v/100,w=.2/.52,m=Math.sqrt(.75)*.36*.4/.52,S=.09/.52,mean=m+(2*p-1)*w;
 const X=x=>55+156*(x+1.5),Y=y=>266-221*y,f=(x,u)=>Math.exp(-.5*(x-u)**2/S)/Math.sqrt(2*Math.PI*S);
 for(let i=0;i<=4;i++){let y=i/4;line(55,Y(y),523,Y(y));text(29,Y(y)+5,y,fg,15)}
 for(let x=-1.5;x<=1.5;x+=.5)text(X(x),290,x);
 text(85,23,'概率密度');text(280,312,'上一噪声等级的取值');
 const a=x=>p*f(x,m+w),b=x=>(1-p)*f(x,m-w);
 for(let [fn,c] of [[a,alt],[b,blue],[x=>a(x)+b(x),col]])trace(150,t=>[X(t*3-1.5),Y(fn(t*3-1.5))],c);
 line(X(mean),37,X(mean),266,fg,1.5,'4 4');
 for(let [i,t,c] of [[0,'正分量',alt],[1,'负分量',blue],[2,'混合密度',col],[3,'均值',fg]])text(591,81+42*i,t,c,19);
 caption='均值为 '+mean.toFixed(4)+'，总方差为 '+(S+4*p*(1-p)*w*w).toFixed(4)+'。虚线标出均值。两个分量按后验概率加权后相加。'
}
if(id==='s18_4'){
 let X=i=>52+45*i,Y=x=>156-14*x;
 for(let i=-8;i<=8;i+=4){line(52,Y(i),502,Y(i),i===0?fg:mid);text(28,Y(i)+5,20+i)}
 for(let k=0;k<=10;k++)text(X(k),292,k);
 text(80,22,'库存 / 件');text(488,314,'时刻');
 const a=[4],d=[4];for(let i=0;i<10;i++){a.push(a[i]*(1-v));d.push(d[i]-v*(i?d[i-1]:4))}
 for(let [series,c] of [[d,alt],[a,col]]){
 trace(10,t=>[X(t*10),Y(series[Math.round(t*10)])],c);
 series.forEach((y,i)=>dot(X(i),Y(y),4,c))}
 text(575,93,'即时反馈',col,18);text(575,123,(20+a[10]).toFixed(2),col,22);
 text(575,190,'延迟一拍',alt,18);text(575,220,(20+d[10]).toFixed(2),alt,22);
 caption='第十拍即时反馈库存为 '+(20+a[10]).toFixed(2)+'，延迟反馈为 '+(20+d[10]).toFixed(2)+'。'+(v===0?'补货量固定。':v<1?'两种系统都渐近收敛。':v===1?'延迟反馈出现六拍周期。':'延迟系统的线性递推出现振幅增长。')
}
if(id==='s3_4'){
 const X=x=>65+240*x,Y=y=>272-240*y;
 for(let i=0;i<=5;i++){let k=i/5;line(X(k),32,X(k),272);line(65,Y(k),305,Y(k));text(X(k),294,k);text(40,Y(k)+5,k)}
 line(65,272,305,32,blue,2,'5 4');text(90,21,'实际频率');text(260,316,'预报概率');
 for(let [q,r] of [[.2,.21],[.5,.48],[.7,v/100]]){line(X(q),Y(q),X(q),Y(r),alt,4);dot(X(q),Y(r),6,col)}
 let gap=v-70,e=(3+Math.abs(gap))/300,f=Math.abs(v-71)/300;
 text(477,57,'第三组预报 0.70',blue,21);text(477,101,'实际频率 '+(v/100).toFixed(2),col,22);
 text(477,143,'偏差 '+(gap>0?'+':'')+gap+' 个百分点',alt,19);
 line(352,168,602,168);text(477,208,'分三组　'+e.toFixed(4),fg,21);text(477,249,'合成一组　'+f.toFixed(4),fg,21);
 caption='蓝色虚线表示完全校准。第三组'+(gap===0?'与预报吻合':gap>0?'的实际频率高于预报':'的实际频率低于预报')+'。三组加权绝对误差为 '+e.toFixed(4)+'，合并后为 '+f.toFixed(4)+'。'
}
if(id==='s4_1_extra'){
 const X=k=>55+26*k,Y=p=>266-216*p,A=k=>1-.8**k,B=k=>.4*(1-.5**k);
 for(let i=0;i<=5;i++){let p=i/5;line(55,Y(p),471,Y(p));text(30,Y(p)+5,p)}
 for(let k=0;k<=16;k+=2)text(X(k),289,k);
 text(262,313,'移动步数');text(57,27,'概率');
 line(X(v),50,X(v),266,blue,1.7,'4 4');
 for(let [f,c,t,y] of [[A,col,'到过乙',81],[B,alt,'当前在乙',180]]){
 trace(16,u=>[X(16*u),Y(f(16*u))],c);
 for(let k=0;k<=16;k++)dot(X(k),Y(f(k)),k===v?6:3,c);
 text(562,y,t,c,20);text(562,y+32,f(v).toFixed(4),c,21)}
 caption='第 '+v+' 拍，两种概率相差 '+(A(v)-B(v)).toFixed(4)+'。这部分路径曾到过乙，此刻已回到甲。'
}
if(id==='s6_2'){
 const u=v/100,r=.2736/.3228,E=Math.log(.3228),part=(a,b)=>a?a*Math.log(b/a):0,F=z=>part(z,.2736)+part(1-z,.0492),X=t=>67+t*383,Y=y=>275+(y+3.1)*(-110);
 for(let k of [-3,-2.5,-2,-1.5,-1]){line(67,Y(k),450,Y(k));text(37,Y(k)+6,k)}
 for(let i=0;i<=5;i++)text(X(i/5),297,i/5);
 text(104,25,'对数值 / 纳特');text(465,297,'u');
 line(67,Y(E),450,Y(E),blue,2,'6 4');trace(200,z=>[X(z),Y(F(z))],col);
 dot(X(r),Y(E),5,blue);line(X(u),Y(E),X(u),Y(F(u)),alt,3);dot(X(u),Y(F(u)),6,alt);
 for(let [t,n,y,c] of [['对数证据',E,50,blue],['证据下界',F(u),137,col],['差值',E-F(u),224,alt]]){text(558,y,t,c,19);text(558,y+31,n.toFixed(5),c,21)}
 caption='取 u = '+u.toFixed(2)+'，下界比对数证据低 '+(E-F(u)).toFixed(5)+' 纳特。蓝点处 u 约为 0.8476，差值为零。'
}
if(id==='s1_1'){
 const X=t=>66+t*1090,Y=h=>272-32*h;
 for(let k=0;k<=7;k++){line(64,Y(k),530,Y(k));text(48,Y(k)+5,k)}
 text(22,24,'m');text(605,294,'时间 / s');for(let i=0;i<5;i++)text(X(i/10),294,i/10);
 for(const sign of [1,-1]){let h=t=>5+sign*6*t-5*t*t,c=sign===1?col:alt;
 trace(90,q=>[X(v*q),Y(h(v*q))],c);dot(X(v),Y(h(v)),6,c);text(613,sign===1?73:218,(sign===1?'上行 ':'下行 ')+round(h(v))+' m',c,17)}
 caption='两球的高度差为 '+round(12*v)+' m。重力给两条路径带来的高度变化相同。'
}
if(id==='s2_3'){
 const p=v/100;
 function row(y,t,m,w){text(18,y,t,fg,17,'start');box(162,y-16,w*345,23,col);box(162+w*345,y-16,345*(1-w),23,alt);text(530,y,round(m,2)+' m',fg,17,'start')}
 text(162,32,'上升样本',col,18,'start');text(330,32,'下降样本',alt,18,'start');
 row(75,'记录 · 不推',5.64,.8);row(115,'记录 · 上推',4.36,.2);line(15,144,640,144);
 row(187,'标准化 · 不推',1.8+4.8*p,p);row(227,'标准化 · 上推',3.4+4.8*p,p);
 text(330,286,'组间差随权重统一，从 −1.28 m 变为 +1.60 m',col,19);
 caption='色带长度表示样本构成。两组都采用 '+v+'% 的上升比例时，高度均值分别为 '+round(1.8+4.8*p)+' m 和 '+round(3.4+4.8*p)+' m。'
}
if(id==='s4_1'){
 const p=v/100;
 for(let k=0;k<16;k++){
 let bits=[3,2,1,0].map(j=>(k>>j)&1),prob=.5;
 let x=16+Math.floor(k/8)*337,y=48+(k%8)*32;
 for(let i=0;i<4;i++){let z=x+i*20,h=y-bits[i]*13;if(i){prob*=bits[i]===bits[i-1]?p:1-p;line(z-20,y-bits[i-1]*13,z,h,blue,2)}dot(z,h,3.7,bits[i]?col:alt)}
 box(x+83,y-13,prob*300,13,k===0||k===15?alt:col);text(x+309,y,round(100*prob,2)+'%',fg,15,'end')}
 text(330,20,'四帧方向序列及其概率',fg,17);
 caption='每帧上行概率恒为 50%。四帧保持同向的概率为 '+round(100*p**3,2)+'%，出现变向的概率为 '+round(100*(1-p**3),2)+'%。'
}
if(id==='s5_3'){
 let p=v/100,a=.36*(.72+.2*p)+.12*(.27+.7*p),g=[.75,.36*(.72+.2*p)/a,.324*.9/a];
 ['首拍滤波','首拍平滑','次拍滤波'].forEach((t,i)=>{let y=65+80*i;text(15,y,t,fg,18,'start');box(135,y-24,400,32,'#e0eae5');box(135,y-24,g[i]*400,32,hue[i]);text(634,y,round(g[i]*100,2)+'%',hue[i],18,'end')});
 text(330,289,'估计在甲走廊的概率',fg,18);caption='只改变第二拍乙走廊的红灯概率。首拍滤波只用第一次读数，因此始终为 75%。两次都亮红灯的概率为 '+round(a,4)+'。'
}
if(id==='s10_2'){
 let q=v,k1=q/(1+q),P=1+k1,k0=P/(1+P),x1=5*(1-k0),x2=x1*(1-k1),h=[5,x1,x2];
 for(let i=0;i<=5;i++){line(73,255-40*i,610,255-40*i);text(48,261-40*i,i)}
 h.forEach((x,i)=>{let a=110+222*i,y=255-40*x;if(i)line(a-222,255-40*h[i-1],a,y,col,3);dot(a,y,6,col);text(a,y-14,round(x),col);text(a,285,['起点','第一步','第二步'][i])})
 caption='终端权重 q = '+round(q)+'。两次动作分别为 '+round(x1-5)+'、'+round(x2-x1)+'，总成本为 '+round(25+(x1-5)**2+x1*x1+(x2-x1)**2+q*x2*x2)+'。'
}
if(id==='s13_5'){
 const tags=['A₀','B₀','U₀','A₁','B₁','U₁','A₂','B₂'];
 tags.forEach((t,i)=>{text(179+48*i,27,t);text(137,58+30*i,t,fg,16,'end');
 for(let j=0;j<8;j++)box(157+48*j,39+30*i,43,25,j>i?'#e2e8e5':i===v?col:'#a4c5bd')});
 text(28,158,'输入',fg,17,'start');text(330,302,'高亮行用于预测 '+tags[v+1],col,18);
 caption=tags[v]+' 可以读到 '+tags.slice(0,v+1).join('、')+'。'+([1,4].includes(v)?'目标是已知动作，此项不计入视觉损失。':v===0?'本例第一帧只作上下文。':'目标为视觉码，计入训练损失。')
}
if(id==='s16_1'){
 const d=v/100;
 line(35,215,625,215,mid,2);text(30,205,'像面',fg,16,'start');
 for(let z of [5,10]){let a=300+z*19,y=275-z*23,c=z===5?col:alt;dot(a,y,6,c);text(a+12,y-7,'Z = '+z+' m',c,17,'start');
 for(let base of [0,d]){let x=300+base*95;line(x,275,a,y,c,base?2.4:1.35,base?'':'5 4');dot(x+60*(a-x)/(275-y),215,4,c)}
 let u=600*(.2-d/z);text(25,z===5?77:117,'u = '+round(u,1)+' px',c,18,'start')}
 dot(300,275,5,fg);dot(300+d*95,275,5,alt);text(326,304,'相机基线 '+round(d,2)+' m',fg,16);
 caption='两点的原始横坐标同为 120 px。相机向右移动后，近点比远点多左移 '+round(60*d)+' px。图中光线按俯视方向绘制。'
}
if(id==='s20_2'){
 let X=k=>55+54*k,Y=h=>263-(h-8)*8.4;
 for(let k=10;k<=35;k+=5){text(34,Y(k)+6,k);line(55,Y(k),595,Y(k))}
 for(let k=0;k<=10;k++)text(X(k),286,k);
 let r=k=>30-.2*k*k,b=k=>30+.2*k;
 for(let [fn,c] of [[r,col],[b,alt]]){trace(v,u=>[X(v*u),Y(fn(v*u))],c);dot(X(v),Y(fn(v)),6,c)}
 line(X(v),Y(b(v)),X(v),Y(r(v)),fg,1.5,'5 4');text(92,23,'含重力',col);text(250,23,'匀速外推',alt);text(547,308,'预测步数');
 caption='第 '+v+' 步的真实高度为 '+round(r(v))+' m，匀速外推为 '+round(b(v))+' m，累计高估 '+round(b(v)-r(v))+' m。'
}
return {s,caption}
}
function connectLab(box){
 const slider=box.querySelector('input'),read=()=>{const out=lab(box.dataset.lab,+slider.value);box.querySelector('svg').innerHTML=out.s;box.querySelector('figcaption').textContent=out.caption;box.querySelector('output').value=slider.value};
 slider.oninput=read;box.querySelector('button').onclick=()=>{slider.value=slider.defaultValue;read()};read();
}
