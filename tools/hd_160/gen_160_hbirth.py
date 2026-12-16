# -*- coding: utf-8 -*-
"""160 剧本：160–183 年出生的史实人物按年出场（hd_160_hb）。在 mod 根目录运行：
    python -X utf8 tools/hd_160/gen_160_hbirth.py

为什么要它：CK3 不生成 history/characters 里开局后才出生的人（hd_hb 存在的原因，见 tools/hd_hbirth/gen_hbirth.py 文件头）。
hd_hb 只管 184 年以后出生者；160 开局下 160.1.27–183.12.31 出生的人（刘备、孙策、孙权、诸葛亮一代）没人负责。
本生成器只给 160 开局写一份最小的同类系统，不读、不改 hd_hb 的生成器与产物，只复用 hd_hb 手写核心里的通用帮手效果
（hd_hb_save_court_effect、hd_hb_dynasty_house_effect、hd_hb_try_marry_effect、hd_hb_fill_*、hd_hb_clear_effect、hd_hb_pick_carrier_effect）
和它的临时作用域名（scope:hd_hb_father 等）。

规则（照 hd_hb）：
  - 名单：出生在 (160.1.26, 183.12.31] 的人；排除各剧本的虚构占位（county5 县令、hd_fill_、hd_jpfill_、hd_<剧本>_gov/chief/cishi、
    wj_184_county_、190 虚构商户等）与 DEDUP 里的同人异 ID（hd_hb 的「同一人物多ID.csv」已缺失，只按姓名+生年近似查出 3 对）。
  - 正常：生年 +16 以 16 岁出场；history 未满 16 岁去世：生年以 0 岁出场（不写六维，只留遗传特质）。
  - 每人按 ID 哈希固定到出场年的某一季；元旦给每个「年-季」桶排一个落在该季内的随机延迟 on_action（每年至多 4 个，免得挤占 1 万个带效果 on_action 的编号）。
  - 每人出场后留指针 global_var:hd_160_p_<id>（全部留）；次年元旦补跑上一年，补出载体死亡而丢失的人；游标落后的过去年份立即出场。
  - 父母：开局在世（生于 160.1.26 以前）的用 character:<id>；也在名单里、且不晚于本人出场的用指针；其余不挂（报告列出）。
  - 配偶：开局前出生的，或在名单里、不晚于本人出场年出场的，双方在世成年未婚才结婚（hd_hb_try_marry_effect）。
  - 礼仪：模板里把 160 年还没有的道佛礼仪改掉——张陵一系（家族 house_111010024044013、王朝 fengxian_zhang_dyn）信道教的统一为五斗米道，
    其余太平道、正一、五斗米道、上清、理学、禅宗、全真一律经学（与 160 开局 history 一致，原开局脚本 hd_160_character_rite_effect 已于 2026-12-15 搬进 history；太平道留给张角线创教后再改）。
  - 不按卒年处死。
输出：
  common/scripted_character_templates/zz_hd_160_hbirth_templates.txt
  common/scripted_effects/zz_hd_160_hbirth_generated_effects.txt
  common/on_action/zz_hd_160_hbirth_generated_on_actions.txt
  tools/hd_160/hbirth_160_report.txt
"""
import hashlib
import os
import re
import sys
from collections import defaultdict

MOD = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
GAME = r'D:/SteamLibrary/steamapps/common/Crusader Kings III/game'
START = (160, 1, 26)
LAST = (183, 12, 31)
P = 'hd_160_hb'
OUT_T = os.path.join(MOD, 'common/scripted_character_templates/zz_hd_160_hbirth_templates.txt')
OUT_E = os.path.join(MOD, 'common/scripted_effects/zz_hd_160_hbirth_generated_effects.txt')
OUT_O = os.path.join(MOD, 'common/on_action/zz_hd_160_hbirth_generated_on_actions.txt')
OUT_R = os.path.join(MOD, 'tools/hd_160/hbirth_160_report.txt')

EX_FILES = {'WJ_184_distributed_county_holders.txt', 'zz_hd_county5_fill_characters.txt', 'zz_hd_hole_fill_characters.txt',
            'zz_hd_190_fill_characters.txt', 'zz_hd_190_merchants_characters.txt', 'zz_hd_nbc_jpfill_characters.txt'}
EX_ID = re.compile(r'^(hd_fill_|hd_jpfill_|hd_fictional_|hd_\d+_(gov|chief|cishi)_|s\d+_|wj_184_county_)')
# 同人异 ID（姓名相同、生年相近，名单内两份都在）：跳过的 -> 保留的
DEDUP = {'guo_xian': 'xiping_guo_002',          # 郭宪 166
         'guanghan_li_shao': 'li_shao_2',       # 李邵（取生年较早者）
         'xingyang_yang_001': 'yang_ke'}        # 杨恪（取生年较早者）
LATE_RITES = {'taipingdao', 'zhengyi', 'wudoumidao', 'shangqing', 'daoxue', 'dhyana', 'quanzhen'}
ZHANG_HOUSE, ZHANG_DYN = 'house_111010024044013', 'fengxian_zhang_dyn'
QDAYS = [(1, 91), (92, 182), (183, 273), (274, 364)]

TOKEN = re.compile(r'"[^"]*"|[{}]|[<>!]?=|[^\s{}=<>"#]+|#[^\n]*')


def parse(text):
    toks = [t for t in TOKEN.findall(text) if not t.startswith('#')]
    pos = 0

    def block():
        nonlocal pos
        items = []
        while pos < len(toks):
            t = toks[pos]
            if t == '}':
                pos += 1
                return items
            if t == '{':
                pos += 1
                items.append((None, block()))
                continue
            if pos + 1 < len(toks) and toks[pos + 1] in ('=', '>=', '<=', '!=', '>', '<'):
                key = t
                pos += 2
                if pos < len(toks) and toks[pos] == '{':
                    pos += 1
                    items.append((key, block()))
                else:
                    items.append((key, toks[pos].strip('"') if pos < len(toks) else ''))
                    pos += 1
            else:
                items.append((None, t.strip('"')))
                pos += 1
        return items
    return block()


def read(p):
    return open(p, encoding='utf-8-sig', errors='replace').read()


def top_keys(dirs):
    keys = set()
    for d in dirs:
        for dp, _, fs in os.walk(d):
            for f in fs:
                if f.endswith('.txt'):
                    for k, _ in parse(read(os.path.join(dp, f))):
                        if k:
                            keys.add(k)
    return keys


def both(rel):
    return [os.path.join(MOD, rel), os.path.join(GAME, rel)]


def date(s):
    try:
        y, m, d = (int(x) for x in s.split('.'))
        return (y, m, d)
    except Exception:
        return None


cultures = top_keys(both('common/culture/cultures'))
houses = top_keys(both('common/dynasty_houses'))
dynasties = top_keys(both('common/dynasties'))
nicknames = top_keys(both('common/nicknames'))
faiths = top_keys([os.path.join(MOD, 'common/religion/faith_types')])
traits, personality = {}, set()
for d in both('common/traits'):
    for dp, _, fs in os.walk(d):
        for f in fs:
            if f.endswith('.txt'):
                for k, v in parse(read(os.path.join(dp, f))):
                    if k and isinstance(v, list):
                        traits[k] = any(kk == 'genetic' and vv == 'yes' for kk, vv in v)
                        if any(kk == 'category' and vv == 'personality' for kk, vv in v):
                            personality.add(k)
rites = {}
for dp, _, fs in os.walk(os.path.join(MOD, 'common/religion/rite_types')):
    for f in fs:
        if f.endswith('.txt'):
            for k, v in parse(read(os.path.join(dp, f))):
                if k and isinstance(v, list):
                    fa = [vv for kk, vv in v if kk == 'faith']
                    if fa:
                        rites[k] = fa[0]

H = {}
for f in sorted(os.listdir(os.path.join(MOD, 'history/characters'))):
    if not f.endswith('.txt'):
        continue
    for cid, body in parse(read(os.path.join(MOD, 'history/characters', f))):
        if not cid or not isinstance(body, list) or cid in H:
            continue
        c = dict(id=cid, file=f, traits=[], spouses=[], nick=None, birth=None, death=None)
        for k, v in body:
            if k is None:
                continue
            d = date(k)
            if d and isinstance(v, list):
                for kk, vv in v:
                    if kk == 'birth' and c['birth'] is None:
                        c['birth'] = d
                    elif kk == 'death' and c['death'] is None:
                        c['death'] = d
                    elif kk in ('add_spouse', 'add_matrilineal_spouse') and isinstance(vv, str):
                        c['spouses'].append(vv)
                    elif kk == 'give_nickname' and isinstance(vv, str):
                        c['nick'] = vv
            elif k == 'trait':
                c['traits'].append(v)
            elif isinstance(v, str):
                c[k] = v
        H[cid] = c

problems = defaultdict(list)


def selected(c):
    b = c['birth']
    return bool(b and START < b <= LAST and c['file'] not in EX_FILES and not EX_ID.match(c['id']) and c['id'] not in DEDUP)


L = {cid: c for cid, c in H.items() if selected(c)}


def pre_start(cid):
    c = H.get(cid)
    return bool(c and c['birth'] and c['birth'] <= START)


def resolve(cid):
    return DEDUP.get(cid, cid)


def infant(c):
    return bool(c['death'] and c['death'][0] - c['birth'][0] < 16)


def plan(c):
    b = c['birth'][0]
    return (b, 0, True) if infant(c) else (b + 16, 16, False)


order = sorted(L.values(), key=lambda c: (plan(c)[0], plan(c)[2], c['birth'], c['id']))


def rite_of(c):
    r = c.get('rite')
    if r in LATE_RITES:
        zhang = c.get('dynasty_house') == ZHANG_HOUSE or c.get('dynasty') == ZHANG_DYN
        new = 'wudoumidao' if zhang and r in ('zhengyi', 'wudoumidao', 'taipingdao', 'shangqing') else 'jingxue'
        if new != r:
            problems['礼仪改写（160 年尚无）'].append(f"{c['id']}:{r}->{new}")
        return new
    return r


def num(v):
    try:
        return float(v) if '.' in v else int(v)
    except Exception:
        return None


def template(c):
    cid = c['id']
    y, age, inf = plan(c)
    lines = [f'{P}_t_{cid} = {{\n', f'\tname = "{c.get("name", cid)}"\n', f'\tage = {age}\n',
             f'\tgender = {"female" if c.get("female") == "yes" else "male"}\n', '\tdynasty = none\n']
    cul = c.get('culture')
    if cul in cultures:
        lines.append(f'\tculture = culture:{cul}\n')
    else:
        problems['文化无效（改用默认）'].append(f'{cid}:{cul}')
    rite = rite_of(c)
    if rite in rites and rites[rite] in faiths:
        lines.append(f'\tfaith = faith:{rites[rite]}\n\trite = rite:{rite}\n')
    else:
        problems['礼仪无效（改用默认）'].append(f'{cid}:{rite}')
    if not inf:
        for s in ('diplomacy', 'martial', 'stewardship', 'intrigue', 'learning', 'prowess'):
            v = num(c.get(s, ''))
            if v is not None:
                lines.append(f'\t{s} = {int(v)}\n')
    h = num(c.get('health', ''))
    if h is not None:
        lines.append(f'\thealth = {h}\n')
    kept = []
    for t in c['traits']:
        if t not in traits:
            problems['特质无效（已丢弃）'].append(f'{cid}:{t}')
        elif inf and not traits[t]:
            continue
        elif t not in kept:
            kept.append(t)
    no_random = c.get('disallow_random_traits') == 'yes' or any(t in personality for t in kept)
    lines.append(f'\trandom_traits = {"no" if no_random else "yes"}\n')
    lines.extend(f'\ttrait = {t}\n' for t in kept)
    lines.append('}\n')
    after = []
    if c.get('sexuality') in ('heterosexual', 'homosexual', 'bisexual', 'asexual'):
        after.append(f'set_sexuality = {c["sexuality"]}')
    if c['nick']:
        if c['nick'] in nicknames:
            after.append(f'give_nickname = {c["nick"]}')
        else:
            problems['绰号无效（已丢弃）'].append(f'{cid}:{c["nick"]}')
    return lines, after


def ref_for(c, pid, year):
    pid = resolve(pid)
    if pid in L and pid != c['id']:
        if plan(L[pid])[0] <= year:
            return ('ptr', pid)
        problems['父母/配偶晚于本人出场，未挂'].append(f"{c['id']}<-{pid}")
        return None
    if pre_start(pid):
        return ('char', pid)
    problems['父母/配偶既非开局在世也不在名单'].append(f"{c['id']}<-{pid}")
    return None


def save(ref, name, ind):
    kind, i = ref
    if kind == 'char':
        return f'{ind}character:{i} ?= {{ save_scope_as = hd_hb_{name} }}\n'
    return f'{ind}if = {{ limit = {{ has_global_variable = {P}_p_{i} }} global_var:{P}_p_{i} ?= {{ save_scope_as = hd_hb_{name} }} }}\n'


spouse_map = defaultdict(set)
for c in H.values():
    for s in c['spouses']:
        a, b = resolve(c['id']), resolve(s)
        if a != b:
            spouse_map[a].add(b)
            spouse_map[b].add(a)

tpl = ['# 自动生成：tools/hd_160/gen_160_hbirth.py。160 开局专用（160–183 年出生者），不要手改，改 history 后重新运行生成器。\n']
spawn_fx, by_year = [], defaultdict(list)
for c in order:
    cid = c['id']
    y = plan(c)[0]
    lines, after = template(c)
    tpl.extend(lines)
    b = []
    fa = None
    for role in ('father', 'mother'):
        if c.get(role):
            r = ref_for(c, c[role], y)
            if r:
                b.append(save(r, role, '\t\t'))
                if role == 'father':
                    fa = r[1]
    house, dyn = c.get('dynasty_house'), c.get('dynasty')
    if house:
        if house in houses:
            follow = bool(fa) and fa in H and H[fa].get('dynasty_house') == house
            b.append(f'\t\thouse:{house} ?= {{ save_scope_as = hd_hb_house{" save_scope_as = hd_hb_follow" if follow else ""} }}\n')
        else:
            problems['家族无效（无家族出场）'].append(f'{cid}:{house}')
    elif dyn:
        if dyn in dynasties:
            b.append(f'\t\thd_hb_dynasty_house_effect = {{ DYN = {dyn} }}\n')
        else:
            problems['王朝无效（无家族出场）'].append(f'{cid}:{dyn}')
    b.append(f'\t\t{P}_spawn_effect = {{ ID = {cid} }}\n')
    post = []
    if after:
        post.append(f'\t\t\tif = {{ limit = {{ NOT = {{ exists = character:{cid} }} }} {" ".join(after)} }}\n')
    post.append(f'\t\t\tset_global_variable = {{ name = {P}_p_{cid} value = this }}\n')
    for s in sorted(spouse_map.get(cid, ())):
        if s in L and plan(L[s])[0] > y:
            continue  # 更晚出场的配偶由对方的出场块处理
        r = ref_for(c, s, y) if (s in L or pre_start(s)) else None
        if r:
            post.append(save(r, 'spouse', '\t\t\t'))
            post.append('\t\t\thd_hb_try_marry_effect = yes\n')
    b.append('\t\tscope:hd_hb_person ?= {\n' + ''.join(post) + '\t\t}\n')
    b.append('\t\thd_hb_clear_effect = yes\n')
    spawn_fx.append(f'# {c["birth"][0]} 生，{y} 年 {plan(c)[1]} 岁出场\n{P}_s_{cid}_effect = {{\n\tif = {{\n'
                    f'\t\tlimit = {{ NOT = {{ has_global_variable = {P}_p_{cid} }} }}\n' + ''.join(b) + '\t}\n}\n')
    by_year[y].append(cid)


def quarter(cid):
    return int(hashlib.md5(cid.encode('utf-8')).hexdigest(), 16) % 4


years = sorted(by_year)
eff = ['# 自动生成：tools/hd_160/gen_160_hbirth.py。160 开局专用，不要手改，改 history 后重新运行生成器。\n',
       f'# 名单 {len(order)} 人，出场年份 {years[0]}-{years[-1]}。核心在 zz_hd_160_hbirth_core_effects.txt。\n\n']
eff.extend(spawn_fx)
onact = ['# 自动生成：tools/hd_160/gen_160_hbirth.py。每个「出场年-季」一个延迟出场入口，由 hd_160_hb_y<年>_effect 排期。\n']
eff.append('\n# 当年排期：每个「年-季」桶一个随机延迟（落在该季内），挂在 hd_hb_carrier（核心效果选定）身上。\n')
for y in years:
    bk = defaultdict(list)
    for cid in by_year[y]:
        bk[quarter(cid)].append(cid)
    for q in sorted(bk):
        onact.append(f'{P}_o_{y}_q{q + 1} = {{ effect = {{\n' + ''.join(f'\t{P}_s_{i}_effect = yes\n' for i in bk[q]) + '} }\n')
    eff.append(f'{P}_y{y}_effect = {{\n\tscope:hd_hb_carrier ?= {{\n'
               + ''.join(f'\t\ttrigger_event = {{ on_action = {P}_o_{y}_q{q + 1} days = {{ {QDAYS[q][0]} {QDAYS[q][1]} }} }}\n' for q in sorted(bk))
               + '\t}\n}\n')
eff.append('\n# 立即出场：补跑过去年份、补出载体死亡而丢失的人；已出场者由指针跳过。\n')
for y in years:
    eff.append(f'{P}_c{y}_effect = {{\n' + ''.join(f'\t{P}_s_{i}_effect = yes\n' for i in by_year[y]) + '}\n')


def chain(kind, var):
    out = ''
    for i, y in enumerate(years):
        kw = 'if' if i == 0 else 'else_if'
        out += f'\t{kw} = {{ limit = {{ global_var:{var} = {y} }} {P}_{kind}{y}_effect = yes }}\n'
    return out


eff.append(f'\n{P}_dispatch_schedule_effect = {{\n' + chain('y', f'{P}_cursor') + '}\n'
           f'{P}_dispatch_now_effect = {{\n' + chain('c', f'{P}_sweep') + '}\n')

for path, data in ((OUT_T, tpl), (OUT_E, eff), (OUT_O, onact)):
    with open(path, 'w', encoding='utf-8-sig', newline='\n') as f:
        f.writelines(data)

refs = defaultdict(set)
pat = re.compile(r'character:([A-Za-z0-9_]+)')
gen = {os.path.normpath(p) for p in (OUT_T, OUT_E, OUT_O)}
for root in ('common', 'events', 'gui'):
    for dp, _, fs in os.walk(os.path.join(MOD, root)):
        for f in fs:
            p = os.path.normpath(os.path.join(dp, f))
            if p in gen or not f.endswith(('.txt', '.gui')):
                continue
            for m in pat.finditer(read(p)):
                if m.group(1) in L:
                    refs[m.group(1)].add(os.path.relpath(p, MOD).replace('\\', '/'))
# hd_hb（184 年以后出生者）的父母若在本名单，hd_hb 产物里仍写 character:<id>，160 开局下取不到
hb_eff = read(os.path.join(MOD, 'common/scripted_effects/zz_hd_hbirth_generated_effects.txt'))
hb_parent = sorted(set(m.group(1) for m in re.finditer(r'character:([A-Za-z0-9_]+) \?= \{ save_scope_as = hd_hb_(?:father|mother)', hb_eff) if m.group(1) in L))
per = defaultdict(int)
for c in order:
    per[plan(c)[0] // 5 * 5] += 1
rep = [f'160–183 年出生者出场（tools/hd_160/gen_160_hbirth.py）\n\n名单 {len(order)} 人；0 岁出场的夭折者 {sum(infant(c) for c in order)} 人；'
       f'出场年份 {years[0]}–{years[-1]}；带效果 on_action {sum(len(set(quarter(i) for i in by_year[y])) for y in years)} 个。\n'
       f'同人异 ID 跳过：{" ".join(f"{a}->{b}" for a, b in DEDUP.items())}\n\n每五年出场人数：\n']
rep += [f'  {k}–{k + 4}：{per[k]}\n' for k in sorted(per)]
rep.append(f'\n被现有脚本以 character:<id> 引用、160 开局下按 ID 取不到的：{len(refs)} 人（后续步骤改用 global_var:{P}_p_<id>）\n')
rep += [f'  {i}：{" ".join(sorted(v))}\n' for i, v in sorted(refs.items())]
rep.append(f'\nhd_hb 产物里以 character:<id> 挂作父母、在 160 开局下取不到的：{len(hb_parent)} 人：{" ".join(hb_parent)}\n')
for k, v in problems.items():
    rep.append(f'\n{k}（{len(v)}）：\n  ' + ' '.join(v) + '\n')
with open(OUT_R, 'w', encoding='utf-8', newline='\n') as f:
    f.writelines(rep)
print('people', len(order), 'years', years[0], years[-1], 'refs', len(refs), 'hb_parent', len(hb_parent),
      {k: len(v) for k, v in problems.items()})
