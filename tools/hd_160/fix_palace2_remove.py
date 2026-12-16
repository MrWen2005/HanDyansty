# -*- coding: utf-8 -*-
"""160 误触发清理第二轮（实施记录 7 第八节）。在 mod 根目录运行：
    python -X utf8 tools/hd_160/fix_palace2_remove.py          # 只算删除清单（不改文件）
    python -X utf8 tools/hd_160/fix_palace2_remove.py --apply  # 按当前磁盘内容定点删除

第一步「切断入口」（定点删分支，不删整块定义）：
  - hd4_cao_tick_effect：曹操早期线入场与分派分支（读 hd4_cao_early_requested / hd_cao_early_story_* 开 hd4_cao_stage）。
    其后的 hd4_cao_companions_effect 分支保留：190 开局 hd190_rewards_effect → hd4_cao_finish_early_effect 会设 hd_cao_early_story_completed
  - hd4_tick_effect：袁绍 hd4_yuan_recovery_effect 的调用（入场旗标四个全部无人设置）
  - hd_historical_migration_on_death：曹操分支（四个旗标全部无人设置）
第二步：零调用旧定义（boki 12-15 同意删除，逐个核过调用者）
第三步：不动点——改前有调用者、切断后调用者全死的定义一并删除；连同其本地化键
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ref_graph as rg
from fix_palace_remove import remove_block, code_part

APPLY = '--apply' in sys.argv

ZERO_CALL = [('event', 'hd_palace_crisis.0024'), ('effect', 'hd_palace_crisis_cleanup_effect'),
             ('effect', 'hd_yuan_retry_bohai_migration_effect'), ('effect', 'hd_ding_lu_branch_abort_effect')]


def read(p):
    raw = open(p, 'rb').read()
    return raw.startswith(b'\xef\xbb\xbf'), raw.decode('utf-8-sig')


def write(p, bom, text):
    open(p, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + text.encode('utf-8'))


def find_block(text, start_pat, from_pos=0):
    """返回 start_pat 匹配处所在行起、到配对右括号所在行（含）末尾的 (s, e)。"""
    m = re.compile(start_pat, re.M).search(text, from_pos)
    if not m:
        return None
    s = text.rfind('\n', 0, m.start()) + 1
    i = text.index('{', m.start())
    d = 0
    j = i
    q = False
    while j < len(text):
        c = text[j]
        if c == '"':
            q = not q
        elif c == '#' and not q:
            j = text.find('\n', j)
            continue
        elif not q and c == '{':
            d += 1
        elif not q and c == '}':
            d -= 1
            if d == 0:
                break
        j += 1
    e = text.find('\n', j)
    e = len(text) if e < 0 else e + 1
    return s, e


def cut_entries(texts):
    """在内存里做第一步，返回 {rel: new_text}。"""
    out = {}
    # 1. hd4_cao_tick_effect
    rel = 'common/scripted_effects/zzzzzz_hd4_cao_effects.txt'
    t = texts[rel]
    tick = find_block(t, r'^hd4_cao_tick_effect\s*=\s*\{')
    body = t[tick[0]:tick[1]]
    # 首个子块：if NOT hd_cao_early_story_completed（早期线入场与分派）
    b1 = find_block(body, r'^\tif\s*=\s*\{', body.index('\n') + 1)
    assert 'hd4_cao_early_requested' in body[b1[0]:b1[1]] and 'hd4_cao_dispatch_stage_effect' in body[b1[0]:b1[1]]
    body3 = body[:b1[0]] + '\t# 2026-12-15 曹操早期线入场与分派（hd4_cao_stage）删除：入场旗标只由已删的宫变链设置。\n' + body[b1[1]:]
    out[rel] = t[:tick[0]] + body3 + t[tick[1]:]
    # 2. hd4_tick_effect 里袁绍 recovery 调用
    rel = 'common/scripted_effects/zzzzzz_hd4_core_effects.txt'
    t = texts[rel]
    blk = find_block(t, r'^\tcharacter:yuan_shao \?= \{', t.index('hd4_tick_effect = {'))
    seg = t[blk[0]:blk[1]]
    assert 'hd4_yuan_recovery_effect' in seg and seg.count('{') == 3
    out[rel] = t[:blk[0]] + '\t# 2026-12-15 袁绍早期线 hd4_yuan_recovery_effect 删除：入场旗标只由已删的宫变链设置\n' + t[blk[1]:]
    # 3. hd_historical_migration_on_death 曹操分支
    rel = 'common/on_action/zz_hd_palace_crisis_on_actions.txt'
    t = texts[rel]
    eol = '\r\n' if '\r\n' in t else '\n'
    old_trig = ("""		root = {
			OR = {
				AND = {
					this = character:cao_cao
					OR = {
						has_character_flag = hd_cao_early_story_pending
						has_character_flag = hd_cao_early_story_started
						has_character_flag = hd_cao_chenliu_migration_pending
						has_character_flag = hd_cao_chenliu_migration_started
					}
				}
				AND = {
					this = character:yuan_shao
					OR = {
						AND = {
							exists = global_var:hd_anti_regent_pending_leader
							global_var:hd_anti_regent_pending_leader = root
						}
						has_character_flag = hd_yuan_bohai_migration_started
						has_character_flag = hd_yuan_bohai_migration_pending
						has_character_flag = hd_yuan_bohai_arrived
						has_character_flag = hd_anti_regent_creation_pending
					}
				}
			}
		}
""")
    new_trig = ("""		root = {
			this = character:yuan_shao
			OR = {
				AND = {
					exists = global_var:hd_anti_regent_pending_leader
					global_var:hd_anti_regent_pending_leader = root
				}
				has_character_flag = hd_yuan_bohai_arrived
				has_character_flag = hd_anti_regent_creation_pending
			}
		}
""")
    old_eff = ("""		if = {
			limit = { root = { this = character:cao_cao } }
			root = { hd_cao_abort_chenliu_migration_effect = yes }
		}
		else = { root = { hd_yuan_abort_bohai_migration_effect = yes } }
""")
    new_eff = """		root = { hd_yuan_abort_bohai_migration_effect = yes }
"""
    for a, b in ((old_trig, new_trig), (old_eff, new_eff)):
        a2, b2 = a.replace('\n', eol), b.replace('\n', eol)
        assert t.count(a2) == 1, a[:60]
        t = t.replace(a2, b2)
    t = t.replace('hd_historical_migration_on_death = {' + eol,
                  '# 2026-12-15 曹操分支删除（四个旗标只由已删的宫变链设置）；袁绍分支两个同类旗标一并去掉' + eol +
                  'hd_historical_migration_on_death = {' + eol, 1)
    out[rel] = t
    return out


def main():
    files = rg.collect_files()
    texts = {}
    for rel in ('common/scripted_effects/zzzzzz_hd4_cao_effects.txt', 'common/scripted_effects/zzzzzz_hd4_core_effects.txt',
                'common/on_action/zz_hd_palace_crisis_on_actions.txt'):
        texts[rel] = read(rel)[1]
    cut = cut_entries(texts)
    g_old = rg.Graph()
    g_new = rg.Graph(overlay=cut)
    rev_old = g_old.callers()
    rev_new = g_new.callers()
    dead = set(ZERO_CALL)
    for k in ZERO_CALL:
        assert k in g_old.defs and not rev_old.get(k), ('不是零调用', k)
    changed = True
    while changed:
        changed = False
        for k in g_new.defs:
            if k in dead or not rev_old.get(k):
                continue
            live = [c for c in rev_new.get(k, ()) if c not in dead]
            if not live:
                dead.add(k)
                changed = True
    print('删除清单（%d）：' % len(dead))
    for k in sorted(dead):
        print('  %s:%s  [%s]  改前调用者 %s' % (k[0], k[1], ', '.join('%s:%d' % (d.file, d.line) for d in g_new.defs[k]),
                                         sorted('%s:%s' % c for c in rev_old.get(k, ()))))
    if not APPLY:
        return dead, g_new
    for rel, t in cut.items():
        bom, _ = read(rel)
        write(rel, bom, t)
        print('切断入口', rel)
    byfile = {}
    for k in dead:
        for d in g_new.defs[k]:
            byfile.setdefault(d.file, []).append(k[1])
    for rel, names in sorted(byfile.items()):
        bom, t = read(rel)
        lines = t.splitlines(keepends=True)
        for n in names:
            lines, ok = remove_block(lines, n)
            print(('删 ' if ok else '跳过 ') + rel + ' :: ' + n)
        rest = ''.join(lines)
        write(rel, bom, rest)
    return dead, g_new


if __name__ == '__main__':
    main()
