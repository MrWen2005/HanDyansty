import sys,os,hashlib,struct,numpy as np
from PIL import Image
root=sys.argv[1]
exp={"bm_hd_580.dds":(1920,1080,"DXT1")}
rows=[]
for dp,_,fs in os.walk(root):
    for f in sorted(fs):
        if not f.startswith("bm_hd_580"): continue
        p=os.path.join(dp,f); b=open(p,"rb").read()
        h,w=struct.unpack("<II",b[12:20]); flags,lin,depth,mips=struct.unpack("<IIII",b[8:24]+b[24:28]+b[28:32])[0:4] if False else (struct.unpack("<I",b[8:12])[0],struct.unpack("<I",b[20:24])[0],0,struct.unpack("<I",b[28:32])[0])
        cc=b[84:88].decode(); bs=8 if cc=="DXT1" else 16; want=128+(w//4)*(h//4)*bs
        im=Image.open(p); im.load()
        rows.append((os.path.relpath(p,root).replace("\\","/"),w,h,cc,len(b),want,len(b)==want,lin==(w//4)*(h//4)*bs,mips,hex(flags),b[:4]==b"DDS ",im.size==(w,h),hashlib.md5(b).hexdigest()))
for r in rows: print(*r)
