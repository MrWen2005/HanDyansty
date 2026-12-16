# -*- coding: utf-8 -*-
"""西北底图只读统计：各剧本逐县首府省文化、县持有人及其文化。用法：python -I count_xibei.py [--dump 输出.tsv]"""
import re,glob,collections,sys,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
def rd(f): return re.sub(r'#.*','',open(f,encoding='utf-8-sig',errors='replace').read())
tok=re.compile(r'"[^"]*"|[{}]|[<>=!?]+|[^\s{}=<>!?"]+')
def parse(t):
    s=tok.findall(t); i=0
    def blk():
        nonlocal i
        o=[]
        while i<len(s) and s[i]!='}':
            k=s[i]; i+=1
            if i<len(s) and s[i] in('=','?='):
                i+=1
                if s[i]=='{': i+=1; v=blk(); i+=1
                else: v=s[i]; i+=1
                o.append((k,v))
            elif k=='{': blk(); i+=1
        return o
    return blk()
DT=re.compile(r'^\d+\.\d+\.\d+$')
def dt(x): return tuple(map(int,x.split('.')))
cty={}
def walk(b,e,k,d):
    for a,v in b:
        if not isinstance(v,list): continue
        if a[:2] in('e_','h_'): walk(v,a,k,d)
        elif a.startswith('k_'): walk(v,e,a,d)
        elif a.startswith('d_'): walk(v,e,k,a)
        elif a.startswith('c_'):
            p=[int(y) for x,w in v if x.startswith('b_') and isinstance(w,list) for z,y in w if z=='province']
            cty[a]=(e,k,d,p)
for f in sorted(glob.glob('common/landed_titles/*.txt')): walk(parse(rd(f)),None,None,None)
def load(pat,keyre,fields):
    h=collections.defaultdict(list)
    for f in sorted(glob.glob(pat)):
        for a,v in parse(rd(f)):
            if not re.match(keyre,a) or not isinstance(v,list): continue
            for x,w in v:
                if x in fields and not isinstance(w,list): h[a,x].append(((0,0,0),w,f))
                elif re.match(r'^-?\d+\.\d+\.\d+$',x) and isinstance(w,list):
                    for y,z in w:
                        if y in fields and not isinstance(z,list): h[a,y].append((dt(x),z,f))
    return h
def at(h,k,d):
    c=[(q,i,x,f) for i,(q,x,f) in enumerate(h.get(k,[])) if q<=d]
    return (max(c)[2],max(c)[3],max(c)[0]) if c else (None,None,None)
prov=load('history/provinces/*.txt',r'^\d+$',('culture','holding','religion','faith','rite'))
tit=load('history/titles/*.txt',r'^[ekdcbh]_',('holder','liege','government'))
def loc():
    L={}
    for r in ('localization/simp_chinese','localization/replace/simp_chinese','localization/simp_chinese/replace'):
        for f in glob.glob(r+'/**/*.yml',recursive=True):
            for m in re.finditer(r'(?m)^\s*([A-Za-z0-9_\.]+):\d*\s*"(.*)"',open(f,encoding='utf-8-sig',errors='replace').read()): L[m.group(1)]=m.group(2)
    return L
def chars():
    C={}
    for f in sorted(glob.glob('history/characters/*.txt')):
        for a,v in parse(rd(f)):
            if not isinstance(v,list): continue
            d={'file':os.path.basename(f)}
            for x,w in v:
                if x in('name','culture','dynasty','dynasty_house','father','religion') and not isinstance(w,list): d[x]=w.strip('"')
                elif re.match(r'^-?\d+\.\d+\.\d+$',x) and isinstance(w,list):
                    for y,z in w:
                        if y in('birth','death'): d[y]=x
                        elif y=='culture': d.setdefault('cc',[]).append((dt(x),z))
            C[a]=d
    return C
Y=[(22,11,13),(89,1,30),(160,1,26),(190,1,1),(218,1,1),(253,3,1),(263,9,20),(304,11,20),(346,12,10),(370,2,13),(404,3,24),(466,1,9),(528,5,18),(550,2,2),(580,6,23),(617,6,23),(867,1,1)]
def region():
    return [c for c,v in cty.items() if v[1] in('k_uuii_liangzhou','k_tuyuhun') or v[0]=='e_xiyu']
def cul(c,y):
    for p in cty[c][3]:
        x=at(prov,(str(p),'culture'),y)
        if x[0]: return x[0]
    return '-'
def up(c,y):
    """最高上君链：县的 liege 一层"""
    return at(tit,(c,'liege'),y)[0]
