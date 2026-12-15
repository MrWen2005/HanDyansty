import sys,pickle,collections,re
R="E:/documents/Paradox Interactive/Crusader Kings III/mod/HanDyansty"
sys.path.insert(0,R+"/tools/hd_160"); sys.path.insert(0,R+"/tools/hd190")
from geo import load_titles,load_zh
parent,tier,capital,landless=load_titles(R+"/common/landed_titles")
zh=load_zh(); o=pickle.load(open("own.pkl","rb"))
kids=collections.defaultdict(list)
for c,p in parent.items(): kids[p].append(c)
want=sys.argv[1:]
for d,n in zh.items():
    if d.startswith('d_') and any(w in n for w in want):
        cs=[c for c in kids.get(d,[]) if c.startswith('c_')]
        print(d,n,"capital",capital.get(d),[(c,zh.get(c,''),o['chains'].get(c)) for c in cs])
