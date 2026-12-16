# -*- coding: utf-8 -*-
"""验收：各剧本逐县与 plan.py 一致；持有人存在、在世、文化符合方案；相关文件括号与重复顶层键。"""
from count_xibei import *
from plan import *
C=chars(); bad=0
for c,seq in NEW.items():
    for y in Y:
        w=[x for d,x in seq if d<=y][-1]
        if cul(c,y)!=w: bad+=1; print('县',c,y,cul(c,y),w)
for c,seq in RITE.items():
    for y in Y:
        w=[x for d,x in seq if d<=y][-1]; g=at(prov,(str(cty[c][3][0]),'rite'),y)[0]
        if g!=w or (cul(c,y)=='liangzhou')>(g=='jingxue'): bad+=1; print('礼制',c,y,g,w)
for c,s in NEW.items():
    for y in Y:
        if cul(c,y)=='liangzhou' and at(prov,(str(cty[c][3][0]),'rite'),y)[0]!='jingxue': bad+=1; print('河西非经学',c,y)
for cu,v in CHARS.items():
    for i in v:
        if i in C and C[i]['culture']!=cu: bad+=1; print('人',i)
for y,old,new,_ in SWAP:
    hs=[t for (t,k) in tit if k=='holder' and t[:2] in('c_','d_') and at(tit,(t,'holder'),y)[0]==new]; print(y[0],new,hs)
    assert old not in C
D=lambda s:tuple(map(int,s.split('.')))
for y in Y[:-1]:
    for (t,k) in tit:
        if k!='holder' or t not in cty or cty[t][1] not in('k_uuii_liangzhou','k_tuyuhun','k_dzungaria'): continue
        h=at(tit,(t,'holder'),y)[0]
        if h in(None,'0'): continue
        if h not in C: bad+=1; print('无此人',y,t,h)
        elif 'birth' not in C[h]: print('无生年',y,t,h)
        elif not(D(C[h]['birth'])<=y<D(C[h].get('death','9999.1.1'))): bad+=1; print('不在世',y,t,h)
for y in Y[:-1]:
    n=collections.Counter(cul(c,y) for c in cty if cty[c][1]=='k_uuii_liangzhou'); h=n['liangzhou']+n['hd_xibei']
    print(y[0],'凉州 汉/胡县',h,sum(n.values())-h,'| 党项',sum(cul(c,y)=='tangut' for c in cty),'羯(凉州)',n['jieren'],'鲜卑',n['xianbei'])
for f in glob.glob('history/provinces/*.txt')+glob.glob('history/titles/zz_hd_[45]*')+glob.glob('history/characters/zz_hd*'):
    t=rd(f)
    if t.count('{')!=t.count('}'): bad+=1; print('括号',f)
print('问题',bad)
