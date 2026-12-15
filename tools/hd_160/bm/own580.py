# 580.6.23 归属：读 history/titles 全部文件在开局日的 holder/liege，沿封君链。
# 不导入 validate_466/528（它们导入时会执行 main() 改写报告），所需函数照抄。
import sys,pickle,collections,glob
R="E:/documents/Paradox Interactive/Crusader Kings III/mod/HanDyansty"
sys.path.insert(0,R+"/tools/hd_580"); sys.path.insert(0,R+"/tools/hd190")
from geo import load_titles,load_hist,load_zh,val
import pdx
D=(580,6,23)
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
chains={}
for c in cp:
    if c in landless or c not in holder: continue
    ch=[holder[c]]; t=c; n=0
    while n<12:
        lg=st.get(t,(None,None))[1]
        if not lg or lg=='0' or lg not in holder: break
        t=lg; n+=1
        if holder[t]!=ch[-1]: ch.append(holder[t])
    chains[c]=ch
cnt=collections.Counter(ch[-1] for ch in chains.values())
zh=load_zh()
prim={}
for t,h in holder.items():
    r=RANK[tier[t]] if t in tier else -1
    if h not in prim or r>prim[h][0]: prim[h]=(r,t)
for h,n in cnt.most_common(60): print(h,n,prim[h][1],zh.get(prim[h][1],''))
pickle.dump(dict(cp=dict(cp),chains=chains,holder=holder,st=st,prim=prim,capital=capital,parent=parent),open("own.pkl","wb"))
for who in ["henan_yuwen_118","hd_hi_yangjian","xifang_yuchi_031","han_141","wang_qian_4","henei_sima_407","1406860","1402608"]:
    print(who, sum(1 for ch in chains.values() if who in ch), [t for t,h in holder.items() if h==who])
