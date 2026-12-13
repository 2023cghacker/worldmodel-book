"""第 4—8 章走廊算例。仅使用 Python 标准库。"""
from math import log, isclose
from itertools import product

T = ((.8,.2),(.3,.7))
red = (.9,.2)
prior = (.4,.6)
def check(name, value, expected):
    assert isclose(value,expected,abs_tol=1e-10), (name,value,expected)
    print(f'{name:<20} {value:.8f}')

# 4.1 从甲出发，直接枚举路径，独立核对递推解。
for n in (2,6,10):
    end = hit = 0
    for path in product(range(2), repeat=n):
        mass = 1
        prev = 0
        for state in path:
            mass *= T[prev][state]
            prev = state
        if path[-1]: end += mass
        if any(path): hit += mass
    check(f'第{n}拍在乙',end,.4*(1-.5**n))
    check(f'前{n}拍到过乙',hit,1-.8**n)

# 5.5 从混合先验出发，记录两次红灯。
J = [[prior[i]*red[i]*T[i][j]*red[j] for j in range(2)] for i in range(2)]
rows = list(map(sum,J))
cols = list(map(sum,zip(*J)))
Z = sum(rows)
for row in J: print('路径联合概率',*(f'{x:.4f}' for x in row))
check('两次红灯', Z,.3228)
check('首拍在甲且两灯红', rows[0],.2736)
check('次拍在甲且两灯红', cols[0],.2916)
r = rows[0]/Z
a,b = (row[0]/sum(row) for row in J)
check('甲到甲的软计数比例',a,18/19)
check('乙到甲的软计数比例',b,27/41)

# 6.2 与 7.2 两种下界计算应一致。
u = prior[0]*red[0]/sum(x*y for x,y in zip(prior,red))
L = u*log(rows[0]/u)+(1-u)*log(rows[1]/(1-u))
gap = u*log(u/r)+(1-u)*log((1-u)/(1-r))
check('变分间隙',log(Z)-L,gap)
check('两步下界',log(.48)+u*log(.76)+(1-u)*log(.41),L)
check('原始权重混合',u*a+(1-u)*b,.8751604621309371)
check('平滑权重混合',r*a+(1-r)*b,cols[0]/Z)

# 8.1 验证同组的转移概率与动作依赖。
for i, pair in enumerate(((.5,.3),(.1,.7),(.25,.05),(.1,.2))):
    check(f'原状态{i}到甲',sum(pair),T[i//2][0])
for w,ans in ((.5,.5),(.9,.26)):
    check(f'侧门动作 甲东占{w}',w*.2+(1-w)*.8,ans)

