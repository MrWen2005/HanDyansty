import re,glob,collections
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
cty={} # county->(kingdom,duchy,[prov])
def walk(b,k,d):
    for a,v in b:
        if not isinstance(v,list): continue
        if a[:2] in('e_','h_'): walk(v,k,d)
        elif a.startswith('k_'): walk(v,a,d)
        elif a.startswith('d_'): walk(v,k,a)
        elif a.startswith('c_'):
            p=[int(y) for x,w in v if x.startswith('b_') and isinstance(w,list) for z,y in w if z=='province']
            cty[a]=(k,d,p)
for f in sorted(glob.glob('common/landed_titles/*.txt')): walk(parse(rd(f)),None,None)
hist=collections.defaultdict(list)
for f in sorted(glob.glob('history/provinces/*.txt')):
    for a,v in parse(rd(f)):
        if not a.isdigit() or not isinstance(v,list): continue
        for x,w in v:
            if x=='culture': hist[int(a)].append(((0,0,0),w))
            elif re.match(r'^\d+\.\d+\.\d+$',x) and isinstance(w,list):
                for y,z in w:
                    if y=='culture': hist[int(a)].append((tuple(map(int,x.split('.'))),z))
def cul(c,yr):
    for p in cty[c][2]:
        h=[(d,i,x) for i,(d,x) in enumerate(hist[p]) if d<=(yr,12,31)]
        if h: return max(h)[2]
    return '-'
ks=collections.Counter(v[0] for v in cty.values())
print([ (k,n) for k,n in ks.items() if k and re.search('youzhou|woju|gogur|balhae|bohai|shuai|song|fuyu|khitan|luzhen',k)])
Y=[22,89,160,190,218,253,263,304,370,404,466,617,867]
D=['d_woju','d_BAL_buyeo','d_fuyu','d_lelang','d_daifang','d_daifangjun','d_liaodong','d_xuantu','d_changli','d_liaoxi','d_lelang_gaojuli']
for d in D:
    cs=[c for c,v in cty.items() if v[1]==d]
    print('##',d,cty[cs[0]][0] if cs else '',len(cs),cs)
    for y in Y: print('  ',y,dict(collections.Counter(cul(c,y) for c in cs)))
for k in ['k_uuii_youzhou','k_uuii_goguryeo_region']:
    cs=[c for c,v in cty.items() if v[0]==k]
    for y in (253,867): print(k,len(cs),y,dict(collections.Counter(cul(c,y) for c in cs)))
