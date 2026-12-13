from press import *
exec((p/'draw.py').read_text('utf-8-sig'))
offset=7
target=dest/'世界模型原理与方法.pdf'
D=Canvas(str(target),pagesize=A5,pageCompression=1)
D.setTitle('世界模型原理与方法');D.setAuthor('世界预演室');D.setSubject('状态估计、表征学习与模型驱动的决策')
import press;press.D=D
toc={r['id']:r['s'] for r in blocks if r['id']}
positions={}
def goto(x,y,w,h,id):
 D.linkRect('',id,(x,H-y-h,x+w,H-y),relative=0,thickness=0)
def nav(id,label,y,sz=11,x=L,col=green,f='U',num=True):
 tx(x,y,label,sz,col,f,limit=R-x-34)
 if num:tx(R,y,str(lo[id]+offset),sz-1,col,'U','r')
 goto(x,y-sz-2,R-x,sz+5,id)
def rule(title,right):
 tx(L,32,title,8.25,slate,'U');tx(R,32,right,8.2,slate,'U','r');line(L,41,R,41)
D.bookmarkPage('cover');rect(0,0,W,H,'#0C292C');rect(0,0,7,H,'#6DCCB3')
tx(L,59,'世界预演室',11,'#B4DFD3','B');tx(R,59,'教 材 稿',10,'#B4DFD3','U','r')
line(L,76,R,76,'#47716C')
tx(L,207,'世界模型',43,paper,'B');tx(L,267,'原理与方法',43,paper,'B')
tx(L,324,'WORLD MODELS',14,'#9EE0CA','B');tx(L,345,'PRINCIPLES AND METHODS',10,'#A0C9BE')
tx(L,H-86,'状态估计、表征学习与序列决策',14,paper,'S');line(L,H-66,R,H-66,'#47716C')
tx(L,H-43,'五篇　/　二十章',9.5,'#BDDFD9');tx(R,H-43,'目录　→',10,'#BDDFD9','U','r');goto(R-80,H-65,80,40,'toc');D.showPage()
D.bookmarkPage('toc');D.addOutlineEntry('全书目录','toc',0);rule('世界模型原理与方法','目　录')
tx(L,79,'全书目录',21,ink,'B')
nav('preface','前言与阅读约定',109)
y=129
for i,title in enumerate(parts):
 key='part'+str(i)
 tx(L,y,'第'+'一二三四五'[i]+'篇    '+title,11.2,green,'B')
 goto(L,y-13,A,15,key)
 for j in range(4):
  n=i*4+j+1;y+=14.6
  nav('ch'+str(n),f'{n:02}    '+toc['ch'+str(n)],y,9.9,L+13,ink)
 y+=21
nav('answers','习题解答与讨论',y+2);nav('references','参考文献与学习资源',y+22)
tx(L,H-22,'选择篇名查看分节目录。习题与解答可以双向跳转。',8,slate);D.showPage()
for i,title in enumerate(parts):
 D.bookmarkPage('part'+str(i));rule('篇目    /    第'+'一二三四五'[i]+'篇','总目录　↗');goto(R-73,15,73,26,'toc')
 tx(L,80,title,19,ink,'B')
 items=[]
 for j in range(4):
  n=i*4+j+1
  items.append(('ch'+str(n),1))
  items.extend((k,0) for k in toc if k.startswith('s'+str(n)+'_'))
 s=(H-142-4*13)/len(items);y=92
 for id,big in items:
  y+=s
  if big:
   y+=13;line(L,y-16,R,y-16)
   nav(id,'第 '+id[2:]+' 章    '+toc[id],y,11.3,L,green,'B')
  else:nav(id,toc[id],y,10.25,L+13,ink,'U')
 D.showPage()
seen=set()
for i,(running,ch,arr) in enumerate(pg):
 pageNo=i+offset+1
 rule(parts[(ch-1)//4] if ch else '世界模型原理与方法',running)
 goto(L,11,A,31,'part'+str((ch-1)//4) if ch else 'toc')
 line(L,H-38,R,H-38)
 tx(L,H-22,'目录    /    CONTENTS',8,slate);goto(L,H-36,105,28,'toc')
 tx(R,H-22,str(pageNo),9.2,green,'B','r')
 if ch:
  tx(W/2,H-22,'第 '+str(ch)+' 章习题解答',8,slate,'U','c');goto(W/2-50,H-36,100,27,'ans'+str(ch))
 for kind,s,x,y,sz,col,f,w,id,url,align in arr:
  if id and id not in seen:
   D.bookmarkPage(id,fit='FitH',top=H-y+sz+14);seen.add(id);positions[id]=pageNo
   if id.startswith('ch') or id in ['preface','answers','references']:
    D.addOutlineEntry(running,id,0,closed=True)
   elif re.match('^s[0-9]|^ans[0-9]',id):D.addOutlineEntry(toc[id],id,1)
  if kind=='fig':plate(D,x,y,art[s][0])
  elif kind=='rect':rect(x,y,w,sz,col)
  elif kind=='bar':line(x,y,x+w,y,col,sz)
  else:
   tx(x,y,s,sz,col,f,align,w)
   if url:
    if url.startswith('#'):goto(x,y-sz-1,w,sz+4,url[1:])
    else:D.linkURL(url,(x,H-y-3,x+w,H-y+sz+1),relative=0,thickness=0)
 D.showPage()
assert set(toc)==seen,set(toc)-seen
D.save()
(p/'positions.json').write_text(json.dumps(positions),'utf8')
print('pdf',len(pg)+offset,'bytes',target.stat().st_size,'answers',positions['answers'],'ref',positions['references'])