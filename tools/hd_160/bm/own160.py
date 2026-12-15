# 160.1.26 归属：读 history/titles 全部文件在开局日的 holder/liege。
# 89 底稿县行多不写 liege，且 12 刺史直领郡写 liege=0、州头衔写 liege=e_han：按人物算主君——取此人级别最高的头衔的 liege。
import sys,pickle,collections,glob
R="E:/documents/Paradox Interactive/Crusader Kings III/mod/HanDyansty"
sys.path.insert(0,R+"/tools/hd_160"); sys.path.insert(0,R+"/tools/hd190")
from geo import load_titles,load_hist,load_zh,val
import pdx
D=(160,1,26)
RANK={'h':5,'e':4,'k':3,'d':2,'c':1,'b':0}
def county_provinces(lt_dir):
    cp=collections.defaultdict(list)
    def walk(items,cur):
        for k,o,v in items:
            if not isinstance(v,list):
                if k=='province' and cur and v.isdigit(): cp[cur].append(int(v))
                continue
            walk(v,k if (k and k.startswith('c_')) else cur)
    for f in sorted(glob.glob(lt_dir+'/*.txt')): walk(pdx.load(f),None)
    return cp
parent,tier,capital,landless=load_titles(R+"/common/landed_titles")
hist=load_hist(R+"/history/titles")
cp=county_provinces(R+"/common/landed_titles")
st={}
for t in tier:
    h=val(hist,t,'holder',D)
    if h is None: continue
    st[t]=(h,val(hist,t,'liege',D),val(hist,t,'government',D))
holder={t:s[0] for t,s in st.items() if s[0] and s[0]!='0'}
prim={}
for t,h in holder.items():
    r=RANK[tier[t]] if t in tier else -1
    if h not in prim or r>prim[h][0]: prim[h]=(r,t)
# 人物主君：此人各头衔中，写了 liege 的头衔里级别最高者的 liege
clg={}
for h in set(holder.values()):
    ts=sorted(((RANK[tier[t]],t) for t in holder if holder[t]==h and st[t][1] is not None),reverse=True)
    if ts:
        lg=st[ts[0][1]][1]
        clg[h]=holder.get(lg) if lg and lg!='0' else None
def chain_of(h):
    ch=[h]
    while len(ch)<12:
        l=clg.get(ch[-1])
        if not l or l in ch: break
        ch.append(l)
    return ch
chains={c:chain_of(holder[c]) for c in cp if c not in landless and c in holder}
cnt=collections.Counter(ch[-1] for ch in chains.values())
zh=load_zh()
for h,n in cnt.most_common(70): print(h,n,prim[h][1],zh.get(prim[h][1],''))
pickle.dump(dict(cp=dict(cp),chains=chains,holder=holder,st=st,prim=prim,capital=capital,parent=parent,clg=clg),open("own.pkl","wb"))
print('--- 天子直属封臣')
c2=collections.Counter(ch[-2] if len(ch)>1 else 'DIRECT' for ch in chains.values() if ch[-1]=='liu_zhi')
for h,n in c2.most_common(): print(h,n,prim.get(h,(0,''))[1],zh.get(prim.get(h,(0,''))[1],''))
for who in ["liu_zhi","tan_shi_huai","duan_jiong_2","hd_160_dian_na","zhang_jiao","hd_160_ju_che_er"]:
    print(who, sum(1 for ch in chains.values() if who in ch), [t for t,h in holder.items() if h==who])
