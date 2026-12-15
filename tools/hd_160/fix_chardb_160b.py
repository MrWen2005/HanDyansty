# -*- coding: utf-8 -*-
"""160 人物库修订补充（2026-12-14）：屠特若尸逐就单于 xiongnu_liu_001 加父亲 = 新建的居车儿 hd_160_ju_che_er
（《后汉书·南匈奴列传》：单于居车儿立二十五年薨，子某立，是为屠特若尸逐就单于）。原值不符即停。
用法：python -X utf8 tools/hd_160/fix_chardb_160b.py [--write]"""
import os, sys, re
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
f = os.path.join(ROOT, 'history', 'characters', '01_shiliuguozhu.txt')
raw = open(f, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf'); t = raw.decode('utf-8-sig')
old = 'xiongnu_liu_001 = {#屠特若尸逐就单于\n\tname = "Tute_Ruoshizhujiu_5C60_7279_82E5_5C38_9010_5C31"\n\ttrait = historical_character\n\tdynasty_house = xiongnu_liu\n'
nl = '\r\n' if '\r\n' in t[:5000] else '\n'
old = old.replace('\n', nl)
assert t.count(old) == 1, t.count(old)
assert 'father' not in t[t.index(old):t.index(old) + 400].split('}')[0]
new = old + '\tfather = hd_160_ju_che_er # 2026-12-14 160 剧本加：居车儿之子' + nl
t = t.replace(old, new)
print('xiongnu_liu_001 加 father = hd_160_ju_che_er')
if '--write' in sys.argv:
    open(f, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + t.encode('utf-8')); print('已写入', f)
