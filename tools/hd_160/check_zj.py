# -*- coding: utf-8 -*-
"""160 剧本「张角线」（hd_zj_）静态自查。在 mod 根目录运行：python -X utf8 tools/hd_160/check_zj.py

查：
  1. 新文件：BOM、无 CRLF、花括号配平
  2. 引用的 scripted effect / trigger / script value 都有定义（mod 或原版）；hd_zj_ 定义无重名；
     带 $MODE$ 的渠帅表两种展开（recruit / grant）都有定义
  3. 事件 ID 无重复；引用的 hd_zj.xxxx 都存在；on_action 有定义
  4. 引用的人物（character:x、渠帅表 ID = x）、头衔（title:x、DUCHY = x）、特质、修正、法律、绰号、礼仪、信仰存在
  5. 本地化：事件标题/正文/选项、custom_tooltip、决议四段、toast 标题、修正、法律、头衔名，简中与英文都有
  6. 禁用写法：create_dynamic_title、create_adventurer_title、create_landless_adventurer_title_effect、
     hd_court_usurp_common_effect、death =、带 days/years 的全局变量
  7. 被删除的旧黄巾脚本：全 mod 不再引用（rebellion_effect、三路结算效果、hd_yellow_turban.000x、hd_world_news.0001）
  8. 共用文件改动核对：九场叛乱触发器的固定日期窗口与改前副本逐一相同；CB 只改了结算调用与 inherit；
     帝国的危机外部输入带 160 闸门
"""
import glob, os, re, sys

ROOT = os.getcwd()
VAN = r'D:/SteamLibrary/steamapps/common/Crusader Kings III/game'
BASE = 'tools/hd_160/baseline_before/zj'

NEW = [
    'common/scripted_effects/zz_hd_zj_effects.txt',
    'common/scripted_triggers/zz_hd_zj_triggers.txt',
    'common/script_values/zz_hd_zj_values.txt',
    'common/modifiers/zz_hd_zj_modifiers.txt',
    'common/laws/zz_hd_zj_laws.txt',
    'common/decisions/zz_hd_zj_decisions.txt',
    'common/on_action/zz_hd_zj_on_actions.txt',
    'events/zz_hd_zj_events.txt',
]
LOC = [
    'localization/simp_chinese/zz_hd_zj_l_simp_chinese.yml',
    'localization/english/zz_hd_zj_l_english.yml',
]
SHARED = [
    'common/casus_belli_types/zz_hd_yellow_turban_war.txt',
    'common/scripted_effects/zz_hd_yellow_turban_effects.txt',
    'common/scripted_triggers/zz_hd_historical_revolt_triggers.txt',
    'common/script_values/zz_hd_ec_values.txt',
    'events/zz_hd_world_news_events.txt',
]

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
    """顶层 key = 值 / key = { 都算定义"""
    out = set()
    for r in roots:
        for f in glob.glob(os.path.join(r, globpat), recursive=True):
            for m in re.finditer(r'^([A-Za-z0-9_\.@]+)\s*=', strip(read(f)), re.M):
                out.add(m.group(1))
    return out


ROOTS = [ROOT, VAN]

print('== 1. 文件格式')
for f in NEW + SHARED:
    if not os.path.exists(f):
        bad(f'缺文件 {f}')
        continue
    b = open(f, 'rb').read()
    if not b.startswith(b'\xef\xbb\xbf'):
        bad(f'{f} 没有 BOM')
    if b'\r\n' in b:
        bad(f'{f} 有 CRLF')
    d = balance(strip(read(f)))
    if d != 0:
        bad(f'{f} 花括号不配平（{d}）')
for f in LOC:
    if not os.path.exists(f):
        bad(f'缺文件 {f}')
    elif not open(f, 'rb').read().startswith(b'\xef\xbb\xbf'):
        bad(f'{f} 没有 BOM')

SRC = {f: strip(read(f)) for f in NEW if os.path.exists(f)}
ALL = '\n'.join(SRC.values())
# 共用文件里新加的 hd_zj 调用也要查
SHARED_SRC = {f: strip(read(f)) for f in SHARED if os.path.exists(f)}
ALL_PLUS = ALL + '\n' + '\n'.join(SHARED_SRC.values())

print('== 2. 效果 / 触发器 / 数值')
EFF = defs_in('common/scripted_effects/*.txt', ROOTS)
TRG = defs_in('common/scripted_triggers/*.txt', ROOTS)
VAL = defs_any('common/script_values/*.txt', ROOTS)
for kind, pat in (('effect', 'common/scripted_effects/*.txt'), ('trigger', 'common/scripted_triggers/*.txt'),
                  ('value', 'common/script_values/*.txt')):
    seen = {}
    for f in glob.glob(pat):
        for m in re.finditer(r'^(hd_zj_[A-Za-z0-9_]+)\s*=', strip(read(f)), re.M):
            seen.setdefault(m.group(1), []).append(f)
    for k, v in seen.items():
        if len(v) > 1:
            bad(f'{kind} {k} 重复定义：{v}')
for m in sorted(set(re.findall(r'\b([a-z0-9_$A-Z]+_effect)\s*=\s*(?:yes|\{)', ALL_PLUS))):
    if m == 'triggered_effect':
        continue
    if '$MODE$' in m:
        for mode in ('recruit', 'grant'):
            if m.replace('$MODE$', mode) not in EFF:
                bad(f'未定义的效果 {m.replace("$MODE$", mode)}')
        continue
    if '$' in m:
        continue
    if m not in EFF:
        bad(f'未定义的效果 {m}')
for m in sorted(set(re.findall(r'\b([a-z0-9_]+_trigger)\s*=\s*(?:yes|no|\{)', ALL_PLUS))):
    if m not in TRG:
        bad(f'未定义的触发器 {m}')
for m in sorted(set(re.findall(r'\b(hd_[a-z0-9_]+_value)\b', ALL_PLUS))):
    if m not in VAL and m not in ('minor_gold_value',):
        bad(f'未定义的数值 {m}')
for m in sorted(set(re.findall(r'=\s*((?:minor|medium|major)_[a-z_]+)\b', ALL))):
    if m not in VAL:
        bad(f'未定义的原版数值 {m}')

print('== 3. 事件与 on_action')
ev = strip(read('events/zz_hd_zj_events.txt'))
ids = re.findall(r'^(hd_zj\.\d{4})\s*=\s*\{', ev, re.M)
dup = {i for i in ids if ids.count(i) > 1}
if dup:
    bad(f'事件 ID 重复：{dup}')
idset = set(ids)
for m in sorted(set(re.findall(r'\b(hd_zj\.\d{4})\b', ALL_PLUS))):
    if m not in idset:
        bad(f'引用了不存在的事件 {m}')
ONA = defs_in('common/on_action/*.txt', ROOTS)
for m in sorted(set(re.findall(r'on_actions\s*=\s*\{\s*([a-z0-9_ ]+)\}', ALL))):
    for o in m.split():
        if o not in ONA:
            bad(f'未定义的 on_action {o}')
# 每个 hd_zj on_action 都要带 160 闸门（直接写或经 hd_zj_founded_trigger）
for m in re.finditer(r'^(hd_zj_[a-z_]+)\s*=\s*\{(.*?)^\}', SRC['common/on_action/zz_hd_zj_on_actions.txt'], re.M | re.S):
    body = m.group(2)
    if 'game_start_date = 160.1.26' not in body and 'hd_zj_founded_trigger' not in body:
        bad(f'on_action {m.group(1)} 没有 160 闸门')
# 决议的 is_shown 带 160 闸门
for m in re.finditer(r'^(hd_zj_[a-z_]+_decision)\s*=\s*\{(.*?)^\}', SRC['common/decisions/zz_hd_zj_decisions.txt'], re.M | re.S):
    shown = re.search(r'is_shown\s*=\s*\{(.*?)\n\t\}', m.group(2), re.S)
    if not shown or 'game_start_date = 160.1.26' not in shown.group(1):
        bad(f'决议 {m.group(1)} 的 is_shown 没有 160 闸门')
    if 'ai_check_interval' not in m.group(2):
        bad(f'决议 {m.group(1)} 没写 ai_check_interval')

print('== 4. 人物 / 头衔 / 特质 / 修正 / 法律 / 绰号')
CHARS = set()
for f in glob.glob('history/characters/**/*.txt', recursive=True):
    CHARS |= set(re.findall(r'^([A-Za-z0-9_]+)\s*=\s*\{', strip(read(f)), re.M))
TITLES = set()
for r in ROOTS:
    for f in glob.glob(os.path.join(r, 'common/landed_titles/*.txt')):
        TITLES |= set(re.findall(r'\b([hekdcb]_[A-Za-z0-9_]+)\s*=\s*\{', strip(read(f))))
used_chars = set(re.findall(r'character:([A-Za-z0-9_]+)', ALL)) | set(re.findall(r'\bID\s*=\s*([A-Za-z0-9_]+)', ALL)) | set(re.findall(r'\bWHO\s*=\s*([A-Za-z0-9_]+)', ALL))
used_chars -= {'$ID$'}
for c in sorted(used_chars):
    if c.startswith('$'):
        continue
    if c not in CHARS:
        bad(f'人物不存在 {c}')
used_titles = set(re.findall(r'title:([hekdcb]_[A-Za-z0-9_]+)', ALL)) | set(re.findall(r'\bDUCHY\s*=\s*([a-z0-9_]+)', ALL))
for t in sorted(used_titles):
    if t not in TITLES:
        bad(f'头衔不存在 {t}')
for t in set(re.findall(r'\bDUCHY\s*=\s*([a-z0-9_]+)', ALL)):
    if not t.startswith('d_'):
        bad(f'渠帅表的方不是郡级头衔 {t}')
# 160–183 年出生者只能经指针取：查渠帅表里的人的生年，列出走指针的人
births = {}
for f in glob.glob('history/characters/**/*.txt', recursive=True):
    t = read(f)
    for m in re.finditer(r'^([A-Za-z0-9_]+)\s*=\s*\{(.*?)^\}', t, re.M | re.S):
        if m.group(1) in used_chars:
            b = re.search(r'(\d+)\.\d+\.\d+\s*=\s*\{\s*birth', m.group(2))
            if b:
                births[m.group(1)] = int(b.group(1))
late = sorted(c for c, y in births.items() if y >= 160)
print('   160 年以后出生、经 hd_160_hb_p_ 指针取人：', late)
gen = read('common/scripted_effects/zz_hd_160_hbirth_generated_effects.txt')
for c in late:
    if f'hd_160_hb_p_{c} ' not in gen and f'hd_160_hb_p_{c}\n' not in gen and f'hd_160_hb_p_{c} value' not in gen:
        if f'hd_160_hb_p_{c}' not in gen:
            bad(f'{c} 160 年以后出生，但 160 出场表里没有它的指针')
TRA = defs_in('common/traits/*.txt', ROOTS)
for m in sorted(set(re.findall(r'(?:has_trait|add_trait|trait)\s*=\s*([a-z0-9_]+)', ALL))):
    if m not in TRA:
        bad(f'未定义的特质 {m}')
MOD = defs_in('common/modifiers/*.txt', ROOTS)
for m in sorted(set(re.findall(r'\b([a-z0-9_]+_modifier)\b', ALL))):
    if m.endswith('_county_modifier') and m == 'hd_famine_county_modifier':
        pass
    if m in ('hd_famine_county_modifier',) or m.startswith('hd_zj_') or m.startswith('landless_local_arbitration_'):
        if m not in MOD:
            bad(f'未定义的修正 {m}')
for m in sorted(set(re.findall(r'(?:add_character_modifier|has_character_modifier|remove_character_modifier)\s*=\s*\{?\s*(?:modifier\s*=\s*)?([a-z0-9_]+)', ALL))):
    if m not in MOD:
        bad(f'未定义的人物修正 {m}')
LAWS = defs_in('common/laws/*.txt', ROOTS)
for m in sorted(set(re.findall(r'(?:has_realm_law|add_realm_law_skip_effects|add_realm_law)\s*=\s*([a-z0-9_]+)', ALL))):
    if m not in LAWS:
        bad(f'未定义的法律 {m}')
NICK = defs_any('common/nicknames/*.txt', ROOTS)
for m in sorted(set(re.findall(r'(?:give_nickname|has_nickname)\s*=\s*([a-z0-9_]+)', ALL))):
    if m not in NICK:
        bad(f'未定义的绰号 {m}')
RITES = defs_in('common/religion/rite_types/*.txt', ROOTS)
for m in sorted(set(re.findall(r'rite:([a-z0-9_]+)', ALL))):
    if m not in RITES:
        bad(f'未定义的礼仪 {m}')
FAITHS = set()
for r in ROOTS:
    for f in glob.glob(os.path.join(r, 'common/religion/religion_types/*.txt')) + glob.glob(os.path.join(r, 'common/religion/faith_types/*.txt')):
        FAITHS |= set(re.findall(r'^\t\t([a-z0-9_]+)\s*=\s*\{', strip(read(f)), re.M)) | set(re.findall(r'^([a-z0-9_]+)\s*=\s*\{', strip(read(f)), re.M))
for m in sorted(set(re.findall(r'faith:([a-z0-9_]+)', ALL))):
    if m not in FAITHS:
        bad(f'未定义的信仰 {m}')
REG = set()
for f in glob.glob('map_data/geographical_regions/*.txt'):
    REG |= set(re.findall(r'^([a-z0-9_]+)\s*=\s*\{', strip(read(f)), re.M))
for m in sorted(set(re.findall(r'geographical_region\s*=\s*([a-z0-9_]+)', ALL))):
    if m not in REG:
        bad(f'未定义的地区 {m}')
STORY = defs_in('common/story_cycles/*.txt', ROOTS)
for m in sorted(set(re.findall(r'story_type\s*=\s*([a-z0-9_]+)', ALL))):
    if m not in STORY:
        bad(f'未定义的故事 {m}')
CB = defs_in('common/casus_belli_types/*.txt', ROOTS)
for m in sorted(set(re.findall(r'\bcb\s*=\s*([a-z0-9_]+)', ALL)) | set(re.findall(r'using_cb\s*=\s*([a-z0-9_]+)', ALL))):
    if m not in CB:
        bad(f'未定义的 CB {m}')
for f in ('gfx/interface/icons/laws/camp_purpose_hd_zj_chuandao.dds',):
    if not os.path.exists(f):
        bad(f'缺图标 {f}')
for m in sorted(set(re.findall(r'reference\s*=\s*""', ALL))):
    pass
for m in re.findall(r'reference = "([^"]+\.dds)"', read('common/decisions/zz_hd_zj_decisions.txt')):
    if not os.path.exists(os.path.join(VAN, m)) and not os.path.exists(m):
        bad(f'决议插图不存在 {m}')

print('== 5. 本地化')
LOCS = {}
for f in LOC:
    if os.path.exists(f):
        LOCS[f] = dict(re.findall(r'^\s*([A-Za-z0-9_\.\-]+):\d*\s*"(.*)"\s*$', read(f), re.M))
evraw = read('events/zz_hd_zj_events.txt')
need = set()
need |= set(re.findall(r'\b(?:title|desc|name)\s*=\s*(hd_zj\.\d{4}\.[A-Za-z0-9_\.]+)', evraw))
need |= set(re.findall(r'custom_tooltip\s*=\s*([A-Za-z0-9_\.]+)', ALL)) - {'{'}
need |= set(re.findall(r'text\s*=\s*([a-z0-9_\.]+_tt)\b', ALL))
need |= set(re.findall(r'title\s*=\s*(hd_zj_[a-z0-9_]+_toast)', ALL))
need |= set(re.findall(r'(?<![a-z_])set_title_name\s*=\s*([a-z0-9_]+)', ALL))
need |= {x + '_adj' for x in re.findall(r'(?<![a-z_])set_title_name\s*=\s*([a-z0-9_]+)', ALL)}
for d in re.findall(r'^(hd_zj_[a-z_]+_decision)\s*=', ALL, re.M):
    need |= {d, d + '_desc', d + '_tooltip', d + '_confirm'}
for m in re.findall(r'^(hd_zj_[a-z_]+_modifier)\s*=', SRC['common/modifiers/zz_hd_zj_modifiers.txt'], re.M):
    need |= {m, m + '_desc'}
for m in re.findall(r'^(camp_purpose_[a-z_]+)\s*=', SRC['common/laws/zz_hd_zj_laws.txt'], re.M):
    need |= {m, m + '_effects'}
need.discard('{')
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
    for k, v in d.items():
        for c in re.findall(r'\[([a-z0-9_]+)\|E\]', v):
            if c not in CONCEPTS:
                bad(f'{f} {k} 链接了不存在的概念 {c}')

print('== 6. 禁用写法')
for f, t in SRC.items():
    raw = read(f)
    for pat, name in ((r'create_dynamic_title', 'create_dynamic_title'), (r'create_adventurer_title', 'create_adventurer_title'),
                      (r'create_landless_adventurer_title_effect', 'create_landless_adventurer_title_effect'),
                      (r'hd_court_usurp_common_effect', 'hd_court_usurp_common_effect'), (r'\bdeath\s*=', 'death =')):
        if re.search(pat, t):
            bad(f'{f} 用了 {name}')
    for m in re.finditer(r'set_global_variable\s*=\s*\{[^}]*\}', t):
        if re.search(r'\b(days|years|months)\s*=', m.group(0)):
            bad(f'{f} 有带时限的全局变量：{m.group(0)[:60]}')

print('== 7. 被删除的旧脚本不再被引用')
GONE = ['hd_yellow_turban_rebellion_effect', 'hd_yellow_turban_add_attacker_effect', 'hd_yellow_turban_mark_primary_war_finished_effect',
        'hd_yellow_turban_try_resolve_campaign_failure_effect', 'hd_yellow_turban_war_victory_effect', 'hd_yellow_turban_campaign_failed_effect',
        'hd_yellow_turban.0001', 'hd_yellow_turban.0002', 'hd_yellow_turban.0003', 'hd_world_news.0001', 'hd_yellow_turban_after_lobby']
for f in glob.glob('common/**/*.txt', recursive=True) + glob.glob('events/**/*.txt', recursive=True) + glob.glob('gui/**/*.gui', recursive=True):
    t = strip(read(f))
    for g in GONE:
        if re.search(re.escape(g) + r'(?![\w])', t):
            bad(f'{f} 仍引用已删除的 {g}')
for f in glob.glob('localization/**/*.yml', recursive=True):
    t = read(f)
    for g in ('hd_yellow_turban.000', 'hd_world_news.0001.'):
        if re.search(r'^\s*' + re.escape(g), t, re.M):
            bad(f'{f} 仍有已删除事件的本地化 {g}')
for f in ('events/zz_hd_yellow_turban_events.txt', 'common/on_action/zz_hd_yellow_turban_startup.txt'):
    if os.path.exists(f):
        bad(f'{f} 应已删除')

print('== 8. 共用文件改动核对')
old = read(os.path.join(BASE, 'zz_hd_historical_revolt_triggers.txt'))
new = read('common/scripted_triggers/zz_hd_historical_revolt_triggers.txt')
for name in re.findall(r'^(hd_historical_revolt_\w+_ready_trigger)\s*=', old, re.M):
    ob = re.search(r'^' + name + r'\s*=\s*\{(.*?)^\}', old, re.M | re.S).group(1)
    nb = re.search(r'^' + name + r'\s*=\s*\{(.*?)^\}', new, re.M | re.S).group(1)
    od = re.findall(r'current_date\s*(>=|<=)\s*(\S+)', ob)
    w = re.search(r'START\s*=\s*(\S+)\s+END\s*=\s*(\S+)', nb)
    if not w or od != [('>=', w.group(1)), ('<=', w.group(2))]:
        bad(f'{name} 的固定日期窗口与改前不同')
    # 其余行逐字相同
    ol = [l for l in ob.split('\n') if 'current_date' not in l]
    nl = [l for l in nb.split('\n') if 'hd_historical_revolt_window_trigger' not in l]
    if ol != nl:
        bad(f'{name} 除窗口外还有别的改动')
if 'trigger_else = {\n\t\tcurrent_date >= $START$\n\t\tcurrent_date <= $END$' not in new:
    bad('hd_historical_revolt_window_trigger 的非 160 分支不是原写法')
ec = read('common/script_values/zz_hd_ec_values.txt')
m = re.search(r'hd_ec_unrest_external_value\s*=\s*\{(.*?)^\}', ec, re.M | re.S)
if not m or 'game_start_date = 160.1.26' not in m.group(1):
    bad('hd_ec_unrest_external_value 没有 160 闸门')
cb = strip(read('common/casus_belli_types/zz_hd_yellow_turban_war.txt'))
cbo = strip(read(os.path.join(BASE, 'zz_hd_yellow_turban_war.txt')))
for key in ('valid_to_start', 'should_invalidate', 'target_titles', 'max_defender_score_from_battles'):
    if (key in cbo) != (key in cb):
        bad(f'CB 的 {key} 被改动')
for e in ('hd_zj_war_victory_effect', 'hd_zj_war_defeat_effect', 'hd_zj_war_white_peace_effect', 'hd_zj_war_invalidated_effect'):
    if e not in cb:
        bad(f'CB 没调 {e}')
# 00_laamp_triggers.txt：与改前副本相比只多出张角线那几行
import difflib
lo = read(os.path.join(BASE, '00_laamp_triggers.txt')).replace('\r\n', '\n').split('\n')
ln = read('common/scripted_triggers/00_laamp_triggers.txt').replace('\r\n', '\n').split('\n')
for d in difflib.ndiff(lo, ln):
    if d.startswith('- '):
        bad(f'00_laamp_triggers.txt 删改了原有行：{d[2:][:60]}')
    elif d.startswith('+ ') and not any(k in d for k in ('张角线', 'trigger_if = {', 'limit = { is_ai = yes }', 'camp_purpose_hd_zj_chuandao', '\t}')):
        bad(f'00_laamp_triggers.txt 多出意外的行：{d[2:][:60]}')
if open('common/scripted_triggers/00_laamp_triggers.txt', 'rb').read().count(b'\r\n') == 0:
    bad('00_laamp_triggers.txt 原为 CRLF，换行符被改了')

print()
print(f'问题 {problems} 处')
sys.exit(1 if problems else 0)
