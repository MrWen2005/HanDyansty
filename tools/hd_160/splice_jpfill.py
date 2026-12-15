# -*- coding: utf-8 -*-
"""把 gen_jpfill（含 160）临时输出里的 160 部分插进现有 jpfill 产物，其余开局逐字不动（由 tools/hd_580/splice_jpfill.py 改造，2026-12-14）。
160 每个头衔两行：160.1.26 开局行、160.1.27 撤销行（写回本脚本 89 的同一条目），插在块内第一个晚于 160.1.27 的日期之前。
人物：临时输出的「# ---- 160 开局」整节插在「# ---- 190 开局」之前。另核对：临时输出去掉 160 部分后与现产物逐字相同。
用法：python -X utf8 tools/hd_160/splice_jpfill.py <临时目录> [--write]"""
import re, sys
TMP = sys.argv[1]; WRITE = '--write' in sys.argv
OT = 'history/titles/zz_hd_nbc_jpfill_titles.txt'
OC = 'history/characters/zz_hd_nbc_jpfill_characters.txt'
P = ('\t160.1.26', '\t160.1.27')

def rd(p):
    raw = open(p, 'rb').read()
    return raw.decode('utf-8-sig').replace('\r\n', '\n'), raw.startswith(b'\xef\xbb\xbf'), b'\r\n' in raw

def dkey(l):
    m = re.match(r'\t(\d+)\.(\d+)\.(\d+) = ', l)
    return tuple(map(int, m.groups())) if m else None

old, bom, crlf = rd(OT); new = rd(TMP + '/zz_hd_nbc_jpfill_titles.txt')[0]
assert '\t160.1.26' not in old, '现产物已有 160 行'
ins = {}; cur = None
for l in new.split('\n'):
    m = re.match(r'^(\S+) = \{', l)
    if m: cur = m.group(1)
    elif l.startswith(P): ins.setdefault(cur, []).append(l)
out = []; cur = None; done = set()
for l in old.split('\n'):
    m = re.match(r'^(\S+) = \{', l)
    if m: cur = m.group(1)
    k = dkey(l)
    if cur in ins and cur not in done and (l == '}' or (k and k > (160, 1, 27))):
        out += ins[cur]; done.add(cur)
    out.append(l)
print('头衔 160 块', len(ins), '插入', len(done), '未插', set(ins) - done, '行数', sum(len(v) for v in ins.values()))
assert [x for x in out if not x.startswith(P)] == old.split('\n')
assert [x for x in new.split('\n') if not x.startswith(P)] == old.split('\n'), '临时输出去掉 160 后与现产物不同'
assert '\n'.join(out) == new, '并回结果与临时输出不一致'
oc, cbom, ccrlf = rd(OC); nc = rd(TMP + '/zz_hd_nbc_jpfill_characters.txt')[0]
assert '# ---- 160 开局' not in oc
sec = re.search(r'(?ms)^# ---- 160 开局.*?(?=^# ---- 190 开局)', nc).group(0)
i = oc.index('# ---- 190 开局'); oc2 = oc[:i] + sec + oc[i:]
assert oc2 == nc, '人物：并回结果与临时输出不一致'
print('人物 160 块', len(re.findall(r'(?m)^hd_jpfill_160_\S+ = \{', sec)))
if WRITE:
    nl = '\r\n' if crlf else '\n'
    open(OT, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + '\n'.join(out).replace('\n', nl).encode())
    open(OC, 'wb').write((b'\xef\xbb\xbf' if cbom else b'') + (oc2.replace('\n', '\r\n') if ccrlf else oc2).encode())
    print('已写入')
