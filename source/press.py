from pathlib import Path
import json,sys,re,functools,math,os
p=Path(__file__).parent
dest=p.parent
blocks=json.loads((p/'master.json').read_text('utf8'))
parts=['观测、动作与预测','状态估计与表征学习','模型驱动的序列决策','视频生成与空间建模','应用、评价与研究复现']
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from pypdf import PdfWriter,PdfReader
import json,math,re,itertools,functools,os
for f,n in zip('UBSCMT',('msyh.ttc','msyhbd.ttc','simsun.ttc','cambria.ttc','seguisym.ttf','arial.ttf')):
 pm.registerFont(TTFont(f,'C:/Windows/Fonts/'+n))

from reportlab.lib.pagesizes import A5
W,H=A5
L=46;R=W-L;A=R-L;top=54;bottom=H-50
ink='#12282B';green='#006B62';soft='#E9F4F0';slate='#485F5D';light='#CDDED9';paper='#FFFFFF'
@functools.lru_cache(None)
def font(c,f):
 for fn in f+'UCMSBT':
  if ord(c) in pm.getFont(fn).face.charWidths:return fn
 raise ValueError(c)
def groups(s,f):
 for fn,gg in itertools.groupby(s,key=lambda c:font(c,f)):yield fn,''.join(gg)
def width(s,z,f='U'):return sum(pm.stringWidth(t,fn,z) for fn,t in groups(s,f))
def tx(x,y,s,z=11,c=ink,f='U',align='l',limit=None):
 s=str(s);w=width(s,z,f)
 if limit and w>limit:z*=limit/w;w=limit
 if align=='r':x-=w
 if align=='c':x-=w/2
 D.setFillColor(HexColor(c))
 for fn,t in groups(s,f):
  D.setFont(fn,z);D.drawString(x,H-y,t);x+=pm.stringWidth(t,fn,z)
def line(x,y,a,b,c=light,t=.65):
 D.setStrokeColor(HexColor(c));D.setLineWidth(t);D.line(x,H-y,a,H-b)
def rect(x,y,w,h,c):
 D.setFillColor(HexColor(c));D.rect(x,H-y-h,w,h,fill=1,stroke=0)

@functools.lru_cache(None)
def met(s,z,f):return width(s,z,f)
def wrap(s,z,f,w):
 tokens=re.findall(r"[a-zA-Z0-9α-ωΑ-Ω₀-ₜ⁰¹²³⁴⁵⁶⁷⁸⁹.]+(?:[′’]|⁻¹)?|.",s)
 lines=[];cur='';length=0
 for tok in tokens:
  if not cur and tok==' ':continue
  tw=met(tok,z,f)
  if cur and length+tw>w and tok not in '，。！？）；、：”》」％%]】：…':
   tail=''
   while cur and cur[-1] in '（“《〔[「':tail=cur[-1]+tail;cur=cur[:-1]
   lines.append(cur.rstrip());cur=tail;length=met(tail,z,f)
  cur+=tok;length+=tw
 if cur.strip():lines.append(cur.strip())
 if len(lines)>1 and len(lines[-1])<3 and len(lines[-2])>8:
  a=lines[-2];k=len(a)-3
  while k>4 and (a[k] in '，。！？）；、：”》」' or a[k].isascii()):k-=1
  if k>4:lines[-2],lines[-1]=a[:k],a[k:]+lines[-1]
 return lines
art=json.loads((p/'fig.json').read_text('utf8'))
extended=[];current=''
for item in blocks:
 extended.append(item)
 if item['t']=='sec':current=item['id']
 if current in art and ((current=='s9_3' and '两个容易混用' in item['s']) or (current=='s14_2' and '额外方差为' in item['s']) or (current=='s18_4' and '第六拍结束' in item['s']) or (current=='s4_1' and '随着视域延长，第一项' in item['s']) or (current=='s6_2' and '首拍滤波与首拍平滑之间' in item['s']) or (current=='s3_4' and '选择分组方式' in item['s']) or (current=='s1_1' and item['t']=='p' and '相差 4.8' in item['s']) or (current in ['s13_5','s10_2'] and item['t']=='p' and ('代价直接' in item['s'] or '位置 U₀' in item['s'])) or (current in ['s16_1','s20_2','s5_3','s2_3'] and item['t']=='p' and any(z in item['s'] for z in ['反推出运动','近处物体比','0.848','第一步仅差','正好得到观察到的']))):
  extended.append(dict(t='fig',s=current,id='',url=''));current=''
blocks=extended
print('figures',[b['s'] for b in blocks if b['t']=='fig'])
def flow(fs,lead):
 pages=[];loc={};y=0;running='';ch=0
 def new():
  nonlocal y
  pages.append([running,ch,[]]);y=top
 def record(kind,s,xx,yy,sz=0,col=ink,f='U',w=A,ident='',url='',align='l'):
  pages[-1][2].append((kind,s,xx,yy,sz,col,f,w,ident,url,align))
 def fit(need):
  if y+need>bottom:new()
 def tag():
  if id:loc[id]=len(pages)
 for num,b in enumerate(blocks):
  t,s,id,url=[b[k] for k in ('t','s','id','url')]
  if t=='start':
   ch=int(id[2:]) if id.startswith('ch') else 0
   running=('第 '+str(ch)+' 章　' if ch else '')+s
   new();tag();lab=('第 '+str(ch)+' 章     /     '+parts[(ch-1)//4]) if ch else {'preface':'PREFACE','answers':'SOLUTIONS','references':'REFERENCES'}[id]
   record('txt',lab,L,67,10.4,green,'B',A,id)
   record('txt',s,L,104,21.5,ink,'B')
   record('bar','',L,125,1.4,green,'U',36)
   y=146;continue
  if t in ('sec','asec','sub','example','ref'):
   gap=13 if t in ('sec','asec') else 7
   z={'sec':14.8,'asec':13.5,'sub':12.25,'example':11.7,'ref':10.2}[t]
   lines=wrap(s,z,'B',A-2) if t=='ref' else [s]
   fit(gap+(z+5)*len(lines)+lead*2+11)
   if y!=top:y+=gap
   tag()
   if t in ('sec','asec'):
    record('bar','',L,y-4,.65,light,'U',A)
    y+=5
   for line0 in lines:
    record('txt',line0,L,y+z,z,green if t!='sub' else ink,'B',A,id,url);y+=z+5
   y+=4 if t!='ref' else 0;continue
  if t in ('eq','calc'):
   lines=s.split('⏎');h=14+len(lines)*19
   fit(h+10);tag();y+=2
   if t=='eq':
    record('rect','',L,y,h,soft,'U',A)
    record('rect','',L,y,h,green,'U',1.7)
   for a,row in enumerate(lines):record('txt',row.strip(),W/2,y+20+a*19,12.15 if t=='eq' else 10.7,ink if t=='eq' else green,'C' if t=='eq' else 'B',A-15,'','','c')
   y+=h+8;continue
  if t=='fig':
   name='图 '+s[1:].replace('_','.')+'　'+art[s][1]
   lines=wrap(name,9.55,'U',A-7);height=320*A/660
   fit(height+len(lines)*15+26)
   record('fig',s,L,y+3);y+=height+18
   for line0 in lines:record('txt',line0,L,y,9.55,slate,'U',A);y+=15
   y+=7;continue
  if t=='table':
   lines=s.splitlines();h=len(lines)*18+13;fit(h);y+=3
   for i,row in enumerate(lines):
    col=green if i==0 else ink
    if not i:record('rect','',L,y,18,soft,'U',A)
    x,z=row.split('|')
    record('txt',x,L+12,y+12,9.7,col,'B' if not i else 'U',A*.49)
    record('txt',z,R-12,y+12,9.7,col,'B' if not i else 'U',A*.49,'','','r')
    y+=18;record('bar','',L,y,.45,light,'U',A)
   y+=10;continue
  size,sp,f,col,after={'p':(fs,lead,'S',ink,5.9),'prob':(fs-.65,lead-1.7,'S',ink,8),'ans':(fs-.85,lead-2,'S',ink,6),'discuss':(fs-1.2,lead-2.5,'S',slate,9),'note':(fs-1.65,lead-3.8,'U',slate,7)}[t]
  lines=wrap(s,size,f,A-.4)
  if t in ('prob','ans','note') and len(lines)<=4:fit(sp*len(lines))
  if y+min(2,len(lines))*sp>bottom:new()
  tag()
  if t in ('ans','prob'):url='#'+('a' if t=='prob' else 'q')+id[1:]
  while lines:
   count=min(len(lines),int((bottom-y)/sp))
   if count==len(lines)-1 and count>=3:count-=1
   if count<=0 or (count==1 and len(lines)>1):new();continue
   for st in lines[:count]:
    record('txt',st,L,y+size,size,col,f,A,id,url)
    y+=sp
   lines=lines[count:]
   if lines:new()
  y+=after
 return pages,loc
if len(sys.argv)<3:
 for fs,sp in [(11,19),(11.5,20.2),(11.8,21),(12,21.5),(12.25,22),(12.5,22.5)]:
  pg,lo=flow(fs,sp);print(fs,sp,'all',len(pg)+8,'first',lo['ch1'],'ends',lo['answers'],lo['references'],'chapters',[lo['ch'+str(n)] for n in range(1,21)])
 sys.exit()
fs,sp=map(float,sys.argv[1:3])
pg,lo=flow(fs,sp)
