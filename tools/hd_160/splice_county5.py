# -*- coding: utf-8 -*-
"""县上限 5 生成器的定点并回（2026-12-14，160 苍天已死剧本第一步；由 tools/hd_580/splice_county5.py 改造）。

tools/hd_county5/gen_county5.py 用 HD_COUNTY5_OUT 输出到临时目录，只并回 160 段：
  history/titles/zzzzz_hd_county5_titles.txt
      在「89.1.31 撤销」节之后、「218.1.1 开局」节之前插入新输出的「160.1.26 开局」「160.1.27 撤销」两节；
      89 两节保留旧文件原样（新输出的 89 两节与旧文件不同，是 county5 早已存在的基线漂移，22 节同样如此，与 160 无关，只报告）；
      89 的下一开局改成 160 只影响县令卒年，不影响头衔行。
  history/characters/zz_hd_county5_fill_characters.txt
      加新输出里的 hd_fill_c5_s160_* 人物（插在 s89 之后、s218 之前，与新输出的排列一致）；
      s89 县令：卒年上限从 184.1.1 前一日变为 160.1.25，只改卒年行（新旧两份同 ID 的卒年不同才改），其余逐字不动。
其余各节、其余人物逐字不动（脚本自检）。编码、换行符照旧文件。
用法：python -I -X utf8 tools/hd_160/splice_county5.py <HD_COUNTY5_OUT 目录> [--write]
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
NEW = sys.argv[1]
T = ROOT + '/history/titles/zzzzz_hd_county5_titles.txt'
C = ROOT + '/history/characters/zz_hd_county5_fill_characters.txt'
H89, H160, H218 = '######## 89.1.30 开局 ########', '######## 160.1.26 开局 ########', '######## 218.1.1 开局 ########'


def rd(p):
    raw = open(p, 'rb').read()
    return raw.decode('utf-8-sig').replace('\r\n', '\n'), ('\r\n' if b'\r\n' in raw else '\n'), raw.startswith(b'\xef\xbb\xbf')


old_t, nl_t, bom_t = rd(T)
new_t, _, _ = rd(NEW + '/zzzzz_hd_county5_titles.txt')
assert H160 not in old_t, '旧文件已有 160 段'
j = old_t.index(H218)
a, b = new_t.index(H160), new_t.index(H218)
sec89_old = old_t[old_t.index(H89):j]
sec89_new = new_t[new_t.index(H89):a]
print('89 两节新旧逐字相同：', sec89_old == sec89_new, '（不同则保留旧文件的 89 两节）')
out_t = old_t[:j] + new_t[a:b] + old_t[j:]
assert out_t.replace(new_t[a:b], '', 1) == old_t
# 其余各节（89 以前、218 以后）新旧逐字相同？（只报告：现产物可能有基线漂移）
print('89 以前各节新旧逐字相同：', old_t[:old_t.index(H89)] == new_t[:new_t.index(H89)])
print('218 以后各节新旧逐字相同：', old_t[j:] == new_t[b:])

old_c, nl_c, bom_c = rd(C)
new_c, _, _ = rd(NEW + '/zz_hd_county5_fill_characters.txt')
blk = re.compile(r'^(hd_fill_c5_(s\d+)_\w+) = \{\n.*?\n\}\n', re.S | re.M)
new_blocks = {m.group(1): m.group(0) for m in blk.finditer(new_c)}
assert not any(m.group(2) == 's160' for m in blk.finditer(old_c))
death_fix, gone = [], []


def sub(m):
    cid, tag, body = m.group(1), m.group(2), m.group(0)
    if tag == 's89':
        if cid not in new_blocks:
            gone.append(cid)
            od = re.search(r'^\t(\d+)\.(\d+)\.(\d+) = \{ death = yes \}$', body, re.M)
            assert tuple(map(int, od.groups())) < (160, 1, 26), ('新输出没有、卒年又不在 160 前的 s89 县令', cid)
            return body
        od = re.search(r'^\t([\d.]+) = \{ death = yes \}$', body, re.M)
        nd = re.search(r'^\t([\d.]+) = \{ death = yes \}$', new_blocks[cid], re.M)
        if od.group(1) != nd.group(1):
            death_fix.append((cid, od.group(1), nd.group(1)))
            return body.replace(od.group(0), nd.group(0))
    return body


out_c = blk.sub(sub, old_c)
added = ''.join(b_ for cid, b_ in new_blocks.items() if cid.startswith('hd_fill_c5_s160_'))
# 插在第一个 s218 块之前（新输出的排列：s89 之后、s218 之前）
m218 = re.search(r'(?m)^hd_fill_c5_s218_', out_c)
out_c = out_c[:m218.start()] + added + out_c[m218.start():]
print('新输出没有的旧 s89 县令（基线漂移，卒年本就在 160 前，不动）', len(gone))
print('titles: 新 160 段', new_t[a:b].count('\n'), '行')
print('chars: 加 s160', added.count('hd_fill_c5_s160_'), '人；s89 卒年改', len(death_fix), '人（共', sum(1 for k in new_blocks if k.startswith('hd_fill_c5_s89_')), '人）')
for x in death_fix[:8]:
    print('  卒年', x)
if '--write' in sys.argv:
    open(T, 'w', encoding='utf-8-sig' if bom_t else 'utf-8', newline=nl_t).write(out_t)
    open(C, 'w', encoding='utf-8-sig' if bom_c else 'utf-8', newline=nl_c).write(out_c)
    print('written')
