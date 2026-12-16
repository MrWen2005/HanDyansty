# -*- coding: utf-8 -*-
"""第二轮：找出只被本轮删除定义用到的本地化键（各语言），--apply 时删除这些行。在 mod 根目录运行。"""
import os, re, sys, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ref_graph as rg
import fix_palace2_remove as f2

APPLY = '--apply' in sys.argv
sys.argv = [a for a in sys.argv if a != '--apply']
dead, g = f2.main()


def toks(nodes, out):
    for nd in nodes:
        for v in (nd.key, nd.val if isinstance(nd.val, str) else None):
            if v:
                out[v.strip('"')] += 1
        if isinstance(nd.val, list):
            toks(nd.val, out)


inside = collections.Counter()
for k in dead:
    for d in g.defs[k]:
        toks(d.body, inside)
# 本地化键表
KEY = re.compile(r'^\s*([\w.\-]+):\d*\s')
loc = collections.defaultdict(list)
for f in glob.glob('localization/**/*.yml', recursive=True):
    for i, line in enumerate(rg.read_text(f).split('\n'), 1):
        m = KEY.match(line)
        if m:
            loc[m.group(1)].append((f.replace('\\', '/'), i))
cand = [t for t in inside if t in loc]
# 全仓库脚本里的出现次数（去注释）
alltext = []
for f in glob.glob('common/**/*.txt', recursive=True) + glob.glob('events/**/*.txt', recursive=True) + glob.glob('gui/**/*.gui', recursive=True):
    alltext.append(re.sub(r'#[^\n]*', '', rg.read_text(f)))
alltext = '\n'.join(alltext)
loctext = '\n'.join(rg.read_text(f) for f in glob.glob('localization/**/*.yml', recursive=True))
drop = []
for t in sorted(cand):
    n_all = len(re.findall(r'(?<![\w.])' + re.escape(t) + r'(?![\w])', alltext))
    if n_all > inside[t]:
        continue
    if re.search(r'\$' + re.escape(t) + r'\$|\[' + re.escape(t), loctext):
        print('  留（本地化里被引用）', t)
        continue
    drop.append(t)
print('只被本轮删除定义用到的本地化键 %d 个：' % len(drop))
for t in drop:
    print('  ', t, loc[t])
if APPLY:
    byfile = collections.defaultdict(set)
    for t in drop:
        for f, i in loc[t]:
            byfile[f].add(t)
    for f, keys in sorted(byfile.items()):
        raw = open(f, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf')
        lines = raw.decode('utf-8-sig').splitlines(keepends=True)
        keep = [l for l in lines if not (KEY.match(l) and KEY.match(l).group(1) in keys)]
        open(f, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + ''.join(keep).encode('utf-8'))
        print('本地化 %s 删 %d 行' % (f, len(lines) - len(keep)))
