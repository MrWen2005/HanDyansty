# -*- coding: utf-8 -*-
"""160 剧本第二步（开局脚本、共用闸门、书签、本地化）静态自查。在 mod 根目录运行：python -X utf8 tools/hd_160/check160.py

由 tools/hd_580/check580.py 改造。查：
  1. 160 新文件：花括号配平、UTF-8 BOM、无 CR；改过的共用文件：对 tools/hd_160/baseline_before/step2 的快照，{ } 增量相等、BOM 与换行符不变
  2. 160 文件里引用的 scripted effect / trigger 都有定义（mod 或原版）；hd_160_ 定义无重名；on_action 引用有定义
  3. character:ID、WHO = / ID = / CHAR = character: 参数里的人物在 history/characters 有定义；title:X 在 landed_titles 有定义；特质存在
  4. 书签：bm_hd_160 块里的人物、头衔存在，每个人物有立绘文件；书签与年号的本地化键简中、英文都有；年号登记在名称表与清除表
  5. 硬规则：无 create_dynamic_title、hd_court_usurp_common_effect、death =、带 days/years 的全局变量；不直接调别的剧本专属效果
  6. 出场生成物：模板、出场效果、on_action 互相对得上；带效果 on_action 数
"""
import glob, os, re, sys, collections

ROOT = os.getcwd()
VAN = r'D:/SteamLibrary/steamapps/common/Crusader Kings III/game'
BASE = 'tools/hd_160/baseline_before/step2'

NEW = [
    'common/on_action/zz_hd_160_startup.txt',
    'common/scripted_effects/zz_hd_160_startup_effects.txt',
    'common/scripted_effects/zz_hd_160_hbirth_core_effects.txt',
    'common/scripted_effects/zz_hd_160_hbirth_generated_effects.txt',
    'common/on_action/zz_hd_160_hbirth_generated_on_actions.txt',
    'common/scripted_character_templates/zz_hd_160_hbirth_templates.txt',
]
LOC = ['localization/simp_chinese/zz_hd_160_l_simp_chinese.yml', 'localization/english/zz_hd_160_l_english.yml']
SHARED = [
    'common/scripted_effects/zz_hd_early_han_religion_effects.txt',
    'common/on_action/zz_hd_hbirth_on_actions.txt',
    'common/on_action/zz_hd_han_great_wall_startup.txt',
    'common/on_action/zz_hd_silk_road_startup.txt',
    'common/on_action/zz_hd_history_events_rule_on_actions.txt',
    'common/on_action/hd_fb_preset_on_actions.txt',
    'events/hd_fb_preset_events.txt',
    'common/scripted_effects/hd_fb_preset_effects_scenarios.txt',
    'common/scripted_effects/zz_hd_recommended_starting_resources_effects.txt',
    'common/scripted_triggers/zz_hd_rise_triggers.txt',
    'common/scripted_triggers/zz_hd_nomad_south_triggers.txt',
    'common/scripted_effects/zz_hd_lz_effects.txt',
    'common/scripted_effects/hd_party_action_effects.txt',
    'common/scripted_effects/zz_hd_fo_buildings_generated_effects.txt',
    'common/scripted_effects/zz_hd_fo_monks_generated_effects.txt',
    'tools/hd_fo/gen_hd_fo_buildings.py',
    'tools/hd_fo/gen_hd_fo_monks.py',
    'common/customizable_localization/WJ_tianjia_era_names.txt',
    'common/scripted_effects/WJ_tianjia_era_effects.txt',
    'common/bookmarks/bookmarks/00_bookmarks.txt',
    'common/scripted_effects/zz_hd_hanfl_effects.txt',
]
HAND = NEW[:3]  # 手写的三个（生成物另查）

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


print('== 1 花括号 / BOM / 换行')
for p in NEW + LOC:
    raw = open(p, 'rb').read()
    if not raw.startswith(b'\xef\xbb\xbf'):
        bad('无 BOM ' + p)
    if b'\r' in raw:
        bad('含 CR ' + p)
    if p.endswith('.yml'):
        continue
    t = strip(read(p))
    if t.count('{') != t.count('}'):
        bad('不配平 %s %d/%d' % (p, t.count('{'), t.count('}')))
for p in SHARED:
    b = os.path.join(BASE, p.replace('/', '_'))
    if not os.path.exists(b):
        bad('缺快照 ' + b)
        continue
    r0, r1 = open(b, 'rb').read(), open(p, 'rb').read()
    if r0.startswith(b'\xef\xbb\xbf') != r1.startswith(b'\xef\xbb\xbf'):
        bad('BOM 变了 ' + p)
    crlf0, crlf1 = b'\r\n' in r0, b'\r\n' in r1
    lf1 = r1.count(b'\n') - r1.count(b'\r\n')
    if crlf0 != crlf1 or (crlf1 and lf1):
        bad('换行符变了或混入 ' + p)
    if p.endswith('.py'):
        continue
    t0, t1 = strip(read(b)), strip(read(p))
    d1, d2 = t1.count('{') - t0.count('{'), t1.count('}') - t0.count('}')
    if d1 != d2:
        bad('共用文件增量不配平 %s +%d/+%d' % (p, d1, d2))
print('  新文件', len(NEW + LOC), '共用文件', len(SHARED))

print('== 2 定义')
defs = set()
for base in [ROOT, VAN]:
    for folder in ['common/scripted_effects', 'common/scripted_triggers', 'common/on_action', 'common/modifiers',
                   'common/decisions', 'common/script_values', 'common/scripted_character_templates']:
        for p in glob.glob(os.path.join(base, folder, '**', '*.txt'), recursive=True):
            for m in re.finditer(r'^([A-Za-z0-9_\.]+)\s*=\s*\{', strip(read(p)), re.M):
                defs.add(m.group(1))
txt = {p: strip(read(p)) for p in NEW}
# 共用文件里新增的行也查
for p in SHARED:
    if p.endswith('.py'):
        continue
    b = os.path.join(BASE, p.replace('/', '_'))
    txt['+' + p] = strip('\n'.join(l for l in read(p).splitlines() if l not in set(read(b).splitlines())))
ref = collections.Counter()
for p, t in txt.items():
    for m in re.finditer(r'\b([A-Za-z][A-Za-z0-9_]*_(?:effect|trigger))\s*=\s*(?:yes|no|\{)', t):
        ref[m.group(1)] += 1
    for m in re.finditer(r'\b(hd_160_[A-Za-z0-9_]*)\s*=\s*(?:yes|no)\b', t):
        ref[m.group(1)] += 1
missing = sorted(n for n in ref if n not in defs and '$' not in n)
for n in missing:
    bad('未定义 ' + n)
print('  引用', len(ref), '未定义', len(missing))
dd = collections.defaultdict(list)
for p in [x for f in ['scripted_effects', 'scripted_triggers', 'on_action', 'decisions', 'modifiers', 'script_values']
          for x in glob.glob('common/%s/**/*.txt' % f, recursive=True)]:
    for m in re.finditer(r'^(hd_160_[A-Za-z0-9_\.]+)\s*=\s*\{', strip(read(p)), re.M):
        dd[m.group(1)].append(p)
for n, ps in dd.items():
    if len(ps) > 1:
        bad('重名定义 %s %s' % (n, ps))
for p, t in txt.items():
    for m in re.finditer(r'on_action\s*=\s*([A-Za-z0-9_]+)', t):
        if m.group(1) not in defs:
            bad('on_action 未定义 %s（%s）' % (m.group(1), p))
    for m in re.finditer(r'template\s*=\s*([A-Za-z0-9_\$]+)', t):
        if '$' not in m.group(1) and m.group(1) not in defs:
            bad('模板未定义 ' + m.group(1))
print('  hd_160_ 定义', len(dd))

print('== 3 人物 / 头衔 / 特质')
chars = set()
for p in glob.glob('history/characters/**/*.txt', recursive=True):
    for m in re.finditer(r'^\s*"?([A-Za-z0-9_]+)"?\s*=\s*\{', read(p), re.M):
        chars.add(m.group(1))
titles = set()
for p in glob.glob('common/landed_titles/**/*.txt', recursive=True):
    for m in re.finditer(r'\b([hekdcb]_[A-Za-z0-9_]+)\s*=\s*\{', strip(read(p))):
        titles.add(m.group(1))
traits = set()
for base in [ROOT, VAN]:
    for p in glob.glob(os.path.join(base, 'common/traits/*.txt')):
        for m in re.finditer(r'^([A-Za-z0-9_]+)\s*=\s*\{', strip(read(p)), re.M):
            traits.add(m.group(1))
houses = set()
dyns = set()
for base in [ROOT, VAN]:
    for p in glob.glob(os.path.join(base, 'common/dynasty_houses/*.txt')):
        houses |= set(re.findall(r'^([A-Za-z0-9_]+)\s*=', strip(read(p)), re.M))
    for p in glob.glob(os.path.join(base, 'common/dynasties/*.txt')):
        dyns |= set(re.findall(r'^([A-Za-z0-9_]+)\s*=', strip(read(p)), re.M))
nc = nt = 0
for p, t in txt.items():
    for m in re.finditer(r'character:([A-Za-z0-9_]+)', t):
        nc += 1
        if m.group(1) not in chars:
            bad('人物未定义 %s（%s）' % (m.group(1), p))
    for m in re.finditer(r'\b(?:WHO|ID|A|B)\s*=\s*([A-Za-z0-9_]+)', t):
        if 'fo_monks' in p and ('hd_fo_make_%s_effect' % m.group(1)) in defs:
            continue  # 佛教线高僧 ID（hd_fo_make_<ID>_effect），不是 history 人物
        if m.group(1) not in chars:
            bad('参数人物未定义 %s（%s）' % (m.group(1), p))
    for m in re.finditer(r'title:([A-Za-z0-9_]+)', t):
        nt += 1
        if m.group(1) not in titles:
            bad('头衔未定义 %s（%s）' % (m.group(1), p))
    for m in re.finditer(r'(?:has_trait|add_trait|remove_trait|TRAIT)\s*=\s*([A-Za-z0-9_]+)', t):
        if m.group(1) not in traits:
            bad('特质未定义 %s（%s）' % (m.group(1), p))
    for m in re.finditer(r'house:([A-Za-z0-9_]+)', t):
        if m.group(1) not in houses:
            bad('家族未定义 ' + m.group(1))
    for m in re.finditer(r'(?:dynasty:|DYN = )([A-Za-z0-9_]+)', t):
        if m.group(1) not in dyns:
            bad('王朝未定义 ' + m.group(1))
print('  character: %d 处，title: %d 处' % (nc, nt))

print('== 4 书签 / 本地化 / 年号')


def loc_keys(path):
    ks = set()
    for line in read(path).splitlines():
        m = re.match(r'\s*([A-Za-z0-9_\.\-]+):\d*\s*"', line)
        if m:
            ks.add(m.group(1))
    return ks


zh, en = loc_keys(LOC[0]), loc_keys(LOC[1])
bm = read('common/bookmarks/bookmarks/00_bookmarks.txt')
blk = bm[bm.index('bm_hd_160 = {'):bm.index('bm_hd_190 = {')]
need = {'bm_hd_160', 'bm_hd_160_desc'}
for m in re.finditer(r'name = "(bm_hd_160_[a-z_]+)"', blk):
    n = m.group(1)
    need |= {n, n + '_subheading', n + '_desc'}
    if not os.path.exists('common/bookmark_portraits/%s.txt' % n):
        bad('缺立绘 ' + n)
for m in re.finditer(r'history_id = ([A-Za-z0-9_]+)', blk):
    if m.group(1) not in chars:
        bad('书签人物未定义 ' + m.group(1))
for m in re.finditer(r'\btitle = ([A-Za-z0-9_]+)', blk):
    if m.group(1) not in titles:
        bad('书签头衔未定义 ' + m.group(1))
for m in re.finditer(r'dynasty_house = ([A-Za-z0-9_]+)', blk):
    if m.group(1) not in houses:
        bad('书签家族未定义 ' + m.group(1))
if 'group = uuii_bm_group_184' not in blk:
    bad('书签组不是汉末风云')
if bm.index('bm_hd_89 = {') > bm.index('bm_hd_160 = {'):
    bad('书签不在 89 之后')
eranames = read('common/customizable_localization/WJ_tianjia_era_names.txt')
eraremove = read('common/scripted_effects/WJ_tianjia_era_effects.txt')
for p, t in txt.items():
    for m in re.finditer(r'KEY\s*=\s*([a-z]+)\s', t):
        k = 'SG_nianhao_' + m.group(1)
        need |= {k, k + '_tt'}
        if ('has_variable = %s }' % k) not in eranames:
            bad('年号未登记在名称表 ' + k)
        if ('remove_variable = %s' % k) not in eraremove:
            bad('年号不在清除表 ' + k)
need |= {'SG_nianhao_xiping', 'SG_nianhao_xiping_tt'}
for k in sorted(need):
    if k not in zh:
        bad('简中缺 ' + k)
    if k not in en:
        bad('英文缺 ' + k)
print('  需要键', len(need))

print('== 5 硬规则')
for p, t in txt.items():
    for pat in [r'\bcreate_dynamic_title\b', r'\bhd_court_usurp_common_effect\b', r'\bdeath\s*=\s*\{',
                r'\bhd_(?:22|89|184|190|218|253|263|304|346|370|404|466|528|550|580|617)_[A-Za-z0-9_]*_(?:effect|trigger)\b']:
        for m in re.finditer(pat, t):
            bad('不许出现 %s（%s）' % (m.group(0), p))
    for i, line in enumerate(t.splitlines(), 1):
        if re.search(r'set_global_variable\s*=\s*\{[^}]*\b(days|years|months)\s*=', line):
            bad('带时限全局变量 %s:%d' % (p, i))
# 160 新 on_action 全带闸门
oa = read(NEW[0])
for m in re.finditer(r'^(hd_160_[a-z_]+)\s*=\s*\{(.*?)^\}', oa, re.M | re.S):
    if 'game_start_date = 160.1.26' not in m.group(2):
        bad('on_action 没有 160 闸门 ' + m.group(1))
print('  完')

print('== 6 出场生成物')
gen = read(NEW[3])
tp = set(re.findall(r'^(hd_160_hb_t_[A-Za-z0-9_]+)\s*=', read(NEW[5]), re.M))
sp = set(re.findall(r'^hd_160_hb_s_([A-Za-z0-9_]+)_effect\s*=', gen, re.M))
for i in sp:
    if 'hd_160_hb_t_' + i not in tp:
        bad('缺模板 ' + i)
calls = set(re.findall(r'hd_160_hb_s_([A-Za-z0-9_]+)_effect = yes', read(NEW[4])))
if calls != sp:
    bad('on_action 与出场效果不一致 %d/%d' % (len(calls), len(sp)))
for i in sp:
    if not (set([i]) & chars):
        bad('出场人物不在 history ' + i)
noa = len(re.findall(r'^hd_160_hb_o_', read(NEW[4]), re.M))
print('  出场 %d 人，模板 %d，带效果 on_action %d' % (len(sp), len(tp), noa))

print('\n合计问题', problems)
sys.exit(1 if problems else 0)
