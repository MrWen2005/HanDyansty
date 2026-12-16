# -*- coding: utf-8 -*-
"""按 plan.py 写入西北底图（可重复运行）。生成器重写省份、人物、头衔文件后，再跑一次即可补回。
用法：python -B -X utf8 apply.py"""
import sys,json
from count_xibei import *
from plan import *
def rdb(p):
    b=open(p,'rb').read(); return b.startswith(b'\xef\xbb\xbf'),b.decode('utf-8-sig')
def wr(p,bom,t): open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+t.encode('utf-8'))
files={}
def get(p):
    if p not in files: files[p]=list(rdb(p))+[0]
    return files[p]
def block(t,key):
    m=re.search(r'(?m)^'+re.escape(key)+r'[ \t]*=[ \t]*\{',t)
    if not m: return None
    i=m.end(); d=1
    while d:
        c=t[i]
        if c=='#': i=t.find('\n',i); continue
        d+=(c=='{')-(c=='}'); i+=1
    return m.start(),i
# 一、省份
for KEY,c,seq in [('culture',c,s) for c,s in NEW.items()]+[('rite',c,s) for c,s in RITE.items()]:
    p=str(cty[c][3][0]); src={f for _,_,f in prov[p,KEY]}; assert len(src)==1,(c,src)
    F=get(src.pop()); a,b=block(F[1],p); nl='\r\n' if '\r\n' in F[1] else '\n'
    L=F[1][a:b].split(nl); out=[]; i=0
    while i<len(L):                                   # 去掉原有 culture／rite；空了的日期块一并去掉
        m=re.match(r'^\t(\d+\.\d+\.\d+)\s*=\s*\{\s*$',L[i])
        if m:
            j=i+1
            while not re.match(r'^\t\}',L[j]): j+=1
            body=[x for x in L[i+1:j] if not re.match(r'^\t\t'+KEY+r'\s*=',x)]
            if any(x.strip() for x in body): out+=[L[i]]+body+[L[j]]
            i=j+1; continue
        if re.match(r'^\t\d+\.\d+\.\d+\s*=\s*\{.*\}',L[i]):   # 单行日期块
            h,sep,cm=L[i].partition('#'); h=re.sub(r'\b'+KEY+r'\s*=\s*\w+\s*','',h)
            i+=1
            if not re.search(r'\{\s*\}',h): out.append(h+sep+cm)
            continue
        out.append(L[i]); i+=1
    k=[n for n,x in enumerate(out) if re.match(r'^\t'+KEY+r'\s*=',x)]; assert len(k)==1,(c,k,out)
    out[k[0]]='\t'+KEY+' = '+seq[0][1]
    for d,x in seq[1:]:
        ds='.'.join(map(str,d)); at_=None
        for n,y in enumerate(out):
            m=re.match(r'^\t(\d+\.\d+\.\d+)\s*=\s*\{',y)
            if m and dt(m[1])==d:
                if y.rstrip().endswith('{'): out.insert(n+1,'\t\t'+KEY+' = '+x)
                else: out[n]=re.sub(r'\{','{ '+KEY+' = '+x,y,count=1)
                at_=n; break
            if m and dt(m[1])>d: out[n:n]=['\t'+ds+' = {','\t\t'+KEY+' = '+x,'\t}']; at_=n; break
        if at_ is None: out[-1:-1]=['\t'+ds+' = {','\t\t'+KEY+' = '+x,'\t}']
    F[1]=F[1][:a]+nl.join(out)+F[1][b:]
# 二、人物文化；在覆盖表管辖内的登记
DROP=('hd_466_gov_dunhuang_hexi','hd_528_gov_dunhuang_hexi')   # 已被史实人物取代
OV='tools/hd_history_overlay/overlay.json'; ov=json.load(open(OV,encoding='utf-8'))
where={}
for f in sorted(glob.glob('history/characters/*.txt')):
    t=rdb(f)[1]
    for v in CHARS.values():
        for i in v:
            if re.search(r'(?m)^'+i+r'\s*=\s*\{',t): where[i]=f.replace('\\','/')
for cu,v in CHARS.items():
    for i in v:
        if i not in where: assert i in DROP,i; continue
        F=get(where[i]); a,b=block(F[1],i); nl='\r\n' if '\r\n' in F[1] else '\n'
        if i in DROP:
            e=b+len(re.match(r'(\r?\n)*',F[1][b:])[0]); F[1]=F[1][:a]+F[1][e:]; continue
        x=F[1][a:b]; m=re.search(r'(?m)^\tculture = (\w+)',x); old=m[1]
        F[1]=F[1][:a]+x.replace(m[0],'\tculture = '+cu,1)+F[1][b:]
        if where[i] in ov and old!=cu: ov[where[i]].setdefault(i,[]).append([[i+' = {',x.split(nl)[1]],['\tculture = '+old],['\tculture = '+cu]])
        if cu==LZ:                                    # 挂鲜卑多神教的河西郡守、县令改经学
            a,b=block(F[1],i); x=F[1][a:b]; o='\trite = xianbei_polytheism'; n='\trite = '+JX
            if o in x:
                F[1]=F[1][:a]+x.replace(o,n,1)+F[1][b:]
                if where[i] in ov: ov[where[i]].setdefault(i,[]).append([[x.split(nl)[x.split(nl).index(o)-1]],[o],[n]])
# 三、换人
def sub(f,old,new):
    F=get(f); F[1]=re.sub(r'\b'+old+r'\b',new,F[1])
T='history/titles/'
sub(T+'zz_hd_466_titles.txt','hd_466_gov_dunhuang_hexi','xifang_yuchi_007')
sub(T+'zz_hd_528_titles.txt','hd_528_gov_dunhuang_hexi','1404149')
sub(T+'zzzzz_hd_county5_titles.txt','hd_528_gov_dunhuang_hexi','1404149')
for f in('zz_hd_550_titles.txt','zz_hd_550_undo.txt','zz_hd_580_undo.txt'): sub(T+f,'hd_528_gov_dunhuang_hexi','dunhuang_xue_001')
P=get('common/scripted_effects/zz_hd_popclean_protect_generated.txt')
for i in DROP: P[1]=re.sub(r'(?m)^\tcharacter:'+i+r' .*\r?\n','',P[1])
for p,(bom,t,_) in files.items():
    if rdb(p)[1]!=t: wr(p,bom,t); print('写',p)
json.dump(ov,open(OV,'w',encoding='utf-8',newline='\r\n'),ensure_ascii=False,indent=0,sort_keys=True)
