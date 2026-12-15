(()=>{
const G='#00766b',O='#bb542b',I='#254844',M='#64807a',R='#d8e3dc',F='#fafbf7'
const seq=(n,f)=>Array.from({length:n},(_,i)=>f(i)),fmt=x=>x.toFixed(2),pct=x=>(100*x).toFixed(1)+'%'
let art=''
function line(x,y,u,v,c=R,w=1,d=''){art+=`<path d="M${x} ${y}L${u} ${v}" fill="none" stroke="${c}" stroke-width="${w}" stroke-dasharray="${d}"/>`}
function dot(x,y,r,c){art+=`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`}
function txt(x,y,s,c=I,a='middle',z=17){art+=`<text x="${x}" y="${y}" font-size="${z}" fill="${c}" text-anchor="${a}">${s}</text>`}
function curve(n,x,y,c,w=3){art+=`<polyline points="${seq(n,i=>x(i)+','+y(i)).join(' ')}" stroke="${c}" stroke-width="${w}" stroke-linejoin="round" fill="none"/>`}
function bars(a,b,x,y,max,f=fmt){
 ;[[a,x,G],[b,y,O]].forEach(([s,v,c],i)=>{let h=83+i*100;txt(36,h,s,c,'start',20);txt(564,h,f(v),c,'end',22);line(36,h+25,564,h+25,R,12);line(36,h+25,36+528*v/max,h+25,c,12)})
}
const labs=[
['7_2','观测能把预测拉回多少？','先验标准差 a',.2,2,.1,1,'观测标准差 b',.2,2,.1,.5,(a,b)=>{
 let k=a*a/(a*a+b*b),m=3*k,s=a*b/Math.hypot(a,b)
 line(35,220,565,220);seq(9,i=>{let x=60+60*i;txt(x,246,i-3,M);line(x,51,x,220,R,1,'3 6')})
 ;[[0,a,O,'先验'],[3,b,M,'似然'],[m,s,G,'后验']].forEach(([u,v,c,l],j)=>{txt(115+185*j,31,l,c);curve(521,i=>40+i,i=>220-151*Math.exp(-.5*((i-200)/60-u)**2/v**2),c)})
 line(240+m*60,68,240+m*60,220,G,1,'4 4')
 return ['后验均值',fmt(m),'先验均值为 0，观测值为 3。两者噪声独立、服从高斯分布。观测权重为 a²/(a²+b²) = '+pct(k)+'，后验标准差为 '+fmt(s)+'。三条曲线按各自峰值归一化。','把两个标准差同时加倍，比较峰的位置和宽度。这里用标量高斯更新演示先验与后验的区别。']
}],
['8_5','背景会改变目标排序吗？','背景权重',0,3,.1,1,'候选 A 的位置误差',0,1,.05,.2,(w,e)=>{
 let a=e*e+w*.64,b=.64+w*.01
 bars('A   ·   背景差 0.8','B   ·   背景差 0.1',a,b,3)
 return ['距离更小者',Math.abs(a-b)<1e-8?'平局':a<b?'A':'B','距离 = 位置误差² + 权重 × 背景差²。B 的位置误差固定为 0.8。','保持 A 的位置误差为 0.2，逐渐提高背景权重。表征距离最小的候选是否离目标最近？']
}],
['9_2','等待多久还值得？','折扣因子 γ',0,1,.01,.9,'等待步数 n',1,12,1,5,(g,n)=>{
 let v=10*g**n
 txt(38,32,'延迟获得 10',G,'start');txt(562,32,'立即获得 5',O,'end')
 line(48,141,552,141,O,2,'6 4');curve(13,i=>48+42*i,i=>220-158*g**i,G)
 seq(13,i=>{txt(48+42*i,246,i,M);dot(48+42*i,220-158*g**i,i==n?7:3,G)})
 return ['延迟回报现值',fmt(v),'延迟 n 步的现值为 10γⁿ。当前'+(Math.abs(v-5)<1e-8?'两者等值':v>5?'等待更划算':'立即领取更划算')+'。横轴是等待步数。','将步数固定在 5，找出让你改变选择的折扣因子。假设两个选项都只发放一次奖励。']
}],
['11_3','远期估值能影响现在吗？','混合系数 λ',0,1,.01,.8,'终点估值',0,10,.5,7,(l,v)=>{
 let r=[1,0,2,0,1],b=[4,3,6,2,v],u=v
 for(let i=4;i>=0;i--)u=r[i]+.9*((1-l)*b[i]+l*u)
 txt(32,34,'各步回报的混合权重',I,'start')
 seq(5,i=>{let w=l**i*(i==4?1:1-l),x=86+i*107;line(x,205,x,205-125*w,i==4?O:G,38);txt(x,190-125*w,pct(w));txt(x,237,i+1+' 步',M)})
 return ['λ 回报',fmt(u),'奖励依次为 1、0、2、0、1，后继状态估值为 4、3、6、2、'+v+'。折扣为 0.9。末项保留全部剩余权重 λ⁴。','先将 λ 设为 0，再改变终点估值。随后试试 λ = 1。哪种设置对终点误差更敏感？']
}],
['12_2','何时探索冷门分支？','探索系数 c',0,4,.05,1,'B 的先验概率',0,1,.01,.3,(c,p)=>{
 let a=.7+c*(1-p)*Math.sqrt(20)/19,b=.4+c*p*Math.sqrt(20)/3
 bars('A   ·   已访问 18 次','B   ·   已访问 2 次',a,b,Math.max(1,a,b))
 return ['下一次选择',Math.abs(a-b)<1e-8?'平局':a>b?'A':'B','采用简化的 PUCT 分数 Q + cP√20/(1+N)。A、B 的 Q 为 0.7 和 0.4，先验概率之和为 1。','将 c 从 0 缓慢调大，观察何时探索奖励抵消价值差距。本图只计算一次分支选择。']
}],
['14_1','噪声怎样淹没信号？','信号功率占比 ᾱ',0,1,.01,.65,'噪声种子',1,99,1,18,(a,k)=>{
 let seed=k,rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)+.5)/4294967296
 let x=i=>Math.SQRT2*Math.sin(i*Math.PI/32),z=seq(129,i=>Math.sqrt(a)*x(i)+Math.sqrt(-2*(1-a)*Math.log(rand()))*Math.cos(2*Math.PI*rand()))
 txt(36,32,'原始信号',G,'start');txt(564,32,'加噪样本',O,'end');line(44,146,556,146)
 let h=98/Math.max(3,...z.map(Math.abs));curve(129,i=>44+4*i,i=>146-h*x(i),G);curve(129,i=>44+4*i,i=>146-h*z[i],O,1.8)
 return ['理论信噪比',a===1?'∞':fmt(a/(1-a)),'xₜ = √ᾱ x₀ + √(1−ᾱ) ε。原信号以完整周期计，平均功率为 1。ε 为标准高斯伪随机样本。','固定种子，把 ᾱ 从 1 降到 0。再切换种子，观察相同信噪比能否产生不同的波形。这里只演示前向加噪。']
}],
['15_4','动作编号能直接当方向吗？','左移编码为 0 的次数',0,50,1,6,'右移编码为 1 的次数',0,50,1,9,(a,b)=>{
 let p=(a+b)/100
 ;['编码 0','编码 1'].forEach((v,i)=>txt(247+170*i,39,v,M))
 ;[[a,50-a],[50-b,b]].forEach((r,i)=>{txt(93,108+92*i,i?'右移':'左移');r.forEach((v,j)=>{let x=166+j*170,y=60+i*92;art+=`<rect x="${x}" y="${y}" width="162" height="84" rx="6" fill="${G}" opacity="${.05+.94*v/50}"/>`;txt(x+81,y+50,v,v>26?'white':I,'middle',25)})})
 return ['最佳映射符合率',pct(Math.max(p,1-p)),'标定集包含左右各 50 次。按 0 左 1 右映射，符合率为 '+pct(p)+'，交换编码后为 '+pct(1-p)+'。','让两行计数完全相同。只凭编码还能区分方向吗？在同一批数据上挑选映射并打分，不能代替独立测试。']
}],
['17_1','两台传感器差了多远？','速度（m/s）',0,5,.1,2,'时间差（ms）',0,800,10,400,(v,t)=>{
 let e=v*t/1000,x=532-108*e
 seq(5,i=>{line(100+i*108,44,100+i*108,204);txt(100+i*108,235,i+' m',M)})
 ;[[532,76,G,'当前'],[x,172,O,'视觉']].forEach(([u,y,c,l])=>{txt(48,y+6,l,c);line(100,y,532,y,R,2);dot(u,y,10,c);line(u,y,u,124,c,1,'4 3')})
 line(x,124,532,124,I,2)
 return ['位置偏差',fmt(e)+' m','当前时刻物体位于 4 m。视觉帧记录的是更早的位置，匀速条件下偏差等于速度乘以时间差（秒）。','把速度加倍，再把时间差减半。哪两组设置产生相同的空间误差？']
}],
['18_4','另一辆车会响应吗？','前车减速度（m/s²）',0,3,.1,2,'后车反应延迟（秒）',0,2,.1,1,(a,t)=>{
 const gap=(x,res)=>12-a*x*x/2+(res?a*Math.max(0,x-t)**2/2:0)
 txt(40,32,'后车响应',G,'start');txt(560,32,'固定回放',O,'end')
 ;[0,6,12].forEach(y=>{line(62,168-y*8,548,168-y*8,R,1);txt(34,174-y*8,y,M)})
 ;[false,true].forEach(r=>curve(121,i=>62+4.05*i,i=>168-gap(i/30,r)*8,r?G:O))
 seq(5,i=>txt(62+121.5*i,246,i+' s',M))
 return ['响应后末端间距',fmt(gap(4,true))+' m','两车初速均为 14 m/s，间距 12 m。前车立即减速，后车延迟后采用相同减速度。固定回放保持原速，末端间距为 '+fmt(gap(4,false))+' m。','纵轴为有符号间距（米）。负值表示轨迹已经交叉，计算未模拟碰撞。试着找出两条曲线给出不同判断的情形。']
}],
['19_2','多抽几次，模型就变好了吗？','单次命中率（%）',0,100,1,10,'抽样次数 K',1,32,1,10,(p,k)=>{
 let q=i=>1-(1-p/100)**i,X=i=>47+(i-1)*16,Y=v=>209-v*145
 txt(40,32,'至少一次命中',G,'start');txt(560,32,'单次命中',O,'end')
 ;[0,.5,1].forEach(v=>{line(47,Y(v),543,Y(v));txt(42,Y(v)+5,100*v+'%',M,'end',14)})
 line(47,Y(p/100),543,Y(p/100),O,2,'5 4');curve(32,i=>X(i+1),i=>Y(q(i+1)),G)
 ;[1,8,16,24,32].forEach(i=>txt(X(i),239,i,M));dot(X(k),Y(q(k)),7,G)
 return ['至少一次命中',pct(q(k)),'假设每次抽样独立且命中率相同。至少一次命中的概率为 1−(1−p)ᴷ。横轴为抽样次数。','保持单次命中率为 10%，比较 K = 1 和 K = 20。若只能执行一条轨迹，还需要什么信息来挑选它？']
}]]
const menu=labs.map(([id,t])=>`<option value="lab${id}">${id.replace('_','.')}　${t}</option>`).join('')
labs.forEach(([id,title,...params],i)=>{
 const calc=params.pop(),key='lab'+id,sec=document.getElementById('s'+id)
 const page=document.createElement('article')
 page.id=key;page.className='studio';page.hidden=true
 const anchor=document.createElement('a')
 anchor.className='entry';anchor.href='#'+key;anchor.textContent='实验室　/　'+title+'　↗'
 sec.after(anchor)
 page.innerHTML=`<div class="switch"><a href="#s${id}">← 返回 ${id.replace('_','.')}</a><select aria-label="切换实验">${menu}</select></div>
 <div class="kicker">交互实验　 /　 ${String(i+1).padStart(2,'0')}　—　10</div><h1>${title}</h1>
 <div class="plate"><svg role="img" aria-label="${title}" viewBox="0 0 600 262"></svg>
 <div class="metric" aria-live="polite"></div></div>
 <div class="sliders">${[0,5].map(j=>`<label><output></output>${params[j]}<input type="range" min="${params[j+1]}" max="${params[j+2]}" step="${params[j+3]}" value="${params[j+4]}"></label>`).join('')}</div>
 <div class="explain"></div><div class="row"><b>试一试</b><span><button class="play">播放变化</button>　<button class="reset">恢复初值</button></span></div><div class="task"></div>
 ${id=='17_1'?'<details><summary>短片　时间差如何变成距离　·　00:18</summary><video controls playsinline preload="none" aria-label="匀速运动的传感器同步演示，字幕版无声" src="data:video/mp4;base64,__FILM__"></video></details>':''}
 <div class="switch"><a href="#s${id}">回到正文</a><a href="#lab${labs[(i+1)%labs.length][0]}">${i===9?'首个':'下一个'}实验 →</a></div>`
 document.querySelector('main').append(page)
 const get=s=>page.querySelector(s),inputs=[...page.querySelectorAll('input')]
 get('select').value=key;get('select').onchange=e=>{location.hash=e.target.value;e.target.value=key}
 function update(){
  art=''
  let [label,value,desc,task]=calc(...inputs.map(el=>{el.parentElement.querySelector('output').value=el.value;return +el.value}))
  get('svg').innerHTML=art
  get('.metric').innerHTML=label+'<strong>'+value+'</strong>'
  get('.explain').textContent=desc;get('.task').textContent=task
 }
 const play=get('.play'),index=['9_2','17_1','18_4','19_2'].includes(id)?1:0,slider=inputs[index]
 play.textContent='播放'+params[index*5].split('（')[0]
 const initial=play.textContent
 let frame=0
 function stop(){cancelAnimationFrame(frame);frame=0;play.textContent=initial}
 play.onclick=()=>{
  if(frame){stop();return}
  play.textContent='暂停'
  const start=performance.now()
  function tick(now){
   if(page.hidden){stop();return}
   let t=Math.min(1,Math.max(0,(now-start)/6500))
   if(id==='14_1')t=1-t
   slider.value=+slider.min+t*(slider.max-slider.min)
   update()
   if(now-start<6500)frame=requestAnimationFrame(tick);else stop()
  }
  frame=requestAnimationFrame(tick)
 }
 inputs.forEach(el=>el.oninput=()=>{stop();update()})
 get('.reset').onclick=()=>{stop();inputs.forEach(el=>el.value=el.defaultValue);update()}
 update()
})
})()
