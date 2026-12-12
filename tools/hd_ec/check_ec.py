# -*- coding: utf-8 -*-
"""「帝国的危机」故事（hd_ec，通用骨架）静态自查。在 mod 根目录运行：python -X utf8 tools/hd_ec/check_ec.py

查：
  1. 新文件：花括号配平、UTF-8 BOM、无 CRLF
  2. 引用的 scripted effect / trigger / script value 都有定义（mod 或原版）；hd_ec_ 定义无重名
  3. 事件 ID 无重复；引用的 hd_ec.xxxx 事件都存在；on_action 引用都有定义
  4. 修正、好感修正、特质存在；故事里的修正、决议存在
  5. 故事 visualization 的每个 variable_name 都在 on_setup（hd_ec_setup_effect）里设过初值
  6. 本地化：事件标题/正文/选项、custom_tooltip、决议、修正、故事、计数条、数值涨跌提示、概念词条，简中、英文都有；
     本地化里的概念链接 [x|E] 都有定义
  7. 没有带 days / years 的全局变量；没有 create_dynamic_title；没有调用 hd_court_usurp_common_effect；没有 death =
  8. 改到的共用文件只有 hd_dc_kit_ten_effects.txt 一处（与改前副本逐行比对，副本路径用参数传入）
"""
import glob, os, re, sys, difflib

ROOT = os.getcwd()
VAN = r'D:/SteamLibrary/steamapps/common/Crusader Kings III/game'

NEW = [
    'common/story_cycles/zz_hd_ec_story.txt',
    'common/scripted_effects/zz_hd_ec_effects.txt',
    'common/scripted_triggers/zz_hd_ec_triggers.txt',
    'common/script_values/zz_hd_ec_values.txt',
    'common/modifiers/zz_hd_ec_modifiers.txt',
    'common/opinion_modifiers/zz_hd_ec_opinions.txt',
    'common/decisions/zz_hd_ec_decisions.txt',
    'common/on_action/zz_hd_ec_on_actions.txt',
    'common/game_concepts/zz_hd_ec_game_concepts.txt',
    'events/zz_hd_ec_events.txt',
]
LOC = [
    'localization/simp_chinese/zz_hd_ec_l_simp_chinese.yml',
    'localization/english/zz_hd_ec_l_english.yml',
]
SHARED = 'common/scripted_effects/hd_dc_kit_ten_effects.txt'

problems = 0


def bad(msg):
    global problems
    problems += 1
    print('  !!', msg)


def read(p):
    return open(p, 'rb').read().decode('utf-8-sig', errors='replace')


def strip(t):
    t = re.sub(r'#.*', '', t)
    return re.sub(r'"[^"\n]*"', '""', t)


def defs_in(globpat, roots):
    out = set()
    for r in roots:
        for f in glob.glob(os.path.join(r, globpat), recursive=True):
            for m in re.finditer(r'^([A-Za-z0-9_\.]+)\s*=\s*\{', strip(read(f)), re.M):
                out.add(m.group(1))
    return out


ROOTS = [ROOT, VAN]
print('== 1. 文件格式')
for f in NEW:
    if not os.path.exists(f):
        bad(f'缺文件 {f}')
        continue
    b = open(f, 'rb').read()
    if not b.startswith(b'\xef\xbb\xbf'):
        bad(f'{f} 没有 BOM')
    if b'\r\n' in b:
        bad(f'{f} 有 CRLF')
    t = strip(read(f))
    depth = 0
    for ch in t:
        if ch == '{':
            depth += 1
        elif ch == '}':
            depth -= 1
            if depth < 0:
                break
    if depth != 0:
        bad(f'{f} 花括号不配平（{depth}）')
for f in LOC:
    if not os.path.exists(f):
        bad(f'缺文件 {f}')
        continue
    if not open(f, 'rb').read().startswith(b'\xef\xbb\xbf'):
        bad(f'{f} 没有 BOM')

SRC = {f: strip(read(f)) for f in NEW if os.path.exists(f)}
ALL = '\n'.join(SRC.values())

print('== 2. 效果 / 触发器 / 数值')
EFF = defs_in('common/scripted_effects/*.txt', ROOTS)
TRG = defs_in('common/scripted_triggers/*.txt', ROOTS)
VAL = defs_in('common/script_values/*.txt', ROOTS)
own = collections = {}
for kind, pat in (('effect', 'common/scripted_effects/*.txt'), ('trigger', 'common/scripted_triggers/*.txt'), ('value', 'common/script_values/*.txt')):
    seen = {}
    for f in glob.glob(pat):
        for m in re.finditer(r'^(hd_ec_[A-Za-z0-9_]+)\s*=\s*\{', strip(read(f)), re.M):
            seen.setdefault(m.group(1), []).append(f)
    for k, v in seen.items():
        if len(v) > 1:
            bad(f'{kind} {k} 重复定义：{v}')
for m in sorted(set(re.findall(r'\b([a-z0-9_]+_effect)\s*=\s*(?:yes|\{)', ALL))):
    if '$' in m or m == 'triggered_effect':
        continue
    if m not in EFF:
        bad(f'未定义的效果 {m}')
for m in sorted(set(re.findall(r'\b([a-z0-9_]+_trigger)\s*=\s*(?:yes|no|\{)', ALL))):
    if m not in TRG:
        bad(f'未定义的触发器 {m}')
for m in sorted(set(re.findall(r'\b(hd_ec_[a-z0-9_]+_value)\b', ALL))):
    if m not in VAL:
        bad(f'未定义的数值 {m}')
# 带参数的效果名：hd_ec_story_shift_$DIR$_effect、hd_ec_$VALUE$_target_value
for d in ('up', 'down'):
    if f'hd_ec_story_shift_{d}_effect' not in EFF:
        bad(f'缺 hd_ec_story_shift_{d}_effect')
for v in ('court', 'unrest', 'fiscal', 'frontier'):
    if f'hd_ec_{v}_target_value' not in VAL:
        bad(f'缺 hd_ec_{v}_target_value')

print('== 3. 事件与 on_action')
ev = read('events/zz_hd_ec_events.txt')
ids = re.findall(r'^(hd_ec\.\d{4})\s*=\s*\{', strip(ev), re.M)
dup = {i for i in ids if ids.count(i) > 1}
if dup:
    bad(f'事件 ID 重复：{dup}')
idset = set(ids)
for m in sorted(set(re.findall(r'\b(hd_ec\.\d{4})\b', ALL))):
    if m not in idset:
        bad(f'引用了不存在的事件 {m}')
ONA = defs_in('common/on_action/*.txt', ROOTS)
for m in sorted(set(re.findall(r'on_action\s*=\s*([a-z0-9_]+)', ALL))):
    if m not in ONA:
        bad(f'未定义的 on_action {m}')

print('== 4. 修正、好感修正、特质、决议')
MOD = defs_in('common/modifiers/*.txt', ROOTS)
OPN = defs_in('common/opinion_modifiers/*.txt', ROOTS)
TRA = defs_in('common/traits/*.txt', ROOTS)
DEC = defs_in('common/decisions/**/*.txt', ROOTS)
for m in sorted(set(re.findall(r'\b(hd_ec_[a-z0-9_]+_modifier)\b', ALL.replace('$N$', 'N')))):
    if m.startswith('hd_ec_stage_N'):
        continue
    if m not in MOD:
        bad(f'未定义的修正 {m}')
for n in range(1, 6):
    if f'hd_ec_stage_{n}_modifier' not in MOD:
        bad(f'缺 hd_ec_stage_{n}_modifier')
for m in sorted(set(re.findall(r'modifier\s*=\s*([a-z0-9_]+_opinion)\b', ALL))):
    if m not in OPN:
        bad(f'未定义的好感修正 {m}')
for m in sorted(set(re.findall(r'has_trait\s*=\s*([a-z0-9_]+)', ALL))):
    if m not in TRA:
        bad(f'未定义的特质 {m}')
for m in sorted(set(re.findall(r'\b(hd_ec_[a-z0-9_]+_decision)\b', ALL))):
    if m not in DEC:
        bad(f'未定义的决议 {m}')

print('== 5. 计数条变量都有初值')
story = SRC['common/story_cycles/zz_hd_ec_story.txt']
setup = SRC['common/scripted_effects/zz_hd_ec_effects.txt']
mm = re.search(r'hd_ec_setup_effect\s*=\s*\{(.*?)\n\}', setup, re.S)
setup_body = mm.group(1) if mm else ''
for v in re.findall(r'variable_name\s*=\s*""', story):
    pass
for v in re.findall(r'variable_name\s*=\s*"?([a-z0-9_]+)', read('common/story_cycles/zz_hd_ec_story.txt')):
    if not re.search(r'name\s*=\s*' + v + r'\b', setup_body):
        bad(f'计数条变量 {v} 没在 hd_ec_setup_effect 里设初值')
if 'hd_ec_setup_effect = yes' not in story:
    bad('on_setup 没调 hd_ec_setup_effect')

print('== 6. 本地化')
LOCS = {}
for f in LOC:
    if os.path.exists(f):
        LOCS[f] = dict(re.findall(r'^\s*([A-Za-z0-9_\.\-]+):\d*\s*"(.*)"\s*$', read(f), re.M))
need = set()
for i in idset:
    if i == 'hd_ec.9980':
        continue
    need |= {i + '.t', i + '.desc'}
need |= set(re.findall(r'name\s*=\s*(hd_ec\.\d{4}\.[a-c])\b', ALL))
need |= set(re.findall(r'custom_tooltip\s*=\s*([A-Za-z0-9_\.]+)', ALL)) - {'hd_ec_$VALUE$_$DIR$_$N$_tt'}
need |= set(re.findall(r'text\s*=\s*([a-z0-9_\.]+_tt)\b', ALL))
need |= set(re.findall(r'(?:label|min_label|max_label|tooltip|custom_string_key)\s*=\s*"?([A-Za-z0-9_]+)', read('common/story_cycles/zz_hd_ec_story.txt')))
need |= {'story_hd_empire_crisis', 'story_hd_empire_crisis_desc'}
for d in DEC & set(re.findall(r'\b(hd_ec_[a-z0-9_]+_decision)\b', ALL)):
    need |= {d, d + '_desc', d + '_tooltip', d + '_confirm'}
for m in MOD:
    if m.startswith('hd_ec_'):
        need |= {m}
for v in ('court', 'unrest', 'fiscal', 'frontier'):
    need |= {f'game_concept_hd_ec_{v}', f'game_concept_hd_ec_{v}_desc'}
    for d in ('up', 'down'):
        for n in (3, 5, 8, 10, 15):
            need.add(f'hd_ec_{v}_{d}_{n}_tt')
# 选项里实际用到的 N 不在 3/5/8/10/15 之内会缺键
for v, d, n in re.findall(r'hd_ec_change_effect\s*=\s*\{\s*VALUE\s*=\s*(\w+)\s+DIR\s*=\s*(\w+)\s+N\s*=\s*(\w+)', ALL):
    need.add(f'hd_ec_{v}_{d}_{n}_tt')
CONCEPTS = defs_in('common/game_concepts/*.txt', ROOTS)
CON_ALIAS = set()
for r in ROOTS:
    for f in glob.glob(os.path.join(r, 'common/game_concepts/*.txt')):
        for a in re.findall(r'alias\s*=\s*\{([^}]*)\}', strip(read(f))):
            CON_ALIAS |= set(a.split())
for f, d in LOCS.items():
    for k in sorted(need):
        if k.endswith('_') or k.endswith('.'):
            continue
        if k not in d:
            bad(f'{f} 缺键 {k}')
    for k, v in d.items():
        for c in re.findall(r'\[([a-z0-9_]+)\|E\]', v):
            if c not in CONCEPTS and c not in CON_ALIAS:
                bad(f'{f} {k} 链接了不存在的概念 {c}')
        if v.count('#') and re.search(r'#[A-Za-z_]+(?! )', v.replace('#!', '')):
            pass

print('== 7. 硬规则')
for f, t in SRC.items():
    raw = read(f)
    for m in re.finditer(r'set_global_variable\s*=\s*\{[^}]*\b(days|years|months)\s*=', raw):
        bad(f'{f} 有带时限的全局变量')
    if 'create_dynamic_title' in t:
        bad(f'{f} 有 create_dynamic_title')
    if 'hd_court_usurp_common_effect' in t:
        bad(f'{f} 调了 hd_court_usurp_common_effect')
    if re.search(r'\bdeath\s*=', t):
        bad(f'{f} 有 death =')
    if re.search(r'\bcreate_title\b|landed_title\s*=\s*\{', t):
        bad(f'{f} 疑似新建头衔')

print('== 8. 共用文件改动')
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    a = read(sys.argv[1]).splitlines()
    b = read(SHARED).splitlines()
    diff = [l for l in difflib.unified_diff(a, b, 'before', 'after', lineterm='', n=0)]
    for l in diff:
        print('   ', l)
    added = {l[1:].strip() for l in diff if l.startswith('+') and not l.startswith('+++')}
    removed = [l for l in diff if l.startswith('-') and not l.startswith('---') and l[1:].strip() not in added]
    if removed:
        bad(f'{SHARED} 有删除行：{removed}')
else:
    print('   （未给改前副本，跳过）')

print(f'== 完成，问题 {problems} 处')
sys.exit(1 if problems else 0)
