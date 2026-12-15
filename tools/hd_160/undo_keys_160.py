# -*- coding: utf-8 -*-
"""160 撤销键清单（2026-12-14，由 tools/hd_580/undo_keys_580.py 改造）：列出 160 三个头衔文件写过的每个 holder / liege / government 键，分三类：
  A. 160.1.25 无值（「原来没有」）的键：holder 撤销写 0；liege / government 必须在 (160.1.27, 184.1.1] 有同键条目（生成器已断言）
  B. (160.1.27, 184.1.1] 没有同键条目、只靠撤销写回的键（184 底板读到的是撤销写回值）
  C. (160.1.27, 184.1.1] 有同键条目覆盖的键
与 580 的不同：「下一个覆盖者」不是单个文件，而是全部文件里日期在 (160.1.27, 184.1.1] 的条目，用 load_hist 读（含多行块）。
另核：撤销写回值是否逐字等于 160.1.25 的有效值。
用法：python -I -X utf8 tools/hd_160/undo_keys_160.py  → tools/hd_160/undo_keys_160_report.txt"""
import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from geo import ROOT, load_hist, val, load_zh
T = os.path.join(ROOT, 'history', 'titles')
OWN = ('zz_hd_160_titles.txt', 'zz_hd_160_undo.txt', 'zz_hd_160_special_titles.txt')
PRE, D, UND, NEXT = (160, 1, 25), (160, 1, 26), (160, 1, 27), (184, 1, 1)
zh = load_zh()
mine = load_hist(T, skip=tuple(f for f in os.listdir(T) if f not in OWN))
other = load_hist(T, skip=OWN)
w = {t: {k: [e for e in lst if e[0] == D] for k, lst in d.items()} for t, d in mine.items()}
u = {t: {k: [e for e in lst if e[0] == UND] for k, lst in d.items()} for t, d in mine.items()}
A, B, C, bad, same = [], [], [], [], []
nw = 0
for t, d in w.items():
    for k, es in d.items():
        if not es:
            continue
        nw += 1
        v = es[-1][2]
        pv = val(other, t, k, PRE)
        uv = u.get(t, {}).get(k)
        uv = uv[-1][2] if uv else None
        later = any(UND < e[0] <= NEXT for e in other.get(t, {}).get(k, ()))
        if pv is None:
            A.append((t, k, v, uv, later))
            if k == 'holder' and uv != '0':
                bad.append((t, k, '无原值的 holder 撤销应写 0', uv))
            if k != 'holder' and not later:
                bad.append((t, k, '无原值、184.1.1 前也无人覆盖', uv))
        elif uv is None and v == pv:
            same.append((t, k, v))
        elif uv != pv:
            bad.append((t, k, f'撤销写回 {uv} ≠ 160.1.25 有效值 {pv}', uv))
        (C if later else B).append((t, k, v, uv))
out = [f'160 三个文件在 160.1.26 写了 {len(w)} 个头衔、{nw} 个 holder/liege/government 键。', '']
out.append(f'== 撤销值核对：不符 {len(bad)} ==')
out += [f'{t} {k}: {why}' for t, k, why, _ in bad]
out.append(f'（另有 {len(same)} 个键撤销未写、但 160 写的值与 160.1.25 有效值相同，等于未改：' + '；'.join(f'{t} {k} = {v}' for t, k, v in same) + '）')
out.append('')
out.append(f'== A. 160.1.25 无值（原来没有）的键 {len(A)} 个 ==')
for t, k, v, uv, c in A:
    out.append(f'{t}（{zh.get(t, "")}） {k} = {v} → 撤销写 {uv}；(160.1.27, 184.1.1] 同键覆盖：{"是" if c else "否（holder = 0 与无条目等价）"}')
out.append('')
out.append(f'== B. (160.1.27, 184.1.1] 无同键条目、只靠撤销写回的键 {len(B)} 个（184 底板读到撤销写回值，与改动前相同） ==')
out.append('按键：' + '、'.join(f'{k} {n}' for k, n in collections.Counter(x[1] for x in B).items()))
out.append('按级别：' + '、'.join(f'{k} {n}' for k, n in sorted(collections.Counter(x[0][0] for x in B).items())))
for t, k, v, uv in B:
    if not t.startswith('c_'):
        out.append(f'{t}（{zh.get(t, "")}） {k}: 160 = {v} → 撤销 = {uv}')
out.append(f'（县级 {sum(1 for x in B if x[0].startswith("c_"))} 个键从略）')
out.append('')
out.append(f'== C. (160.1.27, 184.1.1] 同键覆盖的键 {len(C)} 个 ==')
out.append('按键：' + '、'.join(f'{k} {n}' for k, n in collections.Counter(x[1] for x in C).items()))
open(os.path.join(HERE, 'undo_keys_160_report.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(out[0], 'bad', len(bad), 'A', len(A), 'B', len(B), 'C', len(C))
