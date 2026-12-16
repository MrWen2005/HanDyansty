# -*- coding: utf-8 -*-
"""160 开局误触发扫描（实施记录 7）。在 mod 根目录运行：
    python -X utf8 tools/hd_160/scan_misfire_160.py [开局日，默认 160.1.26]

以给定开局日为前提，从全部入口做传递可达性排查，找「仍会把汉末/三国人物当成 184–220 年局面来处理」的脚本：
  入口：引擎 on_action（原版有同名块的）及其嵌套 on_actions、mod 内无人引用的 on_action、
        决议 / 互动 / 故事循环 / 局势 / scripted_gui / 活动 / 计谋 / 宣战理由 等顶层定义
  挡住：game_start_date 比较（含只由这类比较组成的 scripted_trigger，如 hdn_enabled_trigger）在该开局日下必假的
        on_action/事件 trigger、决议 is_shown 等、if/else_if/trigger_if 的 limit —— 其下内容不算可达
  命中：可达内容里
        (a) character:ID，ID 在 history/characters 的出生年在 125 至开局年之间（开局时已在世的汉末人物；
            开局以后才出生者在该局不生成，character:ID 无效，不列）
        (b) current_date / current_year 与 184–220 年之间的比较（写死日期窗口）
  分类：「直接点名」= 命中就在 on_action / 决议等入口块本身；「间接到达」= 经 scripted_effect / 事件 / 嵌套 on_action 到达
  豁免（160 专用，不列）：zz_hd_zj_* / zz_hd_hm_* / zz_hd_ec_* / zz_hd_160_* / zz_hd_historical_revolt_* 文件

输出 tools/hd_160/scan_misfire_160_report.txt。它只给候选与路径；是否真会误触发（旗标、变量挡没挡住）要人工判，
判定结果写在 docs/160剧本_实施记录_7_误触发旧脚本清理.md。
"""
import os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ref_graph as rg

DATE = sys.argv[1] if len(sys.argv) > 1 else '160.1.26'
EXPLAIN = sys.argv[2:]
START_YEAR = int(DATE.split('.')[0])   # 可选：列出这些旗标/变量在该开局日下的可达设置方及路径
OUT = 'tools/hd_160/scan_misfire_160_report.txt'
EXEMPT = re.compile(r'(zz_hd_zj_|zz_hd_hm_|zz_hd_ec_|zz_hd_160_|zz_hd_historical_revolt_)')
CHAR_RE = re.compile(r'^character:([A-Za-z0-9_]+)')
GUARD_KEYS = {'exists', 'has_global_variable', 'has_character_flag', 'has_variable', 'has_title',
              'has_game_rule', 'is_alive', 'game_start_date', 'current_date'}
AUTO_KINDS = {'on_action', 'story_cycles', 'situation', 'struggle'}
SHOWN_KEYS = ('is_shown', 'potential', 'is_valid', 'can_start', 'trigger', 'is_shown_check',
              'allowed_for_character', 'allowed_against_character', 'valid_to_start')
SCRIPT_ONLY = ('story_cycles', 'situation', 'confederation_types')   # 只能由脚本创建，不当入口

g = rg.Graph()
births = rg.char_births()
van_oa = rg.vanilla_on_action_names()
g.unborn = frozenset(c for c, b in births.items() if b > int(DATE.split('.')[0]))


def blocked(d, as_root=False):
    if d.kind in ('event', 'on_action'):
        return g.def_blocked(d, DATE)
    if d.kind in ('effect', 'trigger') or (d.kind in g.callable_kinds and not as_root):
        return False   # 脚本直接 start_war / create_story 等不看宣战理由的 allowed_*
    for c in d.body:
        if c.key in SHOWN_KEYS and isinstance(c.val, list) and g.eval_trigger_list(c.val, DATE) is False:
            return True
    return False


def scan(nodes, hits, guards):
    """date 敏感遍历：收集命中 (类型, 内容, 行, 守卫列表)。"""
    for nd in nodes:
        k = nd.key
        if isinstance(nd.val, list):
            if k in ('if', 'else_if', 'trigger_if', 'trigger_else_if', 'while'):
                lim = [c for c in nd.val if c.key == 'limit' and isinstance(c.val, list)]
                if lim and g.eval_trigger_list(lim[0].val, DATE) is False:
                    continue
                gs = guards + (guard_tokens(lim[0].val) if lim else [])
                scan(nd.val, hits, gs)
                continue
            if k in ('limit', 'trigger') and g.eval_trigger_list(nd.val, DATE) is False:
                continue
            if k and CHAR_RE.match(k):
                chk(k, nd.line, hits, guards)
            scan(nd.val, hits, guards)
        else:
            if k and CHAR_RE.match(k):
                chk(k, nd.line, hits, guards)
            if isinstance(nd.val, str) and CHAR_RE.match(nd.val):
                chk(nd.val, nd.line, hits, guards)
            if k == 'current_date' and isinstance(nd.val, str):
                y = rg.parse_date(nd.val)
                if y and 184 <= y[0] <= 220:
                    hits.append(('date', 'current_date %s %s' % (nd.op, nd.val), nd.line, guards))
            if k == 'current_year' and isinstance(nd.val, str) and nd.val.isdigit() and 184 <= int(nd.val) <= 220:
                hits.append(('date', 'current_year %s %s' % (nd.op, nd.val), nd.line, guards))


def chk(tok, line, hits, guards):
    cid = CHAR_RE.match(tok).group(1)
    b = births.get(cid)
    # 开局日以后才出生的 history 人物在该局里不会生成（160 局改由 hd_160_hb 用模板新建、只记指针），character:ID 引用无效，不算命中
    if b is not None and 125 <= b <= START_YEAR:
        hits.append(('char', '%s(%d)' % (cid, b), line, guards))


def guard_tokens(nodes, out=None):
    out = [] if out is None else out
    for c in nodes:
        if c.key in GUARD_KEYS and isinstance(c.val, str):
            out.append('%s%s%s' % (c.key, c.op, c.val))
        elif c.key in ('NOT', 'AND', 'OR', 'NOR') and isinstance(c.val, list):
            sub = guard_tokens(c.val, [])
            if sub:
                out.append('%s{%s}' % (c.key, ' '.join(sub)))
        elif c.key and c.key.startswith(('global_var:', 'character:')) and isinstance(c.val, list):
            sub = guard_tokens(c.val, [])
            if sub:
                out.append('%s{%s}' % (c.key, ' '.join(sub)))
    return out


def own_guards(d):
    for c in d.body:
        if c.key == 'trigger' and isinstance(c.val, list):
            return guard_tokens(c.val)
    return []


# ---------- 入口 ----------
referenced = set()
for key in g.defs:
    for tgt, f, ln in g.edges(key):
        referenced.add(tgt)
roots = []
for (kind, name), ds in g.defs.items():
    if kind == 'on_action':
        if name in van_oa or (kind, name) not in referenced:
            roots.append((kind, name))
    elif kind not in SCRIPT_ONLY + ('effect', 'trigger', 'event', 'script_values', 'scripted_modifiers',
                      'customizable_localization', 'event_backgrounds', 'event_themes', 'effect_localization',
                      'trigger_localization', 'messages', 'bookmarks', 'culture', 'dynasty_houses', 'coat_of_arms',
                      'game_rules', 'traits', 'religion', 'governments', 'laws', 'buildings'):
        roots.append((kind, name))

# 多源 BFS：记父节点（取最短路径），入口块被挡住的不进
def bfs():
    g._edges.clear()
    parent = {}
    order = collections.deque()
    for r in roots:
        if all(blocked(d, True) for d in g.defs[r]):
            continue
        if r not in parent:
            parent[r] = None
            order.append(r)
    while order:
        cur = order.popleft()
        for tgt, f, ln in g.edges(cur, DATE):
            if tgt in g.defs and tgt not in parent:
                if all(blocked(d) for d in g.defs[tgt]):
                    continue
                parent[tgt] = cur
                order.append(tgt)
    return parent


# 旗标/变量静态推断：读到的名字若在 160 下没有任何可达设置方（mod 可达定义、history、原版都没有），读取视为假。
# 迭代到不动点（死名单只增不减）。参数化设置（含 $）按正则排除。
READ_RE = re.compile(r'^(?:global_var|var|local_var):([A-Za-z0-9_]+)$')
fixed_set = rg.history_setters(date=DATE) | rg.vanilla_setters()
param_res = []
all_reads = set()
for key, ds in g.defs.items():
    for d in ds:
        st = rg.setters_in(d.body, set())
        for n in st:
            if '$' in n:
                param_res.append(re.compile('^' + re.sub(r'\\\$[A-Za-z_]+\\\$', '.*', re.escape(n)) + '$'))
for n in list(fixed_set):
    if '$' in n:
        param_res.append(re.compile('^' + re.sub(r'\\\$[A-Za-z_]+\\\$', '.*', re.escape(n)) + '$'))


def collect_reads(nodes):
    for nd in nodes:
        if isinstance(nd.val, str) and nd.op == '=':
            if nd.key == 'exists':
                m = READ_RE.match(nd.val)
                if m:
                    all_reads.add(m.group(1))
            elif nd.key in ('has_global_variable', 'has_character_flag', 'has_variable'):
                all_reads.add(nd.val)
        if isinstance(nd.val, list):
            collect_reads(nd.val)


for key, ds in g.defs.items():
    for d in ds:
        collect_reads(d.body)
param_res = [r for r in param_res if len(r.pattern.replace('.*', '').replace('\\', '')) >= 7]
candidates = set(n for n in all_reads if n not in fixed_set and not any(r.match(n) for r in param_res))

print('读取名 %d，固定设置方 %d，参数化 %d，候选 %d' % (len(all_reads), len(fixed_set), len(param_res), len(candidates)))
# 最小不动点：先假定候选名字都没有设置方，逐轮把可达设置方加回（可达集只增不减），可破「A 设 B、B 才开 A」这类循环
live_set = set()
for it in range(30):
    dead = set(n for n in candidates if n not in live_set)
    g.dead_vars = frozenset(dead)
    parent = bfs()
    new_live = set()
    for key in parent:
        for d in g.defs[key]:
            if not blocked(d):
                rg.setters_in(d.body, new_live, g, DATE)
    print('第 %d 轮：可达定义 %d，160 下无设置方的旗标/变量 %d' % (it + 1, len(parent), len(dead)))
    if new_live <= live_set:
        break
    live_set |= new_live
g.dead_vars = frozenset(dead)
parent = bfs()


def root_of(k):
    path = [k]
    while parent.get(path[-1]) is not None:
        path.append(parent[path[-1]])
    return list(reversed(path))


for nm in EXPLAIN:
    print('== %s：%s' % (nm, '160 下无设置方（读取视为假）' if nm in dead else ('固定设置方（history/原版）' if nm in fixed_set else '有可达设置方')))
    for key in parent:
        for d in g.defs[key]:
            if not blocked(d) and nm in rg.setters_in(d.body, set(), g, DATE):
                print('   %s:%s [%s:%d]  路径 %s' % (key[0], key[1], d.file, d.line, ' -> '.join('%s:%s' % p for p in root_of(key))))

# ---------- 命中 ----------
rows = []
for key in parent:
    for d in g.defs[key]:
        if EXEMPT.search(d.file) or blocked(d):
            continue
        hits = []
        scan(d.body, hits, own_guards(d))
        if not hits:
            continue
        path = root_of(key)
        direct = key[0] not in ('effect', 'trigger', 'event')
        rows.append((path[0], key, d, hits, path, direct))


def fmt_key(k):
    return '%s:%s' % k


auto = [r for r in rows if r[0][0] in AUTO_KINDS]
manual = [r for r in rows if r[0][0] not in AUTO_KINDS]

with open(OUT, 'w', encoding='utf-8') as fo:
    fo.write('# 160 开局（%s）误触发候选扫描 —— scan_misfire_160.py 生成，勿手改\n' % DATE)
    fo.write('# 入口 %d 个，可达定义 %d 个；命中定义：自动入口 %d、玩家/AI 选择入口 %d\n' % (
        len(roots), len(parent), len(auto), len(manual)))
    fo.write('# 已按「160 下无可达设置方的旗标/变量读取为假」剪枝（静态推断，%d 个名字），剪掉的分支不列\n\n' % len(dead))
    for title, sub in (('一、自动入口（on_action / 故事 / 局势）', auto), ('二、玩家或 AI 选择的入口（决议 / 互动 / 计谋 / scripted_gui 等）', manual)):
        fo.write('=' * 100 + '\n' + title + '\n' + '=' * 100 + '\n')
        for cat, flag in (('【直接点名】', True), ('【间接到达】', False)):
            fo.write('\n' + cat + '\n')
            for root, key, d, hits, path, direct in sorted((r for r in sub if r[5] == flag), key=lambda r: (r[0], r[1])):
                chars = sorted(set(h[1] for h in hits if h[0] == 'char'))
                dates = sorted(set(h[1] for h in hits if h[0] == 'date'))
                fo.write('- %s  [%s:%d]\n' % (fmt_key(key), d.file, d.line))
                if not direct:
                    fo.write('    路径: %s\n' % ' -> '.join(fmt_key(p) for p in path))
                if chars:
                    fo.write('    人物: %s\n' % ' '.join(chars[:25]) + ('' if len(chars) <= 25 else ' …共%d' % len(chars)))
                if dates:
                    fo.write('    日期窗: %s\n' % ' | '.join(dates))
                gs = sorted(set(x for h in hits for x in h[3]))
                if gs:
                    s = ' ; '.join(gs)
                    fo.write('    守卫: %s\n' % (s[:400] + (' …' if len(s) > 400 else '')))
print('写出 %s：自动入口命中 %d（直接 %d），选择入口命中 %d' % (
    OUT, len(auto), sum(1 for r in auto if r[5]), len(manual)))
