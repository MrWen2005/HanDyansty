import numpy as np, pickle, itertools, sys, random
from PIL import Image, ImageDraw
R="E:/documents/Paradox Interactive/Crusader Kings III/mod/HanDyansty"
sys.path.insert(0,R+"/tools/hd_580"); sys.path.insert(0,R+"/tools/hd190")
from geo import load_zh
S,X0,Y0=0.2357,1922,1818
zh=load_zh(); o=pickle.load(open("own.pkl","rb")); cp=o['cp']; pid=np.load("D:/tmp/bm466/pid.npy")
def cen(c):
    m=np.isin(pid[::4,::4],cp[c]); ys,xs=np.nonzero(m); return ((xs.mean()*4-X0)*S,(ys.mean()*4-Y0)*S)
KS=["yang_jian","yuchi_jiong","wei_xiaokuan","wang_qian","sima_xiaonan","chen_xu"]
HL={k:np.array(Image.open(f"bm_hd_580_bm_hd_580_{k}.png"))[...,3] for k in KS}
def hcen(k):
    ys,xs=np.nonzero(HL[k]>=200); return xs.mean(),ys.mean()
import os
SEAT={"yang_jian":"c_uuii_p_867","yuchi_jiong":"c_uuii_p_1172","wang_qian":"c_uuii_p_4282","sima_xiaonan":"c_uuii_p_1911","chen_xu":"c_uuii_p_4389"}
anc={k:cen(c) for k,c in SEAT.items()}
anc["wei_xiaokuan"]=hcen("wei_xiaokuan")      # 河内郡高亮的形心（野王一带）
anc={k:(x,y+60) for k,(x,y) in anc.items()}   # 换成 1920x1200 容器坐标
for k,c in [("chang_an","c_uuii_p_867"),("linjin","c_uuii_p_957"),("fengyi_cap","c_uuii_p_912"),("yewang","c_uuii_p_1068")]: print(k,[round(v) for v in cen(c)])
print({k:tuple(round(v) for v in a) for k,a in anc.items()})
SEATP=dict(SEAT); SEATP["wei_xiaokuan"]="c_uuii_p_1068"
small={}
# 不许被别人按钮压住：PROT 里各人的高亮外框；其余（领地大的）只保护治所
PROT=os.environ.get("PROT","yang_jian,yuchi_jiong,wei_xiaokuan,sima_xiaonan").split(",")
for k in PROT:
    ys,xs=np.nonzero(HL[k]>=60); small[k]=[(xs.min(),ys.min()+60,xs.max(),ys.max()+60)]
for k,c in SEATP.items():
    x,y=cen(c); small.setdefault(k,[]).append((x-20,y+60-20,x+20,y+60+20))
if os.environ.get('HL_LIANG','1')=='1': small['hou_liang']=[(1042,549,1113,636)]   # 后梁一小块（容器坐标），任何按钮都不许压
BW,BH,GAP=250,195,30
XS=range(100,1460,10); YS=range(190,821,10)
def ok_box(k,x,y):
    for j,boxes in small.items():
        if j==k: continue
        for (a,b,c,d) in boxes:
            if x<c and x+BW>a and y<d and y+BH>b: return False
    return True
WT={"yang_jian":2.5,"wei_xiaokuan":1.5,"sima_xiaonan":1.5}
def dist(k,x,y):
    ax,ay=anc[k]; return np.hypot(x+BW/2-ax,y+BH/2-ay)
def cost(k,x,y): return WT.get(k,1.0)*dist(k,x,y)**2
cand={k:sorted([(cost(k,x,y),x,y) for x in XS for y in YS if ok_box(k,x,y)])[:3000] for k in KS}
CAP=float(os.environ.get("CAP","0.10")); PIX=[p for p in os.environ.get("PIX","").split(",") if p]
EXEMPT={}   # 王僧辩的竟陵本在萧绎辖区内，他的按钮压萧绎的高亮不计
F=5
HM={k:(HL[k]>=200)[::F,::F] for k in PIX}
def covfrac(k,chosen):
    cv=np.zeros(HM[k].shape,bool)
    for j,(x,y) in chosen.items():
        if j!=k and j not in EXEMPT.get(k,()): cv[max(0,y-60)//F:max(0,y-60+BH)//F,x//F:(x+BW)//F]=True
    return (HM[k]&cv).sum()/HM[k].sum()
cand={k:[(c,x,y) for c,x,y in cand[k] if all(j==k or k in EXEMPT.get(j,()) or covfrac(j,{k:(x,y)})<=CAP for j in PIX)][:1500] for k in KS}
def clash(p,q):
    return p[0]<q[0]+BW+GAP and q[0]<p[0]+BW+GAP and p[1]<q[1]+BH+10 and q[1]<p[1]+BH+10
random.seed(580); best=[None,1e18]
for it in range(int(os.environ.get('IT','3000'))):
    order=KS[:]; random.shuffle(order); chosen={}; tot=0
    for k in order:
        for c,x,y in cand[k]:
            if all(not clash((x,y),v) for v in chosen.values()):
                t=dict(chosen); t[k]=(x,y)
                if any(covfrac(j,t)>CAP for j in PIX): continue
                chosen[k]=(x,y); tot+=c; break
        else: tot=1e18; break
    if tot<best[1]: best=[dict(chosen),tot]
# 局部改进：逐人在候选里换位置
for rnd in range(6):
    for k in KS:
        others={j:v for j,v in best[0].items() if j!=k}
        for c,x,y in cand[k]:
            if all(not clash((x,y),v) for v in others.values()):
                t=dict(others); t[k]=(x,y)
                if any(covfrac(j,t)>CAP for j in PIX): continue
                if c<cost(k,*best[0][k]): best[0][k]=(x,y)
                break
print("总距离",round(sum(cost(k,*best[0][k]) for k in KS)))
pos=best[0]
# 定稿：搜索结果之间取舍后的手定方案 C（见文档 16.4）；FIX=0 时用搜索结果
FIXPOS=os.environ.get("FIXPOS")
if FIXPOS:
    pos=dict(zip(KS,[tuple(map(int,p.split(":"))) for p in FIXPOS.split(",")]))
for a in KS:
    for b in KS:
        if a<b: assert not clash(pos[a],pos[b]),(a,b)
    assert ok_box(a,*pos[a]),a
    assert 100<=pos[a][0]<=1460 and 190<=pos[a][1]<=820
for k in KS:
    m=HL[k]>=200; cv=np.zeros_like(m)
    for j,(x,y) in pos.items():
        if j!=k: cv[max(0,y-60):max(0,y-60+BH),x:x+BW]=True
    print(k,pos[k],"dist",round(dist(k,*pos[k])),"covered%",round((m&cv).sum()/m.sum()*100,1))
pickle.dump(dict(pos=pos,anc=anc,small=small),open("layout.pkl","wb"))
m=Image.open("bm_hd_580.png").convert("RGBA")
for k in KS:
    a=HL[k]; rgba=np.zeros(a.shape+(4,),np.uint8); rgba[...,:3]=255; rgba[...,3]=(a>=200)*200
    m=Image.alpha_composite(m,Image.fromarray(rgba))
c=Image.new("RGBA",(1920,1200),(0,0,0,255)); c.paste(m,(0,60)); d=ImageDraw.Draw(c)
for i,k in enumerate(KS):
    x,y=pos[k]; col=[(255,80,80),(90,160,255),(200,120,255),(255,220,60),(255,150,40),(80,230,120),(255,255,255)][i]
    d.rectangle((x,y,x+BW,y+BH),outline=col,width=4); d.text((x+8,y+8),k,fill=col)
    ax,ay=anc[k]; d.ellipse((ax-6,ay-6,ax+6,ay+6),fill=col); d.line((x+BW/2,y+BH/2,ax,ay),fill=col,width=2)
c.convert("RGB").save("layout.jpg",quality=88)
