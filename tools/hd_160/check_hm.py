# -*- coding: utf-8 -*-
"""160 剧本「帝国的危机」第二层：汉末专属事件（hd_hm_）静态自查。在 mod 根目录运行：python -X utf8 tools/hd_160/check_hm.py

查：
  1. 新文件：BOM、无 CRLF、花括号配平
  2. 引用的 scripted effect / trigger / script value / scripted modifier 都有定义（mod 或原版）；hd_hm_ 定义无重名
  3. 事件 ID 无重复；引用的 hd_hm.xxxx 都存在；事件池里的事件都存在；on_action 有定义；
     hd_hm on_action 与决议都带 160 闸门；决议写了 ai_check_interval；
     抽签池里的事件 trigger 都判 hd_hm_valid_trigger；一次性事件判的旗标键与设的旗标键一致
  4. 引用的人物存在（character:x、ID = x）；禁用同名异人 character:wang_fu、character:liu_tao；
     头衔、特质、好感修正、故事、游戏规则存在
  5. 数值推拉：hd_ec_change_effect 的 VALUE / DIR / N 合法（N 只取 3/5/8/10/15）；hd_hm_party_effect 的 G / TT 合法
  6. 本地化：事件标题/正文/选项（含 triggered_desc 各段）、custom_tooltip、决议四段、军队名，简中与英文都有；
     链接的概念存在；hd_hm_party_effect 用到的 hd_party_tt_<G>_<TT> 在两种语言都有
  7. 禁用写法：create_dynamic_title、create_title、death =、kill、带 days/years/months 的全局变量、hd_court_usurp_common_effect
  8. 没有改动共用文件：hd_hm 的东西都在新文件里（git 未跟踪），骨架与张角线文件里没有 hd_hm_ 的定义
"""
import glob, os, re, subprocess, sys

ROOT = os.getcwd()
VAN = r'D:/SteamLibrary/steamapps/common/Crusader Kings III/game'

NEW = [
    'common/scripted_effects/zz_hd_hm_effects.txt',
    'common/scripted_triggers/zz_hd_hm_triggers.txt',
    'common/script_values/zz_hd_hm_values.txt',
    'common/scripted_modifiers/zz_hd_hm_scripted_modifiers.txt',
    'common/decisions/zz_hd_hm_decisions.txt',
    'common/on_action/zz_hd_hm_on_actions.txt',
    'events/zz_hd_hm_events.txt',
]
LOC = [
    'localization/simp_chinese/zz_hd_hm_l_simp_chinese.yml',
    'localization/english/zz_hd_hm_l_english.yml',
]
PARTY_LOC = {
    'localization/simp_chinese/zz_hd_hm_l_simp_chinese.yml': 'localization/simp_chinese/hd_party_l_simp_chinese.yml',
    'localization/english/zz_hd_hm_l_english.yml': 'localization/english/zz_tr_hd_party_l_english.yml',
}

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


def balance(t):
    d = 0
    for ch in t:
        if ch == '{':
            d += 1
        elif ch == '}':
            d -= 1
            if d < 0:
                return d
    return d


def defs_in(globpat, roots, prefix=r'[A-Za-z0-9_\.]+'):
    out = set()
    for r in roots:
        for f in glob.glob(os.path.join(r, globpat), recursive=True):
            for m in re.finditer(r'^(' + prefix + r')\s*=\s*\{', strip(read(f)), re.M):
                out.add(m.group(1))
    return out


def defs_any(globpat, roots):
    out = set()
    for r in roots:
        for f in glob.glob(os.path.join(r, globpat), recursive=True):
            for m in re.finditer(r'^([A-Za-z0-9_\.@]+)\s*=', strip(read(f)), re.M):
                out.add(m.group(1))
    return out


def block(text, name):
    m = re.search(r'^' + re.escape(name) + r'\s*=\s*\{', text, re.M)
    if not m:
        return None
    i = m.end()
    d = 1
    while d and i < len(text):
        if text[i] == '{':
            d += 1
        elif text[i] == '}':
            d -= 1
        i += 1
    return text[m.end():i - 1]


def sub_block(text, key, top=False):
    if top:
        m = re.search(r'(?m)^\t' + re.escape(key) + r'\s*=\s*\{', text)
    else:
        m = re.search(r'\b' + re.escape(key) + r'\s*=\s*\{', text)
    if not m:
        return None
    i = m.end()
    d = 1
    while d and i < len(text):
        if text[i] == '{':
            d += 1
        elif text[i] == '}':
            d -= 1
        i += 1
    return text[m.end():i - 1]


ROOTS = [ROOT, VAN]

print('== 1. 文件格式')
for f in NEW + LOC:
    if not os.path.exists(f):
        bad(f'缺文件 {f}')
        continue
    b = open(f, 'rb').read()
    if not b.startswith(b'\xef\xbb\xbf'):
        bad(f'{f} 没有 BOM')
    if b'\r\n' in b:
        bad(f'{f} 有 CRLF')
    if f.endswith('.txt'):
        d = balance(strip(read(f)))
        if d != 0:
            bad(f'{f} 花括号不配平（{d}）')

SRC = {f: strip(read(f)) for f in NEW if os.path.exists(f)}
ALL = '\n'.join(SRC.values())
EV = SRC['events/zz_hd_hm_events.txt']

print('== 2. 效果 / 触发器 / 数值 / 修正器')
EFF = defs_in('common/scripted_effects/*.txt', ROOTS)
TRG = defs_in('common/scripted_triggers/*.txt', ROOTS)
VAL = defs_any('common/script_values/*.txt', ROOTS)
SMOD = defs_in('common/scripted_modifiers/*.txt', ROOTS)
for kind, pat in (('effect', 'common/scripted_effects/*.txt'), ('trigger', 'common/scripted_triggers/*.txt'),
                  ('value', 'common/script_values/*.txt'), ('scripted_modifier', 'common/scripted_modifiers/*.txt')):
    seen = {}
    for f in glob.glob(pat):
        for m in re.finditer(r'^(hd_hm_[A-Za-z0-9_]+)\s*=', strip(read(f)), re.M):
            seen.setdefault(m.group(1), []).append(f)
    for k, v in seen.items():
        if len(v) > 1:
            bad(f'{kind} {k} 重复定义：{v}')
for m in sorted(set(re.findall(r'\b([a-z0-9_$A-Z]+_effect)\s*=\s*(?:yes|\{)', ALL))):
    if m == 'triggered_effect' or '$' in m:
        continue
    if m not in EFF:
        bad(f'未定义的效果 {m}')
for m in sorted(set(re.findall(r'\b([a-z0-9_]+_trigger)\s*=\s*(?:yes|no|\{)', ALL))):
    if m not in TRG:
        bad(f'未定义的触发器 {m}')
for m in sorted(set(re.findall(r'\b(hd_[a-z0-9_]+_value)\b', ALL))):
    if m not in VAL:
        bad(f'未定义的数值 {m}')
for m in sorted(set(re.findall(r'=\s*((?:minor|medium|major)_[a-z_]+)\b', ALL))):
    if m not in VAL:
        bad(f'未定义的原版数值 {m}')
for m in sorted(set(re.findall(r'\b(hd_hm_[a-z0-9_]+_modifier)\s*=\s*yes', ALL))):
    if m not in SMOD:
        bad(f'未定义的 scripted modifier {m}')
# 带参数的效果 / 触发器：参数在 hd_hm 自己的定义里写到了的，展开后的名字也要存在
for m in re.findall(r'hd_party_tt_\$G\$_\$TT\$', ALL):
    pass

print('== 3. 事件与 on_action、决议')
ids = re.findall(r'^(hd_hm\.\d{4})\s*=\s*\{', EV, re.M)
dup = {i for i in ids if ids.count(i) > 1}
if dup:
    bad(f'事件 ID 重复：{dup}')
idset = set(ids)
for m in sorted(set(re.findall(r'\b(hd_hm\.\d{4})\b', ALL))):
    if m not in idset:
        bad(f'引用了不存在的事件 {m}')
print(f'   事件 {len(ids)} 个')
ONA = defs_in('common/on_action/*.txt', ROOTS)
for m in re.findall(r'on_actions\s*=\s*\{\s*([a-z0-9_ ]+)\}', ALL):
    for o in m.split():
        if o not in ONA:
            bad(f'未定义的 on_action {o}')
for m in re.findall(r'on_action\s*=\s*([a-z0-9_]+)', ALL):
    if m not in ONA:
        bad(f'未定义的 on_action {m}')
ona = SRC['common/on_action/zz_hd_hm_on_actions.txt']
for name in re.findall(r'^(hd_hm_[a-z_]+)\s*=\s*\{', ona, re.M):
    body = block(ona, name)
    trig = sub_block(body, 'trigger')
    if not trig or 'game_start_date = 160.1.26' not in trig:
        bad(f'on_action {name} 的 trigger 没有 160 闸门')
pool = block(ona, 'hd_hm_event_pulse')
pool_ids = re.findall(r'\d+\s*=\s*(hd_hm\.\d{4})', pool or '')
for e in pool_ids:
    if e not in idset:
        bad(f'事件池里的 {e} 不存在')
    body = block(EV, e) or ''
    trig = sub_block(body, 'trigger', True) or ''
    if 'hd_hm_valid_trigger = yes' not in trig:
        bad(f'{e} 在抽签池里，但 trigger 没判 hd_hm_valid_trigger')
# 一次性旗标：trigger 判的键 = immediate 或选项里设的键
for e in ids:
    body = block(EV, e) or ''
    trig = sub_block(body, 'trigger', True) or ''
    for k in re.findall(r'hd_hm_once_trigger\s*=\s*\{\s*K\s*=\s*(\w+)', trig):
        if not re.search(r'hd_hm_done_effect\s*=\s*\{\s*K\s*=\s*' + k + r'\b', body):
            bad(f'{e} 判了一次性旗标 {k}，但事件里没设')
    for k in re.findall(r'hd_hm_next_ok_trigger\s*=\s*\{\s*K\s*=\s*(\w+)', trig):
        if not re.search(r'hd_hm_next_effect\s*=\s*\{\s*K\s*=\s*' + k + r'\b', body):
            bad(f'{e} 判了冷却 {k}，但事件里没设')
    # 每个选项都要有 ai_chance；多选项事件的电脑倾向必须有一个史实选项
    opts = []
    for m in re.finditer(r'\boption\s*=\s*\{', body):
        i = m.end(); d = 1
        while d:
            if body[i] == '{':
                d += 1
            elif body[i] == '}':
                d -= 1
            i += 1
        opts.append(body[m.end():i - 1])
    if not opts:
        bad(f'{e} 没有选项')
    for o in opts:
        if 'ai_chance' not in o:
            bad(f'{e} 有选项没写 ai_chance')
    if len(opts) > 1 and not any('trigger' in o.split('ai_chance')[0][:200] for o in opts):
        if sum('hd_hm_ai_hist_modifier' in o for o in opts) != 1:
            bad(f'{e} 的史实选项不是恰好一个')
dec = SRC['common/decisions/zz_hd_hm_decisions.txt']
for name in re.findall(r'^(hd_hm_[a-z_]+_decision)\s*=\s*\{', dec, re.M):
    body = block(dec, name)
    shown = sub_block(body, 'is_shown') or ''
    if 'game_start_date = 160.1.26' not in shown:
        bad(f'决议 {name} 的 is_shown 没有 160 闸门')
    if 'ai_check_interval' not in body:
        bad(f'决议 {name} 没写 ai_check_interval')

print('== 4. 人物 / 头衔 / 特质 / 好感 / 故事 / 规则')
CHARS = set()
for f in glob.glob('history/characters/**/*.txt', recursive=True):
    CHARS |= set(re.findall(r'^\s*([A-Za-z0-9_]+)\s*=\s*\{', strip(read(f)), re.M))
used_chars = set(re.findall(r'character:([A-Za-z0-9_]+)', ALL)) | set(re.findall(r'\bID\s*=\s*([A-Za-z0-9_]+)', ALL))
for c in sorted(used_chars):
    if c.startswith('$'):
        continue
    if c not in CHARS:
        bad(f'人物不存在 {c}')
for c in ('wang_fu', 'liu_tao'):
    if re.search(r'character:' + c + r'\b', ALL) or re.search(r'\bID\s*=\s*' + c + r'\b', ALL):
        bad(f'用了同名异人 {c}（库里的 {c} 不是汉末那位）')
# 160 年以后出生的人不能用 character: 直接取
births = {}
for f in glob.glob('history/characters/**/*.txt', recursive=True):
    t = read(f)
    for m in re.finditer(r'^\s*([A-Za-z0-9_]+)\s*=\s*\{(.*?)^\}', t, re.M | re.S):
        if m.group(1) in used_chars and m.group(1) not in births:
            b = re.search(r'(\d+)\.\d+\.\d+\s*=\s*\{\s*birth', m.group(2))
            if b:
                births[m.group(1)] = int(b.group(1))
for c, y in sorted(births.items()):
    if y > 160:
        bad(f'{c} 生于 {y} 年，160 开局下 character:{c} 取不到，须用 hd_160_hb_p_ 指针')
print('   引用的史实人物：', ', '.join(f'{c}({births.get(c, "?")})' for c in sorted(used_chars)))
TITLES = set()
for r in ROOTS:
    for f in glob.glob(os.path.join(r, 'common/landed_titles/*.txt')):
        TITLES |= set(re.findall(r'\b([hekdcb]_[A-Za-z0-9_]+)\s*=\s*\{', strip(read(f))))
for t in sorted(set(re.findall(r'title:([hekdcb]_[A-Za-z0-9_]+)', ALL))):
    if t not in TITLES:
        bad(f'头衔不存在 {t}')
TRA = defs_in('common/traits/*.txt', ROOTS)
for m in sorted(set(re.findall(r'(?:has_trait|add_trait)\s*=\s*([a-z0-9_]+)', ALL))):
    if m not in TRA:
        bad(f'未定义的特质 {m}')
OPN = defs_in('common/opinion_modifiers/*.txt', ROOTS)
for m in sorted(set(re.findall(r'modifier\s*=\s*([a-z0-9_]+_opinion)\b', ALL))):
    if m not in OPN:
        bad(f'未定义的好感修正 {m}')
MOD = defs_in('common/modifiers/*.txt', ROOTS)
for m in sorted(set(re.findall(r'(?:add_character_modifier|has_character_modifier|remove_character_modifier)\s*=\s*\{?\s*(?:modifier\s*=\s*)?([a-z0-9_]+)', ALL))):
    if m not in MOD:
        bad(f'未定义的人物修正 {m}')
STORY = defs_in('common/story_cycles/*.txt', ROOTS)
for m in sorted(set(re.findall(r'story_type\s*=\s*([a-z0-9_]+)', ALL))):
    if m not in STORY:
        bad(f'未定义的故事 {m}')
RULES = set()
for r in ROOTS:
    for f in glob.glob(os.path.join(r, 'common/game_rules/*.txt')):
        RULES |= set(re.findall(r'^\t([a-z0-9_]+)\s*=\s*\{', strip(read(f)), re.M))
for m in sorted(set(re.findall(r'has_game_rule\s*=\s*([a-z0-9_]+)', ALL))):
    if m not in RULES:
        bad(f'未定义的游戏规则选项 {m}')
DYN = defs_in('common/dynasties/*.txt', ROOTS)
for m in sorted(set(re.findall(r'dynasty:([a-z0-9_]+)', ALL))):
    if m not in DYN:
        bad(f'未定义的王朝 {m}')
for m in re.findall(r'reference = "([^"]+\.dds)"', read('common/decisions/zz_hd_hm_decisions.txt')):
    if not os.path.exists(os.path.join(VAN, m)) and not os.path.exists(m):
        bad(f'决议插图不存在 {m}')

print('== 5. 数值推拉')
n_change = 0
for v, d, n in re.findall(r'hd_ec_change_effect\s*=\s*\{\s*VALUE\s*=\s*(\w+)\s+DIR\s*=\s*(\w+)\s+N\s*=\s*(\w+)\s*\}', ALL):
    n_change += 1
    if v not in ('court', 'unrest', 'fiscal', 'frontier'):
        bad(f'hd_ec_change_effect VALUE 不合法：{v}')
    if d not in ('up', 'down'):
        bad(f'hd_ec_change_effect DIR 不合法：{d}')
    if n not in ('3', '5', '8', '10', '15'):
        bad(f'hd_ec_change_effect N 不合法：{n}')
if n_change != len(re.findall(r'hd_ec_change_effect\s*=', ALL)):
    bad('有 hd_ec_change_effect 的参数写法不规范（应为 VALUE DIR N 顺序）')
party_uses = re.findall(r'hd_hm_party_effect\s*=\s*\{\s*G\s*=\s*(\w+)\s+SAT\s*=\s*(-?\d+)\s+POWER\s*=\s*(-?\d+)\s+TT\s*=\s*(\w+)\s*\}', ALL)
if len(party_uses) != len(re.findall(r'hd_hm_party_effect\s*=\s*\{', ALL)) - 1:	# 减去定义本身
    bad('有 hd_hm_party_effect 的参数写法不规范（应为 G SAT POWER TT 顺序）')
for g, s, p, tt in party_uses:
    if g not in ('huanguan', 'waiqi', 'shizu', 'hanmen', 'wuxun'):
        bad(f'hd_hm_party_effect G 不合法：{g}')
    if tt not in ('pleased', 'soothed', 'resent', 'dominant'):
        bad(f'hd_hm_party_effect TT 不合法：{tt}')
    if (int(s) < 0 or int(p) < 0) and tt != 'resent':
        bad(f'hd_hm_party_effect 减满意度/势力却用了 {tt} 提示（{g} {s} {p}）')
    if int(s) > 0 and tt == 'resent':
        bad(f'hd_hm_party_effect 加满意度却用了 resent 提示（{g}）')
print(f'   数值推拉 {n_change} 处，朋党推拉 {len(party_uses)} 处')

print('== 6. 本地化')
LOCS = {}
for f in LOC:
    if os.path.exists(f):
        LOCS[f] = dict(re.findall(r'^\s*([A-Za-z0-9_\.\-]+):\d*\s*"(.*)"\s*$', read(f), re.M))
evraw = read('events/zz_hd_hm_events.txt')
need = set()
need |= set(re.findall(r'\b(?:title|desc|name)\s*=\s*(hd_hm\.\d{4}\.[A-Za-z0-9_\.]+)', evraw))
need |= set(re.findall(r'custom_tooltip\s*=\s*([A-Za-z0-9_\.]+)', ALL)) - {'{'}
need |= set(re.findall(r'text\s*=\s*([a-z0-9_\.]+_tt)\b', ALL))
need |= set(re.findall(r'spawn_army\s*=\s*\{\s*name\s*=\s*([a-z0-9_]+)', ALL))
for d in re.findall(r'^(hd_hm_[a-z_]+_decision)\s*=', dec, re.M):
    need |= {d, d + '_desc', d + '_tooltip', d + '_confirm'}
need = {k for k in need if '$' not in k and not k.endswith('_')}
CONCEPTS = set()
for r in ROOTS:
    for f in glob.glob(os.path.join(r, 'common/game_concepts/*.txt')):
        t = strip(read(f))
        CONCEPTS |= set(re.findall(r'^([a-z0-9_]+)\s*=\s*\{', t, re.M))
        for a in re.findall(r'alias\s*=\s*\{([^}]*)\}', t):
            CONCEPTS |= set(a.split())
for f, d in LOCS.items():
    for k in sorted(need):
        if k not in d:
            bad(f'{f} 缺键 {k}')
    for k in d:
        if k not in need:
            bad(f'{f} 多出没用到的键 {k}')
    for k, v in d.items():
        for c in re.findall(r'\[([a-z0-9_]+)\|E\]', v):
            if c not in CONCEPTS:
                bad(f'{f} {k} 链接了不存在的概念 {c}')
        for sc in re.findall(r'\[([a-z0-9_]+)\.Get', v):
            if sc not in ('hd_hm_actor', 'hd_hm_actor2', 'hd_hm_hg', 'hd_zj_leader'):
                bad(f'{f} {k} 引用了未保存的作用域 {sc}')
    pl = PARTY_LOC[f]
    pd = dict(re.findall(r'^\s*([A-Za-z0-9_\.\-]+):\d*\s*"(.*)"\s*$', read(pl), re.M))
    for g, s, p, tt in party_uses:
        if f'hd_party_tt_{g}_{tt}' not in pd:
            bad(f'{pl} 缺 hd_party_tt_{g}_{tt}')
# 正文里用到的作用域在事件里都存过
for e in ids:
    body = block(EV, e) or ''
    keys = set(re.findall(r'(hd_hm\.\d{4}\.[A-Za-z0-9_\.]+)', body))
    saved = set(re.findall(r'save_scope_as\s*=\s*(\w+)', body)) | {'hd_zj_leader'} if 'hd_zj_save_leader_effect' in body else set(re.findall(r'save_scope_as\s*=\s*(\w+)', body))
    if e in ('hd_hm.0106',):
        saved |= set(re.findall(r'save_scope_as\s*=\s*(\w+)', block(EV, 'hd_hm.0105') or ''))
    if e in ('hd_hm.0304',):
        saved |= set(re.findall(r'save_scope_as\s*=\s*(\w+)', block(EV, 'hd_hm.0303') or ''))
    for k in keys:
        v = LOCS[LOC[0]].get(k, '')
        for sc in re.findall(r'\[([a-z0-9_]+)\.Get', v):
            if sc not in saved:
                bad(f'{e} 的 {k} 用了作用域 {sc}，事件里没存')

print('== 7. 禁用写法')
for f, t in SRC.items():
    for pat, name in ((r'create_dynamic_title', 'create_dynamic_title'), (r'\bcreate_title\b', 'create_title'),
                      (r'\bdeath\s*=', 'death ='), (r'\bkill\s*=', 'kill'),
                      (r'hd_court_usurp_common_effect', 'hd_court_usurp_common_effect')):
        if re.search(pat, t):
            bad(f'{f} 用了 {name}')
    for m in re.finditer(r'set_global_variable\s*=\s*\{', t):
        b = sub_block(t[m.start():], 'set_global_variable') or ''
        if re.search(r'^\s*(days|years|months)\s*=', b, re.M):
            bad(f'{f} 有带时限的全局变量：{b[:60]}')

print('== 8. 没有改动共用文件')
try:
    out = subprocess.run(['git', 'status', '--porcelain', '--', 'common', 'events', 'localization'], capture_output=True, text=True, encoding='utf-8').stdout
    for line in out.splitlines():
        path = line[3:].strip().strip('"')
        if 'hd_hm' in path and not line.startswith('??'):
            bad(f'{path} 是已跟踪文件被改动（应全为新文件）')
except Exception as ex:
    print('   git 不可用，跳过：', ex)
for f in glob.glob('common/**/*.txt', recursive=True) + glob.glob('events/**/*.txt', recursive=True):
    if f.replace('\\', '/') in NEW:
        continue
    t = strip(read(f))
    if re.search(r'^hd_hm_\w+\s*=|^namespace\s*=\s*hd_hm\b', t, re.M):
        bad(f'{f} 里有 hd_hm_ 的定义（应只在新文件里）')

print()
print(f'问题 {problems} 处')
sys.exit(1 if problems else 0)
