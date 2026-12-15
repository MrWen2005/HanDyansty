import numpy as np, struct, hashlib, os
from PIL import Image
C="E:/documents/Paradox Interactive/Crusader Kings III/mod/HanJIn_Clothes/gfx/interface/"
O="D:/tmp/bm160/out/"; os.makedirs(O+"bookmarks/start_buttons",exist_ok=True); os.makedirs(O+"icons/bookmark_buttons",exist_ok=True); os.makedirs(O+"icons/bookmark_big",exist_ok=True)
KS=["zhang_jiao","liu_zhi","tan_shi_huai","duan_jiong"]
def save(im,rel,fmt):
    fn=O+rel; im.save(fn,pixel_format=fmt)
    b=bytearray(open(fn,"rb").read()); w,h=im.size; bs=8 if fmt=="DXT1" else 16
    b[20:24]=struct.pack("<I",(w//4)*(h//4)*bs); open(fn,"wb").write(b)
main=Image.open("bm_hd_160.png").convert("RGB")
save(main,"bookmarks/bm_hd_160.dds","DXT1")
for k in KS:
    save(Image.open(f"bm_hd_160_bm_hd_160_{k}.png").convert("RGBA"),f"bookmarks/bm_hd_160_bm_hd_160_{k}.dds","DXT5")
# 三张同一中心、同一倍数：都要框进洛阳（图上约 1057,499）与廮陶（约 1134,387），边距>=40；并完整框进巨鹿高亮外框
CA,YE=(1057,499),(1134,387); BOXES=[(1108,356,1165,430)]
def crop(w,h,f,cx,cy):
    box=(cx-w*f/2,cy-h*f/2,cx+w*f/2,cy+h*f/2)
    assert box[0]>=0 and box[1]>=0 and box[2]<=1920 and box[3]<=1080,box
    for px,py in (CA,YE): assert box[0]+40<=px<=box[2]-40 and box[1]+40<=py<=box[3]-40,(box,px,py)
    for a,b,c,d in BOXES: assert box[0]+10<=a and c<=box[2]-10 and box[1]+5<=b and d<=box[3]-5,(box,a,b,c,d)
    print(w,h,f,[round(v) for v in box]); return main.resize((w,h),Image.LANCZOS,box=box)
sb=crop(548,140,2.0,1090,400).convert("RGBA"); save(sb,"bookmarks/start_buttons/bm_hd_160.dds","DXT5")
bb=crop(580,160,2.0,1090,400).convert("RGBA")
ref=Image.open(C+"icons/bookmark_buttons/bm_hd_404.dds").convert("RGBA"); assert ref.size==(580,160)
bb.putalpha(ref.getchannel("A")); save(bb,"icons/bookmark_buttons/bm_hd_160.dds","DXT5")
big=crop(336,152,2.0,1090,400).convert("RGBA"); save(big,"icons/bookmark_big/bm_hd_160.dds","DXT5")
