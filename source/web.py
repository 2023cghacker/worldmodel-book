from pathlib import Path
from html import escape as esc
import json,base64
from course import course
p=Path(__file__).parent
dest=p.parent
def rd(f):return (p/f).read_text('utf-8-sig')
data=json.loads(rd('master.json'))
for row in data:
 if row['t']=='start' and row['id'].startswith('ch'):
  row['id']='notes'+row['id'][2:]
 if row['url'].startswith('#ch'):
  row['url']='#notes'+row['url'][3:]
parts=['观测、动作与预测','状态估计与表征学习','模型驱动的序列决策','视频生成与空间建模','应用、评价与研究复现']
labs={
's9_3':('维修成本与策略切换','维修费用',1,3.5,.01,2),
's14_2':('反向分布中的两个高斯分量','干净信号为正的后验概率（%）',0,100,1,50),
's18_4':('同一反馈增益下的库存轨迹','反馈增益',0,1.1,.05,1),
's4_1_extra':('到过乙与当前在乙','移动步数',0,16,1,6),
's6_2':('证据下界与推断误差','首拍在甲的近似概率（%）',0,100,1,75),
's3_4':('可靠性图与分箱误差','第三组一百次试验中走高的次数',0,100,1,56),
's1_1':('相同高度下的两条轨迹','预测时间（秒）',0,.4,.01,.4),
's2_3':('分层权重与组间均值反转','标准化后上升者占比（%）',0,100,1,50),
's4_1':('四帧序列的十六条可能路径','方向保持概率（%）',0,100,1,80),
's5_3':('第二次观测对前一时刻的修正','第二拍乙亮红灯的概率（%）',0,100,1,20),
's10_2':('两步最优控制的状态轨迹','终端权重',0,5,.1,1),
's13_5':('自回归序列的可见位置与目标','查询位置（从零起）',0,6,1,2),
's16_1':('相机横移与两条视线的分离','相机右移（厘米）',0,80,1,10),
's20_2':('重力项消融与累计高度误差','滚动步数',1,10,1,5)}
def lab(id):
 if id=='s4_2':
  movie=base64.b64encode((p/'rollout.mp4').read_bytes()).decode()
  return f'<section class="media"><h3>滚动预测与逐步校正</h3><figure><video controls playsinline preload="metadata" aria-label="位置偏差随步数累积的中文字幕短片" src="data:video/mp4;base64,{movie}"></video><figcaption>短片将每步的位移偏差从正文中的 0.05 m 放大到 0.1 m，以便观察两条轨迹的间距。</figcaption></figure></section>'
 if id not in labs:return ''
 title,x,mi,ma,step,val=labs[id]
 return f'<section class="media" data-lab="{id}"><h3>{title}</h3><figure><svg viewBox="0 0 660 320" role="img" aria-label="{title}"></svg><div class="labctrl"><label for="v{id}">{x}</label><input id="v{id}" type="range" min="{mi}" max="{ma}" value="{val}" step="{step}"><output for="v{id}"></output><button>复位</button></div><figcaption aria-live="polite"></figcaption></figure></section>'
starts=[i for i,b in enumerate(data) if b['t']=='start']+[len(data)]
toc,body,chapters=course(lab)
toc+='<h3>配套讲义 · 推导、算例与习题</h3>'
md=['# 世界模型原理与方法',*chapters,'# 配套讲义 · 推导、算例与习题']
for j,(a,b) in enumerate(zip(starts,starts[1:])):
 h=data[a];id=h['id'];s=h['s'];rows=data[a+1:b]
 if 1<=j<=20:
  g=(j-1)//4;label=f'第{["一","二","三","四","五"][g]}篇　{parts[g]}　 /　 第 {j} 章'
  if (j-1)%4==0:toc+=f'<h3>第{["一","二","三","四","五"][g]}篇　{parts[g]}</h3>';md+=['## '+parts[g]]
  name=f'第 {j} 章　{s}'
 else:label='世界模型原理与方法';name=s
 mode=j in range(1,22)
 if mode:toc+=f'<details data-chapter="{id}"><summary><a href="#{id}">{name}</a></summary>'
 else:toc+=f'<a href="#{id}">{name}</a>'
 body+=f'<article id="{id}"><div class="eyebrow">配套讲义　/　{label}</div><h1>{s}</h1>'
 if 1<=j<=20:body+=f'<a class="back" href="#ch{j}">← 回到第 {j} 章模型课</a>'
 md+=['## '+name]
 for r in rows:
  t=r['t'];z=r['id'];s=r['s'];e=esc(s);url=r['url']
  if t in ('sec','asec'):toc+=f'<a href="#{z}">{s}</a>'
  if t in ('prob','ans'):url='#'+('a' if t=='prob' else 'q')+z[1:]
  if url:e='<a href="'+esc(url)+'"'+(' target="_blank" rel="noreferrer"' if url.startswith('https') else '')+'>'+e+'</a>'
  tag={'sec':'h2','asec':'h2','sub':'h3','example':'h3','ref':'h3','eq':'div','calc':'div','table':'table'}.get(t,'p')
  if t=='table':e=''.join('<tr>'+''.join(f'<{a}>{esc(c)}</{a}>' for c in row.split('|'))+'</tr>' for k,row in enumerate(s.splitlines()) for a in ['th' if k==0 else 'td'])
  att=f' id="{z}"' if z else ''
  e=e.replace('⏎','<br>')
  body+=f'<{tag}{att} class="{t}">{e}</{tag}>'
  if z=='s20_2':body+=lab(z)
  if t=='table':z1=['| '+row.replace('|',' | ')+' |' for row in s.splitlines()];z1.insert(1,'|'+'---|'*(z1[0].count('|')-1));md+=['\n'.join(z1)]
  else:md+=[{'h2':'### ','h3':'#### ','div':'> '}.get(tag,'')+(f'[{s}]({url})' if url.startswith('http') else s.replace('⏎','  \n> '))]
 if mode:toc+='</details>'
 def link(h):return '<a href="#'+h['id']+'">'+h['s']+'</a>'
 body+='<footer>'+(link(data[starts[j-1]]) if j else '<a href="#ch20">← 第 20 章</a>')+(link(data[b]) if b<len(data) else '')+'</footer></article>'
src='''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>世界模型原理与方法</title><style>'''+rd('skin.css')+'''</style></head><body><header><div class="bar"><a class="brand" href="#ch1">世界模型原理与方法</a><div class="tools"><button id="toc">全书目录</button><a href="#references">文献</a><button id="font" aria-label="调整字号">Aa</button></div></div></header><dialog aria-label="全书目录"><div class="paneltop"><b>全书目录</b><button id="close">关闭 ×</button></div><nav>'''+toc+'</nav></dialog><main class="reader">'+body+'</main><script>'+rd('lab.js')+'\n'+rd('reader.js')+'</script></body></html>'
src=src.replace('</style>',rd('course.css')+'</style>').replace('</script>', '\n'+rd('cart.js')+'</script>')
(dest/'index.html').write_text(src,'utf8')
(dest/'世界模型原理与方法.md').write_text('\n\n'.join(md),'utf8')
print('web',len(src),'interactive figures',src.count('data-lab='))

import subprocess,sys
subprocess.run([sys.executable,str(dest/'addon'/'install.py'),str(dest/'index.html')],check=True)
