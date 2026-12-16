# -*- coding: utf-8 -*-
"""160 误触发清理（实施记录 7）：删除灵帝驾崩→董卓入京→废立→讨董旧链的死代码。在 mod 根目录运行：
    python -X utf8 tools/hd_160/fix_palace_remove.py

只删整块定义（连同紧贴其上的注释行），保留文件原有 BOM 与换行符。可重复运行（已删的块会跳过）。
删除清单与理由见 docs/160剧本_实施记录_7_误触发旧脚本清理.md。
"""
import os, re, sys

ROOT = os.getcwd()

# 文件 -> 要删的顶层块名
BLOCKS = {
    'common/on_action/zz_hd_palace_crisis_on_actions.txt': ['hd_palace_crisis_on_death'],
    'common/scripted_effects/zz_hd_palace_crisis_effects.txt': [
        'hd_force_start_palace_crisis_effect', 'hd_try_start_palace_crisis_effect',
        'hd_force_dong_celestial_effect', 'hd_force_dong_regency_effect',
        'hd_palace_purge_effect', 'hd_dong_lock_succession_effect',
    ],
    'events/zz_hd_palace_crisis_events.txt': [
        'hd_palace_crisis.0001', 'hd_palace_crisis.0002', 'hd_palace_crisis.0003', 'hd_palace_crisis.0004',
        'hd_palace_crisis.0005', 'hd_palace_crisis.0006', 'hd_palace_crisis.0007', 'hd_palace_crisis.0090',
        'hd_palace_crisis.0015', 'hd_palace_crisis.0020', 'hd_palace_crisis.0021', 'hd_palace_crisis.0022',
        'hd_palace_crisis.0016',
    ],
    'events/zz_hd_anti_regent_events.txt': ['hd_anti_regent.0091'],
    'events/zz_hd_world_news_events.txt': ['hd_world_news.0002', 'hd_world_news.0003', 'hd_world_news.0004'],
    'common/scripted_effects/zz_hd184r_dong_effects.txt': [
        'hd184r_meiguo_create_effect', 'hd184r_meiguo_add_bingzhou_effect',
        'hd184r_mei_move_dejure_effect', 'hd184r_mei_drop_kingdom_effect',
    ],
    'common/scripted_effects/zzzzzz_hds_core_effects.txt': ['hds_dong_arrived_effect'],
}

# 整个文件只剩死代码：删文件
DELETE_FILES = [
    'common/scripted_triggers/zz_hd_palace_crisis_triggers.txt',
    'common/scripted_effects/zz_hd_dong_arrival_liangzhou_effects.txt',
]

# 本地化：文件 -> 要删的键（前缀匹配整键名）
LOC_KEY_RE = re.compile(
    r'^\s*(hd_palace_crisis\.00(?:01|02|03|04|05|07|15|16|21|22)\.[\w.]+'
    r'|hd_world_news\.000[234]\.[\w.]+'
    r'|hd184r_meiguo_name(?:_adj)?)\s*:')
LOC_FILES = [
    'localization/simp_chinese/zz_hd_palace_crisis_l_simp_chinese.yml',
    'localization/english/zz_hd_palace_crisis_l_english.yml',
    'localization/japanese/zz_hd_palace_crisis_l_japanese.yml',
    'localization/korean/zz_hd_palace_crisis_l_korean.yml',
    'localization/simp_chinese/zz_hd_world_news_l_simp_chinese.yml',
    'localization/english/zz_hd_english_completion_news_names_l_english.yml',
    'localization/simp_chinese/zz_hd184r_l_simp_chinese.yml',
    'localization/english/zz_tr_hd184r_l_english.yml',
]


def split_lines(text):
    """按行切分且保留行尾。"""
    return text.splitlines(keepends=True)


def code_part(line):
    out, q = [], False
    for ch in line:
        if ch == '"':
            q = not q
        if ch == '#' and not q:
            break
        out.append(ch)
    return ''.join(out)


def remove_block(lines, name):
    pat = re.compile(r'^' + re.escape(name) + r'\s*=\s*\{')
    start = None
    for i, l in enumerate(lines):
        if pat.match(l.lstrip('﻿')):
            start = i
            break
    if start is None:
        return lines, False
    depth, end = 0, None
    for j in range(start, len(lines)):
        c = code_part(lines[j])
        depth += c.count('{') - c.count('}')
        if depth <= 0 and '{' in code_part(''.join(lines[start:j + 1])):
            end = j
            break
    if end is None:
        raise SystemExit('unbalanced block %s' % name)
    # 紧贴在上方的注释行一并删除（遇空行或代码行停）
    s = start
    while s > 0 and lines[s - 1].strip().startswith('#') and not lines[s - 1].startswith('﻿'):
        s -= 1
    e = end + 1
    # 吃掉块后一个空行，避免留下双空行
    if e < len(lines) and lines[e].strip() == '' and (s == 0 or lines[s - 1].strip() == ''):
        e += 1
    return lines[:s] + lines[e:], True


def main():
    for rel, names in BLOCKS.items():
        p = os.path.join(ROOT, rel)
        raw = open(p, 'rb').read()
        bom = raw.startswith(b'\xef\xbb\xbf')
        text = raw.decode('utf-8-sig')
        lines = split_lines(text)
        for n in names:
            lines, ok = remove_block(lines, n)
            print(('删 ' if ok else '跳过（已无）') + rel + ' :: ' + n)
        out = ''.join(lines).encode('utf-8')
        open(p, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + out)
    for rel in DELETE_FILES:
        p = os.path.join(ROOT, rel)
        if os.path.exists(p):
            os.remove(p)
            print('删文件 ' + rel)
    for rel in LOC_FILES:
        p = os.path.join(ROOT, rel)
        raw = open(p, 'rb').read()
        bom = raw.startswith(b'\xef\xbb\xbf')
        lines = split_lines(raw.decode('utf-8-sig'))
        keep = [l for l in lines if not LOC_KEY_RE.match(l)]
        print('本地化 %s 删 %d 行' % (rel, len(lines) - len(keep)))
        open(p, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + ''.join(keep).encode('utf-8'))


if __name__ == '__main__':
    main()
