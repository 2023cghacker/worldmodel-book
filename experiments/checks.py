"""第 9 至 20 章算例复核。运行 python checks.py，结果写入标准输出。"""
from math import exp, log2, sqrt, isclose, comb
from statistics import mean, stdev
from itertools import product

def verify(ch, title, got, want):
    if not isclose(got, want, abs_tol=1e-9):
        raise ValueError((ch,title,got,want))
    print(f'{ch:02}  {title}  {got:.8f}')

def values(p):
    g=w=0
    for _ in range(600):
        g,w = 3+.45*(g+w), 1-3*p+.9*(p*g+(1-p)*w)
    return g,w

g,w=values(1)
verify(9,'临界维修费用', .9*values(0)[0]-values(0)[1],25/11)
verify(9,'最优策略的动作间隔', w-(1+.9*w),3/29)
G=W=0
for i,ref in enumerate([-3,-1.2,-.39,-.0255,.138525,.08766375],1):
    repair,run = -2+.9*G,1+.9*W
    verify(10,f'视域 {i} 的维修优势',repair-run,ref)
    G,W=3+.45*(G+W),max(repair,run)
eps=1e-4
def objective(x):return values(1/(1+exp(-x)))[1]
verify(11,'起点价值对策略参数的导数',(objective(eps)-objective(-eps))/(2*eps),.20625)
ret=4
for reward,value in [(2,4),(0,2),(1,3)]:
    ret=reward+.9*(value+ret)/2
verify(11,'三步回报',ret,3.889)
verify(12,'恢复概率临界点',3/(.9*(g-w)),29/30)
verify(12,'模型中的根边差',-2+.9*(.95*g+.05*w)-(1+.9*w),-1.5/29)

z,e=1.2,2
verify(13,'直通梯度与承诺梯度之和',2*(e-1.5)+.5*(z-e),.6)
verify(13,'更新后码本坐标',e-.1*2*(e-z),1.84)
a,b=.64,.75
A=1/(1-a)+b/(1-b)
def posterior(x): return (sqrt(a)*x/(1-a)+sqrt(b)*.4/(1-b))/A
verify(14,'正分量均值',posterior(1),.6244378041249214)
verify(14,'等权混合方差',1/A+(posterior(1)-posterior(-1))**2/4,.32100591715976334)
def entropy(p):return -p*log2(p)-(1-p)*log2(1-p)
verify(15,'条件互信息',round(1-mean(map(entropy,[.1,.15])),3),.461)
verify(15,'合并后互信息',round(1-entropy(.475),4),.0018)
for u,want in [(108,84),(100,60)]:
    depth=60/(120-u)
    verify(16,'第三视图横坐标',600*(.2*depth-.3)/depth,want)
def cov(x,y):return mean(a*b for a,b in zip(x,y))-mean(x)*mean(y)
x,y,t=zip(*[(u+r,u+s,1.5*u) for u,r,s in product([-2,2],[-1,1],[-1,1])])
verify(17,'含噪单相机回归',cov(x,t)/cov(x,x),1.2)
verify(17,'双相机增益估计',cov(y,t)/cov(y,x),1.5)
stock=[24,24]
for i in range(10):
    stock.append(stock[-1]+10-(stock[-2]-20)-10)
for i,val in enumerate([24,20,16,16,20,24,24,20,16,16,20]):
    verify(18,f'第 {i} 拍延迟库存',stock[i+1],val)
verify(18,'周期均方偏差',mean((x-20)**2 for x in stock[2:8]),64/6)
for row,want in [([.2]*5+[0]*5,.1),([1,.5,-.5]+[0]*7,1.4)]:
    verify(19,'仓库标准误',stdev(row)/sqrt(10),sqrt(want/90))
verify(19,'双侧配对检验',round(2*sum(comb(20,k) for k in range(15,21))/2**20,4),.0414)

def height(i):return 30-.2*i*i
errors=[]
for noises in product([-.02,.02],repeat=8):
    train=[height(i)+noises[i] for i in range(6)]
    correction=mean(train[i+1]-2*train[i]+train[i-1] for i in range(1,5))
    prev,cur=height(-1)+noises[6],height(0)+noises[7]
    for _ in range(5):
        prev,cur=cur,2*cur-prev+correction
    errors.append(cur-height(5))
verify(20,'枚举组合数',len(errors),256)
verify(20,'五步均方误差',mean(e*e for e in errors),.0469)

