import numpy as np, pickle, re, sys, collections
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS=None
R="E:/documents/Paradox Interactive/Crusader Kings III/mod/HanDyansty/"
S,X0,Y0=0.2357,1922,1818          # 与 466/528 同一取景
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
FACT={ # 势力 -> 颜色。北周境内：天子直属深靛、一般总管石青（北周主色），韦孝宽浅天青（同蓝系）；
      # 杨坚亮金（醒目）；尉迟迥/司马消难/王谦 朱红—橙—绛红一系（将叛，与周蓝对立）；陈深绿；其余按顶层势力
 'zhou_direct':(34,48,118),          # 宇文阐 天子直属（京兆）
 'zhou_gov':(84,112,170),            # 北周一般总管（虚构郡守与无名总管）
 'li_mu_2':(84,112,170),             # 李穆 并州（与一般总管同色，单列只为描出边线）
 'han_150':(84,112,170),             # 于翼 幽州（同上）
 'han_141':(140,172,220),            # 韦孝宽 河内（浅天青，同蓝系）
 'hd_hi_yangjian':(250,200,40),      # 杨坚 雍州（亮金）
 'xifang_yuchi_031':(214,48,32),     # 尉迟迥 相州（朱红）
 'henei_sima_407':(232,118,36),      # 司马消难 郧州（橙）
 'wang_qian_4':(168,36,64),          # 王谦 益州（绛红）
 '1406860':(34,118,62),              # 陈（深绿）
 '1402608':(140,70,160),             # 后梁 萧岿（紫）
 'ashina_007':(110,66,44),           # 突厥 佗钵（暗褐，含诸封臣）
 'gao_bao_ning':(186,168,80),        # 高宝宁 营州（土黄）
 'hd_528_kualv':(170,150,96),        # 吐谷浑（沙黄）
 'korean_go_goguryeo_3':(126,96,64), # 高句丽（棕）
 'korean_buyeo_19':(50,104,124),     # 百济（蓝绿）
 '1900239':(140,112,140),            # 新罗（灰紫）
 'hd_580_chief_jianning':(118,122,48),# 宁州爨氏（橄榄）
 'Jincheng_qu_008':(150,130,120),    # 高昌（灰）
}
ALPHA={'zhou_direct':0.8,'hd_hi_yangjian':0.85,'xifang_yuchi_031':0.8,'henei_sima_407':0.8,'wang_qian_4':0.75,'han_141':0.75,'1402608':0.85}
EMP='henan_yuwen_118'
def fac(c):
    ch=chains.get(c)
    if not ch: return None
    if ch[-1]==EMP:                     # 北周境内按天子直属 / 直属封臣分
        if len(ch)==1: return 'zhou_direct'
        v=ch[-2]; return v if v in FACT else 'zhou_gov'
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
    Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save("bm_hd_580.png")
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
    import sys as _s; _s.path.insert(0,R+"tools/hd_580"); _s.path.insert(0,R+"tools/hd190")
    from geo import load_titles
    parent=load_titles(R+"common/landed_titles")[0]
    duchy=lambda d:[c for c in cp if parent.get(c)==d and c in chains]
    inrealm=lambda h:[c for c,ch in chains.items() if h in ch]
    SEL={
     'bm_hd_580_yang_jian':inrealm('hd_hi_yangjian'),
     'bm_hd_580_yuchi_jiong':inrealm('xifang_yuchi_031'),
     'bm_hd_580_wei_xiaokuan':inrealm('han_141'),
     'bm_hd_580_wang_qian':inrealm('wang_qian_4'),
     'bm_hd_580_sima_xiaonan':inrealm('henei_sima_407'),
     'bm_hd_580_chen_xu':inrealm('1406860'),
    }
    for k,cs in SEL.items():
        a=style(cov(cs))
        rgba=np.zeros((H,W,4),np.uint8); rgba[...,0]=255; rgba[...,1]=255; rgba[...,2]=236; rgba[...,3]=a
        Image.fromarray(rgba,"RGBA").save(f"bm_hd_580_{k}.png")
        yy,xx=np.nonzero(a>=60); print(k,len(cs),"县 bbox",xx.min(),xx.max(),yy.min(),yy.max())
