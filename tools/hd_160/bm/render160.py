import numpy as np, pickle, re, sys, collections
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS=None
R="E:/documents/Paradox Interactive/Crusader Kings III/mod/HanDyansty/"
S,X0,Y0=1080/5100,1633,1000       # 160 新取景：要框进檀石槐的漠南与汉全境（见记录）
W,H=1920,1080; SS=2
o=pickle.load(open("own.pkl","rb")); cp=o['cp']; chains=o['chains']
pidm=np.load("D:/tmp/bm466/pid.npy")   # 只读沿用 466 那份（provinces.png 12-05 之后未改）
txt=open(R+"map_data/default.map",encoding='utf-8-sig').read()
def ids(kind):
    s=set()
    for typ,body in re.findall(kind+r"\s*=\s*(RANGE|LIST)\s*\{([^}]*)\}",txt):
        n=[int(x) for x in body.split()]; s.update(range(n[0],n[1]+1) if typ=="RANGE" else n)
    return s
sea=ids("sea_zones")|ids("lakes"); inland=ids("river_provinces")|ids("lakes")
FACT={ # 势力 -> 颜色。汉：按天子直属封臣那一层分类（十二州刺史各一类、同色，只靠墨线描出州界）；
      # 天子直领与司隶诸郡守深红；巨鹿郡单列黄色（张角营地所在，黄天）；鲜卑石青；羌紫；夫余棕；高句丽绿；其余不上色
 'han_sili':(122,24,30),             # 天子直领 + 司隶诸郡守
 'han_other':(178,52,40),            # 其余直属郡守（铁弗、陇右等）与南匈奴
 'julu':(236,196,40),                # 巨鹿郡（张角营地所在）
 'tan_shi_huai':(70,92,150),         # 鲜卑 檀石槐（含诸封臣）
 'hd_160_dian_na':(140,70,160),      # 羌 滇那（果洛）
 'hd_160_fu_tai':(126,96,64),        # 夫余 夫台
 'korean_go_goguryeo_35':(52,96,54), # 高句丽 遂成
}
CISHI=['hd_160_cishi_'+x for x in 'yangzhou jingzhou bingzhou yizhou jizhou jiaozhou yanzhou youzhou yuzhou liangzhou qingzhou xuzhou'.split()]
for k in CISHI: FACT[k]=(178,52,40)  # 十二州：汉朱红
ALPHA={'han_sili':0.75,'julu':0.9,'tan_shi_huai':0.7,'hd_160_dian_na':0.9,'hd_160_fu_tai':0.75,'korean_go_goguryeo_35':0.75}
EMP='liu_zhi'
PAR=o['parent']
def dejure_k(c):
    t=c
    for _ in range(4):
        t=PAR.get(t)
        if t is None or t.startswith('k_'): return t
    return t
JULU={c for c in cp if PAR.get(c)=='d_julu'}
def fac(c):
    ch=chains.get(c)
    if not ch: return None
    if c in JULU: return 'julu'
    if ch[-1]==EMP:
        if len(ch)==1: return 'han_sili'
        v=ch[-2]
        if v in CISHI: return v
        return 'han_sili' if dejure_k(c)=='k_uuii_sili' else 'han_other'
    return ch[-1] if ch[-1] in FACT else None
xs=X0+(np.arange(W*SS)+0.5)/(S*SS); ys=Y0+(np.arange(H*SS)+0.5)/(S*SS)
P=pidm[np.ix_(np.clip(ys.astype(int),0,pidm.shape[0]-1),np.clip(xs.astype(int),0,pidm.shape[1]-1))]
seam=np.isin(P,list(sea))|(P==0)
labels=sorted({fac(c) or ('top:'+chains[c][-1]) for c in chains}); lix={t:i+1 for i,t in enumerate(labels)}
lut=np.zeros(P.max()+2,np.int32)
for c,ps in cp.items():
    if c not in chains: continue
    for p in ps:
        if p<len(lut): lut[p]=lix[fac(c) or ('top:'+chains[c][-1])]
T=lut[P]
gap=(T==0)&~seam
dist,(iy,ix)=ndi.distance_transform_edt(T==0,return_indices=True)
fill=gap&(dist<=30*SS)
T=np.where(fill,T[iy,ix],T); T[seam]=0
# 县编号图：与染色同样按最近县补荒地，高亮直接用它，免得领地里留下荒地、山地窟窿
clist=sorted(chains); cidx={c:i+1 for i,c in enumerate(clist)}
lutc=np.zeros(P.max()+2,np.int32)
for c,ps in cp.items():
    if c in cidx:
        for p in ps:
            if p<len(lutc): lutc[p]=cidx[c]
C=lutc[P]; C=np.where(fill,C[iy,ix],C); C[seam]=0
# 巨鹿郡内的大陆泽（湖泊省份）在主图上也染成巨鹿色，免得黄块成一圈空环
_mj=T==lix['julu']; _cj=ndi.binary_closing(_mj,structure=np.ones((5,5)),iterations=4)
_hj=ndi.binary_fill_holes(_mj|(_cj&seam))&seam; T[_hj|(_cj&seam)]=lix['julu']; C[_hj|(_cj&seam)]=cidx['c_uuii_p_164']
def down(x): return x.reshape(H,SS,W,SS,*x.shape[2:]).mean(axis=(1,3))
if sys.argv[1]=="main":
    e=np.zeros(T.shape,bool)
    d1=(T[:-1]!=T[1:])&(T[:-1]>0)&(T[1:]>0); e[:-1]|=d1; e[1:]|=d1
    d2=(T[:,:-1]!=T[:,1:])&(T[:,:-1]>0)&(T[:,1:]>0); e[:,:-1]|=d2; e[:,1:]|=d2
    e=ndi.binary_dilation(e,iterations=1)
    base=np.array(Image.open("D:/tmp/bm190_add/base_full.png").resize((W,H),Image.LANCZOS,box=(X0,Y0,X0+W/S,Y0+H/S))).astype(float)
    tint=np.zeros((H*SS,W*SS,3)); tw=np.zeros((H*SS,W*SS)); cov_=np.zeros((H*SS,W*SS))
    for f,col in FACT.items():
        m=T==lix.get(f,-1)
        tint[m]=col; cov_[m]=1; tw[m]=ALPHA.get(f,0.6)/0.6
    tint=down(tint); cw=down(cov_); tw=down(tw); A=0.6
    safe=np.where(cw[...,None]>0,tint/np.maximum(cw[...,None],1e-6),0)
    lum=base.mean(2,keepdims=True); L0=np.median(lum)   # 颜色随底图明暗调制，保留山水纹理（仿 370/531 旧图的乘色效果）
    out=base*(1-A*tw[...,None])+A*tw[...,None]*safe*np.clip(lum/L0,0.3,1.6)
    INK=np.array([62,40,32.]); ew=down(e.astype(float))*0.85
    out=out*(1-ew[...,None])+INK*ew[...,None]
    tab=np.load("D:/tmp/bm190_add/vig_tab.npy")
    yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)
    out=out*np.interp(r,tab[:,0],tab[:,1])[...,None]
    Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save("bm_hd_160.png")
    cnt=collections.Counter(fac(c) for c in chains); print({k:cnt[k] for k in FACT})
else:
    def style(cov):
        inside=cov>=0.5
        din=ndi.distance_transform_edt(inside); dout=ndi.distance_transform_edt(~inside)
        sd=np.where(inside,-(din-0.5),dout-0.5); ad=np.abs(sd)
        n_in=np.clip(-sd-1.5,0,None); n_out=np.clip(sd-1.5,0,None)
        a=np.where(ad<=1.5,255,np.where(sd<0,np.maximum(56,255*0.65**n_in),255*0.6**n_out+28*0.85**n_out))
        a[(sd>0)&(n_out>30)]=0
        return np.clip(a,0,255).astype(np.uint8)
    def cov(counties):
        m=np.isin(C,[cidx[c] for c in counties])
        closed=ndi.binary_closing(m,structure=np.ones((5,5)),iterations=2)
        m=m|(closed&np.isin(P,list(inland|sea)))   # 黄河等通航河道在本图是海域省份，也一并补上
        hole=ndi.binary_fill_holes(m)&~m          # 只补全由水面构成的内洞（湖泊），他人飞地照旧留空
        lab,n=ndi.label(hole)
        if n:
            wf=ndi.mean(seam,lab,index=np.arange(1,n+1))
            m=m|np.isin(lab,1+np.nonzero(wf>0.6)[0])
        return down(m.astype(float))
    parent={}
    import sys as _s; _s.path.insert(0,R+"tools/hd_160"); _s.path.insert(0,R+"tools/hd190")
    from geo import load_titles
    parent=load_titles(R+"common/landed_titles")[0]
    duchy=lambda d:[c for c in cp if parent.get(c)==d and c in chains]
    inrealm=lambda h:[c for c,ch in chains.items() if h in ch]
    SEL={
     'bm_hd_160_zhang_jiao':sorted(JULU),
     'bm_hd_160_liu_zhi':inrealm('liu_zhi'),
     'bm_hd_160_tan_shi_huai':inrealm('tan_shi_huai'),
     'bm_hd_160_duan_jiong':inrealm('duan_jiong_2'),
    }
    for k,cs in SEL.items():
        a=style(cov(cs))
        if k=='bm_hd_160_zhang_jiao':   # 只五县、太小：照技能 ov_county 的做法再加一圈宽外光晕
            inside=a>=200; d=ndi.distance_transform_edt(~inside)
            halo=np.where(inside,0,170*np.exp(-d/14.0)); halo[d>70]=0
            a=np.maximum(a,halo.astype(np.uint8))
        rgba=np.zeros((H,W,4),np.uint8); rgba[...,0]=255; rgba[...,1]=255; rgba[...,2]=236; rgba[...,3]=a
        Image.fromarray(rgba,"RGBA").save(f"bm_hd_160_{k}.png")
        yy,xx=np.nonzero(a>=60); print(k,len(cs),"县 bbox",xx.min(),xx.max(),yy.min(),yy.max())
