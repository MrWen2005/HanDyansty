# -*- coding: utf-8 -*-
"""160 误触发清理（实施记录 7）自查。在 mod 根目录运行：
    python -X utf8 tools/hd_160/check_palace_cleanup.py

查：
  1. 改动文件对 tools/hd_160/baseline_before/fix_palace 的快照：BOM、换行符不变；花括号配平
  2. 被删的事件 / 效果 / 触发器 / on_action / 本地化键：全仓库（common / events / gui / history / localization）
     去注释后无残留引用
  3. 190 开局：190 开局脚本用到的事件 / 效果 / 旗标仍存在
  4. 各剧本开局日下，从全部入口出发的可达定义集合：改前（快照覆盖回去）与改后比较。
     改后 = 改前 − 被删定义，即为与改前一致；被删定义若在改前可达，列出它在改前的入口路径
"""
import os, re, sys, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ref_graph as rg, time
T0 = time.time()

BASE = 'tools/hd_160/baseline_before/fix_palace'      # 第一轮改前
BASE2 = 'tools/hd_160/baseline_before/fix_palace2'    # 第二轮改前（第一轮改后）
problems = 0


def bad(msg):
    global problems
    problems += 1
    print('  !!', msg)


DELETED = {
    ('on_action', 'hd_palace_crisis_on_death'),
    ('trigger', 'hd_palace_crisis_conditions_met'),
    ('event', 'hd_anti_regent.0091'),
    ('event', 'hd_world_news.0002'), ('event', 'hd_world_news.0003'), ('event', 'hd_world_news.0004'),
}
for i in '0001 0002 0003 0004 0005 0006 0007 0015 0016 0020 0021 0022 0090'.split():
    DELETED.add(('event', 'hd_palace_crisis.' + i))
for e in ('hd_force_start_palace_crisis_effect hd_try_start_palace_crisis_effect hd_force_dong_celestial_effect '
          'hd_force_dong_regency_effect hd_palace_purge_effect hd_dong_lock_succession_effect '
          'hd184r_meiguo_create_effect hd184r_meiguo_add_bingzhou_effect hd184r_mei_move_dejure_effect '
          'hd184r_mei_drop_kingdom_effect hds_dong_arrived_effect hd_dong_arrival_release_liangzhou_dukes_effect').split():
    DELETED.add(('effect', e))
# 第二轮（boki 12-15 同意）：曹操、袁绍早期线入场部分与零调用旧定义
DELETED2 = {('event', 'hd_palace_crisis.0024'), ('event', 'hd_anti_regent.0005')}
for i in '0001 0002 0003 0004 0006 0090 0094'.split():
    DELETED2.add(('event', 'hd_cao_chain.' + i))
for e in ('hd4_cao_dispatch_stage_effect hd4_cao_escape_effect hd4_yuan_arrive_effect hd4_yuan_recovery_effect '
          'hd_cao_abort_chenliu_migration_effect hd_ding_lu_branch_abort_effect hd_palace_crisis_cleanup_effect '
          'hd_yuan_cancel_bohai_migration_effect hd_yuan_retry_bohai_migration_effect').split():
    DELETED2.add(('effect', e))
DELETED_ALL = DELETED | DELETED2
DELETED_LOC = re.compile(r'^\s*(hd_palace_crisis\.00(?:01|02|03|04|05|07|15|16|21|22)\.[\w.]+'
                         r'|hd_world_news\.000[234]\.[\w.]+|hd184r_meiguo_name(?:_adj)?|hd_cao_chain\.\d+\.[\w.]+)\s*:')


def strip_comments(t):
    out = []
    for line in t.split('\n'):
        q = False
        buf = []
        for ch in line:
            if ch == '"':
                q = not q
            if ch == '#' and not q:
                break
            buf.append(ch)
        out.append(''.join(buf))
    return '\n'.join(out)


def balance(t):
    t = strip_comments(t)
    t = re.sub(r'"[^"\n]*"', '""', t)
    d = 0
    for ch in t:
        if ch == '{':
            d += 1
        elif ch == '}':
            d -= 1
            if d < 0:
                return d
    return d


# ---------- 1 ----------
print('1. 编码、换行、括号')
def files_in(b):
    return sorted(os.path.relpath(f, b).replace('\\', '/') for f in glob.glob(b + '/**/*', recursive=True) if os.path.isfile(f))


base_files = files_in(BASE)
base2_files = files_in(BASE2)
for base, rels in ((BASE2, base2_files), (BASE, [r for r in base_files if r not in base2_files])):
  for rel in rels:
    ob = open(os.path.join(base, rel), 'rb').read()
    if not os.path.exists(rel):
        print('   已删文件', rel)
        continue
    nb = open(rel, 'rb').read()
    if (ob[:3] == b'\xef\xbb\xbf') != (nb[:3] == b'\xef\xbb\xbf'):
        bad('BOM 变了 ' + rel)
    o_crlf, n_crlf = b'\r\n' in ob, b'\r\n' in nb
    if o_crlf != n_crlf:
        bad('换行符变了 ' + rel)
    if n_crlf and nb.count(b'\r\n') != nb.count(b'\n'):
        bad('CRLF 文件里混入 LF ' + rel)
    if rel.endswith('.txt'):
        b = balance(nb.decode('utf-8-sig'))
        if b != 0:
            bad('括号不平 %s（%d）' % (rel, b))
    print('   ok', rel, 'CRLF' if n_crlf else 'LF', 'BOM' if nb[:3] == b'\xef\xbb\xbf' else 'noBOM')

# ---------- 2 ----------
print('2. 残留引用（去注释）')
names = sorted(set(n for k, n in DELETED_ALL))
pat = re.compile(r'(?<![\w.])(' + '|'.join(re.escape(n) for n in names) + r')(?![\w])')
hits = 0
for sub, exts in (('common', ('.txt',)), ('events', ('.txt',)), ('gui', ('.gui', '.txt')), ('history', ('.txt',)),
                  ('localization', ('.yml',))):
    for f in glob.glob(sub + '/**/*', recursive=True):
        if not f.endswith(exts) or not os.path.isfile(f):
            continue
        t = rg.read_text(f)
        if sub == 'localization':
            for ln, line in enumerate(t.split('\n'), 1):
                if DELETED_LOC.match(line):
                    bad('本地化残留键 %s:%d %s' % (f, ln, line.strip()[:80]))
                    hits += 1
                # 本地化正文里引用被删事件（极少见）
                for m in pat.finditer(line.split(':', 1)[1] if ':' in line else ''):
                    if not m.group(1).startswith('hd_palace_crisis.0023'):
                        bad('本地化正文提到被删定义 %s:%d %s' % (f, ln, m.group(1)))
                        hits += 1
            continue
        t2 = strip_comments(t)
        for m in pat.finditer(t2):
            ln = t2.count('\n', 0, m.start()) + 1
            bad('残留引用 %s:%d %s' % (f, ln, m.group(1)))
            hits += 1
print('   残留 %d 处' % hits)

# ---------- 3 ----------
print('3. 190 开局脚本用到的事件 / 效果 / 旗标')
g_now = rg.Graph()
s190 = rg.read_text('common/scripted_effects/zz_hd_190_startup_effects.txt')
oa190 = rg.read_text('common/on_action/zz_hd_190_startup.txt') if os.path.exists('common/on_action/zz_hd_190_startup.txt') else ''
for ev in sorted(set(re.findall(r'\b(hd_palace_crisis\.\d+|hd_anti_regent\.\d+|hd_dong_aftermath\.\d+|hd_world_news\.\d+)\b', strip_comments(s190 + oa190)))):
    ok = ('event', ev) in g_now.defs
    print('   事件 %s %s' % (ev, '存在' if ok else '缺失'))
    if not ok:
        bad('190 用到的事件缺失 ' + ev)
for nd in rg.parse(s190) + rg.parse(oa190):
    pass
refs = set()
for key in [k for k in g_now.defs if any(d.file in ('common/scripted_effects/zz_hd_190_startup_effects.txt', 'common/on_action/zz_hd_190_startup.txt') for d in g_now.defs[k])]:
    for tgt, f, ln in g_now.edges(key):
        refs.add(tgt)
missing = [r for r in refs if r not in g_now.defs]
print('   190 开局两文件引用的 effect/trigger/事件/on_action：%d 个，全部有定义：%s' % (len(refs), '是' if not missing else '否'))
for r in sorted(refs & DELETED_ALL):
    bad('190 开局引用了被删定义 %s:%s' % r)
for flag in ('hd_palace_crisis_started', 'hd_palace_he_jin_killed', 'hd_palace_purge_completed', 'hds_dong_entered',
             'hd_hev_184_deposition', 'hd_hev_184_dingyuan_killed', 'hd_hev_184_yuan_flee', 'hd_dong_arrival_liangzhou_released'):
    readers = []
    for f in glob.glob('common/**/*.txt', recursive=True) + glob.glob('events/**/*.txt', recursive=True):
        t = strip_comments(rg.read_text(f))
        for m in re.finditer(r'(exists\s*=\s*global_var:|has_global_variable\s*=\s*|has_character_flag\s*=\s*)' + flag + r'\b', t):
            readers.append(f.replace('\\', '/'))
    print('   旗标 %s：190 仍预置；读取方 %s' % (flag, sorted(set(readers)) or '无（只剩写入，无害）'))

# ---------- 4 ----------
print('4. 各开局日可达集：改前 vs 改后')
OURS = set(files_in(BASE)) | set(files_in(BASE2))


def overlay_of(bases):
    ov = {}
    for b in bases:   # 靠后的优先
        for rel in files_in(b):
            if rel.endswith('.txt') and (rel.startswith('common/') or rel.startswith('events/')):
                ov[rel] = rg.read_text(os.path.join(b, rel))
    return ov


g_now = rg.Graph()   # 与改前图同一时刻读盘，减少他人并行改文件的干扰
g_orig = rg.Graph(overlay=overlay_of([BASE2, BASE]))   # 第一轮改前
g_mid = rg.Graph(overlay=overlay_of([BASE2]))          # 第二轮改前
births = rg.char_births()
van = rg.vanilla_on_action_names()
SKIP_ROOT = ('effect', 'trigger', 'event', 'script_values', 'scripted_modifiers', 'customizable_localization',
             'event_backgrounds', 'event_themes', 'effect_localization', 'trigger_localization', 'messages',
             'bookmarks', 'culture', 'dynasty_houses', 'coat_of_arms', 'game_rules', 'traits', 'religion',
             'governments', 'laws', 'buildings', 'story_cycles', 'situation', 'confederation_types')


def roots_of(g):
    referenced = set()
    for key in g.defs:
        for tgt, f, ln in g.edges(key):
            referenced.add(tgt)
    rs = []
    for (kind, name) in g.defs:
        if kind == 'on_action':
            if name in van or (kind, name) not in referenced:
                rs.append((kind, name))
        elif kind not in SKIP_ROOT:
            rs.append((kind, name))
    return rs


def reach(g, date, exclude=frozenset()):
    g._edges.clear()
    g.unborn = frozenset(c for c, b in births.items() if b > int(date.split('.')[0]))
    par = {}
    dq = collections.deque()
    for r in roots_of(g):
        if r in exclude:
            continue
        if any(not g.def_blocked(d, date) for d in g.defs[r]):
            par[r] = None
            dq.append(r)
    while dq:
        cur = dq.popleft()
        for tgt, f, ln in g.edges(cur, date):
            if tgt in exclude:
                continue
            if tgt in g.defs and tgt not in par and any(not g.def_blocked(d, date) for d in g.defs[tgt]):
                par[tgt] = cur
                dq.append(tgt)
    return par


# 本次新加闸门的入口（改前在这些开局下可达、改后挡住属预期）
NEW_GATED = {('on_action', 'hd_legendary_weapons_after_lobby')}


dates = sorted(set(re.findall(r'start_date\s*=\s*([\d.]+)', ''.join(rg.read_text(f) for f in glob.glob('common/bookmarks/bookmarks/*.txt')))),
               key=lambda d: rg.parse_date(d))
for stage, g_old, deleted, gated in (('第一轮+第二轮合计（第一轮改前 → 现在）', g_orig, DELETED_ALL, NEW_GATED),
                                     ('第二轮（第二轮改前 → 现在）', g_mid, DELETED2, set())):
    print('  == ' + stage)
    for date in dates:
        old = reach(g_old, date)
        new = reach(g_now, date)
        lost = set(old) - set(new)
        gained = set(new) - set(old)
        lost_other = lost - deleted
        # 运行期间被他人改动/新建的文件里的定义不算（工作树有别人的并行改动）
        busy = set(k for k in (lost | gained) if any(os.path.exists(d.file) and os.path.getmtime(d.file) > T0 - 1800
                                                       and d.file not in OURS for d in (g_now.defs.get(k) or g_old.defs.get(k) or [])))
        if busy:
            print('      他人近 30 分钟内改动的文件里的定义，不计：' + ', '.join('%s:%s' % k for k in sorted(busy)))
        lost_other -= busy
        gained = gained - busy
        print('   %-10s 改前 %d 改后 %d；少了 %d（其中被删定义 %d）多了 %d' % (date, len(old), len(new), len(lost), len(lost & deleted), len(gained)))
        if date in ('190.1.1', '218.1.1') and lost & deleted:
            print('      少掉的被删定义：' + ', '.join('%s:%s' % k for k in sorted(lost & deleted)))
        if lost_other:
            alt = reach(g_old, date, exclude=frozenset(deleted | gated))
            unexpected = sorted(k for k in lost_other if k in alt)
            print('      另有 %d 个定义改后不可达，改前只经被删定义%s到达（预期）%s' % (
                len(lost_other) - len(unexpected), '或新闸门入口' if gated else '',
                '：' + ', '.join('%s:%s' % k for k in sorted(lost_other)) if date in ('160.1.26', '190.1.1', '218.1.1') else ''))
            for k in unexpected:
                bad('%s 开局下 %s:%s 改后不可达，且改前另有入口' % (date, k[0], k[1]))
        if gained:
            bad('%s 开局下多出可达定义：%s' % (date, sorted(gained)[:20]))

print('\n问题数：%d' % problems)
sys.exit(1 if problems else 0)
