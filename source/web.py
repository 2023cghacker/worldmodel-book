from pathlib import Path
import base64
from course import course
p=Path(__file__).parent
dest=p.parent
def rd(f):return (p/f).read_text('utf-8-sig')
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
 if id not in labs: raise ValueError(id)
 title,x,mi,ma,step,val=labs[id]
 return f'<section class="media" id="graph-{id}" data-lab="{id}"><h3>{title}</h3><figure><svg viewBox="0 0 660 320" role="img" aria-label="{title}"></svg><div class="labctrl"><label for="v{id}">{x}</label><input id="v{id}" type="range" min="{mi}" max="{ma}" value="{val}" step="{step}"><output for="v{id}"></output><button>复位</button></div><figcaption aria-live="polite"></figcaption></figure></section>'
toc,body,chapters=course(lab)
md=['# 世界模型原理与方法',*chapters]
src='''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>世界模型原理与方法</title><style>'''+rd('skin.css')+'''</style></head><body><header><div class="bar"><a class="brand" href="#ch1">世界模型原理与方法</a><div class="tools"><button id="toc">全书目录</button><a href="#refs1" id="chapter-sources">本章文献</a><button id="font" aria-label="调整字号">Aa</button></div></div></header><dialog aria-label="全书目录"><div class="paneltop"><b>全书目录</b><button id="close">关闭 ×</button></div><nav>'''+toc+'</nav></dialog><main class="reader">'+body+'</main><script>'+rd('lab.js')+'\n'+rd('reader.js')+'</script></body></html>'
src=src.replace('</style>',rd('course.css')+'</style>').replace('</script>', '\n'+rd('cart.js')+'</script>')
(dest/'index.html').write_text(src,'utf8')
(dest/'世界模型原理与方法.md').write_text('\n\n'.join(md),'utf8')
print('web',len(src),'interactive figures',src.count('data-lab='))

import subprocess,sys
subprocess.run([sys.executable,str(dest/'addon'/'install.py'),str(dest/'index.html')],check=True)
