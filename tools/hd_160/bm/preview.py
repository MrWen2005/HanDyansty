import numpy as np, os, pickle
from PIL import Image, ImageDraw
C="E:/documents/Paradox Interactive/Crusader Kings III/mod/HanJIn_Clothes/gfx/interface/"
P="E:/documents/Paradox Interactive/Crusader Kings III/mod/HanDyansty/docs/160剧本_书签图预览/"
os.makedirs(P,exist_ok=True)
KS=[("zhang_jiao","张角"),("liu_zhi","汉桓帝"),("tan_shi_huai","檀石槐"),("duan_jiong","段颎")]
m=Image.open(C+"bookmarks/bm_hd_160.dds").convert("RGBA")
src=np.array(Image.open("bm_hd_160.png").convert("RGB")).astype(float)
e=np.abs(np.array(m.convert("RGB")).astype(float)-src); print("main RGB mean/max",e.mean().round(2),e.max())
m.convert("RGB").save(P+"00_主图_bm_hd_160.png")
for i,(k,n) in enumerate(KS):
    h=Image.open(C+f"bookmarks/bm_hd_160_bm_hd_160_{k}.dds").convert("RGBA")
    s=np.array(Image.open(f"bm_hd_160_bm_hd_160_{k}.png"))[...,3].astype(float)
    a=np.abs(np.array(h)[...,3].astype(float)-s); print(k,"alpha mean/max",a.mean().round(3),a.max())
    Image.alpha_composite(m,h).convert("RGB").save(P+f"{i+1:02d}_高亮_{n}.png")
Image.open("layout.jpg").save(P+"05_人物按钮布局示意.png")
sb=Image.open(C+"bookmarks/start_buttons/bm_hd_160.dds").convert("RGBA")
bb=Image.open(C+"icons/bookmark_buttons/bm_hd_160.dds").convert("RGBA")
bg=Image.open(C+"icons/bookmark_big/bm_hd_160.dds").convert("RGBA")
cv=Image.new("RGBA",(620,560),(40,40,40,255)); y=20
for im in (sb,bb,bg):
    cv.alpha_composite(im,(20,y)); y+=im.size[1]+30
cv.convert("RGB").save(P+"06_按钮小图.png")
