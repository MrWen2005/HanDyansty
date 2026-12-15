# -*- coding: utf-8 -*-
"""160 苍天已死剧本头衔历史生成器（2026-12-14，由 tools/hd_580/gen_580_titles.py 改造）。

输入：
  tools/hd_160/base_89_titles.txt     89 剧本头衔文件（底稿，2026-12-14 原样冻结；生成器从不读自己的输出）
  tools/hd_160/changes_160.txt        160 改动表（写法见该文件开头）
  history/titles/*.txt                除 160 自己三个文件以外的全部头衔历史：取 160.1.25 的有效值（撤销用），
                                      以及 (160.1.27, 184.1.1] 之间的条目（键检查的「下一个覆盖者」）
  history/characters/*.txt            人物生卒
  common/landed_titles/*.txt          头衔层级（找「法理属某郡的县」）
输出：
  history/titles/zz_hd_160_titles.txt   只写 160.1.26；键集合照 89 底稿逐行沿用（县只写 holder + 底稿已有的 government / liege）
  history/titles/zz_hd_160_undo.txt     只写 160.1.27：160 文件写过的每个头衔、每个键逐字写回 160.1.25 的有效值
  tools/hd_160/gen_160_report.txt

与 580 生成器的不同（docs/160剧本_实施记录_2_开局剧本第一步.md）：
  1 底稿行正则换成 89.1.30；虚构前缀 hd_89_(gov|chief|cishi)_ -> hd_160_*，hd_jpfill_89_ -> hd_jpfill_160_。
  2 89 底稿的县不写 liege：随郡换人的县按「法理上级是该郡、且底稿持有者与该郡原持有者相同」找，不看县的 liege。
  3 键检查的覆盖者：160 写了而 160.1.25 无值的键——holder 撤销写 0；liege / government 必须在 (160.1.27, 184.1.1]
    之间有同头衔同键的条目（全部文件，含多行块），否则报错（撤销不掉会漏进 184 底板）。
  4 日本补全（jpfill）、乐浪新县两个生成器负责的头衔整行排除，160 文件与撤销文件都不写。
  5 不重算世族头衔（照 89：除南阳刘氏一个外不给持有人；刘氏那一个与张角营地写在手写的 zz_hd_160_special_titles.txt）。
用法：python -I -X utf8 tools/hd_160/gen_160_titles.py
"""
import os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from geo import ROOT, load_titles, load_chars, load_hist, val, alive, load_zh

DATE, UNDO_DATE = '160.1.26', '160.1.27'
D, PRE, UND, NEXT = (160, 1, 26), (160, 1, 25), (160, 1, 27), (184, 1, 1)
BASE = os.path.join(HERE, 'base_89_titles.txt')
CHANGES = os.path.join(HERE, 'changes_160.txt')
TD = os.path.join(ROOT, 'history', 'titles')
OUT = os.path.join(TD, 'zz_hd_160_titles.txt')
UNDO = os.path.join(TD, 'zz_hd_160_undo.txt')
REPORT = os.path.join(HERE, 'gen_160_report.txt')
OWN = ('zz_hd_160_titles.txt', 'zz_hd_160_undo.txt', 'zz_hd_160_special_titles.txt')
OTHER_GEN = ('zz_hd_nbc_jpfill_titles.txt', 'zz_hd_lelang_new_counties.txt')
RANK = {'h': 5, 'e': 4, 'k': 3, 'd': 2, 'c': 1, 'b': 0}
LINE = re.compile(r'^(\S+) = \{ 89\.1\.30 = \{ (.*?) \} \}(.*)$')
FICT = re.compile(r'^hd_89_(gov|chief|cishi)_(\w+)$')
NEWFICT = ('hd_160_gov_', 'hd_160_chief_', 'hd_160_cishi_', 'hd_jpfill_160_')


def parse_fields(s):
    toks = s.split()
    f = collections.OrderedDict()
    for i in range(0, len(toks), 3):
        if toks[i + 1] != '=':
            raise ValueError(s)
        f[toks[i]] = toks[i + 2]
    return f


def rename(h):
    m = FICT.match(h or '')
    if m:
        return f'hd_160_{m.group(1)}_{m.group(2)}'
    return re.sub(r'^hd_jpfill_89_', 'hd_jpfill_160_', h) if h else h


def main():
    parent, tier, capital, landless = load_titles(ROOT + '/common/landed_titles')
    chars = load_chars(ROOT + '/history/characters')
    zh = load_zh()
    hist = load_hist(TD, skip=OWN)
    pre = lambda t, f: val(hist, t, f, PRE)
    rep = []

    other_gen = set()
    for fn in OTHER_GEN:
        for line in open(os.path.join(TD, fn), encoding='utf-8-sig'):
            m = re.match(r'^([a-z]_\w+) = \{', line)
            if m:
                other_gen.add(m.group(1))

    # ---- 底稿 ----
    entry = collections.OrderedDict()
    skipped_other = []
    for raw in open(BASE, encoding='utf-8-sig').read().replace('\r\n', '\n').split('\n'):
        m = LINE.match(raw)
        if not m:
            continue
        if m.group(1) in other_gen:
            skipped_other.append(m.group(1))
            continue
        entry[m.group(1)] = [parse_fields(m.group(2)), m.group(3)]
    base = {t: dict(e[0]) for t, e in entry.items()}

    cmds = []
    for raw in open(CHANGES, encoding='utf-8').read().split('\n'):
        s = raw.split('#', 1)[0].split()
        if s:
            cmds.append(s)
    swaps = {s[1]: s[2] for s in cmds if s[0] == 'SWAP'}
    named = set(swaps.values())

    for t, (f, tail) in entry.items():
        h = f.get('holder')
        f['holder'] = swaps[h] if h in swaps else rename(h)
    cur = {t: e[0].get('holder') for t, e in entry.items()}   # 改名后、改动表前的持有者

    def need(t, add=False):
        if t not in tier:
            raise SystemExit('头衔不存在: ' + t)
        if t not in entry:
            if not add:
                raise SystemExit('底稿没有此头衔: ' + t)
            entry[t] = [collections.OrderedDict(), f' # {zh.get(t, "")}' if zh.get(t) else '']
            base[t] = {}
            cur[t] = None
            rep.append(f'底稿没有、新写入的头衔 {t}（{zh.get(t, "")}）')

    def setk(f, k, v):
        if v is not None and v != '-':
            f[k] = v

    for s in cmds:
        op = s[0]
        if op == 'SWAP':
            continue
        if op == 'SET':
            need(s[1], add=True)
            f = entry[s[1]][0]
            f['holder'] = s[2]
            setk(f, 'liege', s[3])
            setk(f, 'government', s[4] if len(s) > 4 else None)
            named.add(s[2])
            rep.append(f'SET {s[1]}（{zh.get(s[1], "")}）: {cur[s[1]]} -> {s[2]}  主君 {s[3]}')
        elif op == 'DUCHY':
            d, h, lg = s[1], s[2], s[3]
            gov = s[4] if len(s) > 4 else None
            need(d)
            old = cur[d]
            f = entry[d][0]
            f['holder'] = h
            setk(f, 'liege', lg)
            setk(f, 'government', gov)
            named.add(h)
            moved = []
            for c, (cf, _) in entry.items():
                if tier.get(c) == 'c' and parent.get(c) == d and cur[c] == old:
                    cf['holder'] = h
                    if gov and 'government' in cf:
                        cf['government'] = gov
                    if 'liege' in cf:
                        cf['liege'] = lg
                    moved.append(c)
            rep.append(f'郡 {d}（{zh.get(d, "")}）: {old} -> {h}  主君 {lg}；随郡换人的县 {len(moved)}：{" ".join(moved)}')
        elif op == 'LIEGE':
            need(s[1])
            entry[s[1]][0]['liege'] = s[2]
            rep.append(f'LIEGE {s[1]}（{zh.get(s[1], "")}）: {base[s[1]].get("liege")} -> {s[2]}')
        elif op == 'COUNTY':
            c, h = s[1], s[2]
            need(c)
            cf = entry[c][0]
            old = cf['holder']
            cf['holder'] = h
            if len(s) > 3 and s[3] != '-' and 'liege' in cf:
                cf['liege'] = s[3]
            if len(s) > 4 and s[4] != '-' and 'government' in cf:
                cf['government'] = s[4]
            named.add(h)
            rep.append(f'COUNTY {c}（{zh.get(c, "")}）: {old} -> {h}')
        else:
            raise SystemExit('改动表无法识别: ' + ' '.join(s))

    # ---- 持有者白名单：只能是新虚构前缀或改动表点名的人 ----
    bad = [(t, f.get('holder')) for t, (f, _) in entry.items()
           if f.get('holder') not in (None, '0') and not f['holder'].startswith(NEWFICT) and f['holder'] not in named]
    if bad:
        raise SystemExit('持有者不在白名单（应 SWAP 或在改动表点名）: %r' % bad[:40])

    # ---- 在世检查：虚构人物文件未生成时跳过它们 ----
    dead = [(t, f['holder']) for t, (f, _) in entry.items() if f.get('holder') not in (None, '0')
            and not f['holder'].startswith('hd_jpfill_160_')
            and not (f['holder'].startswith(NEWFICT) and f['holder'] not in chars)
            and not alive(chars, f['holder'], D)]
    if dead:
        raise SystemExit('持有者 160.1.26 不在世或未定义: %r' % dead[:60])

    # ---- 160.1.25 仍有在世持有者、160 不写的头衔（应当只有 h_china 刘志） ----
    leftover = [(t, pre(t, 'holder')) for t in tier if t not in entry and t not in other_gen
                and pre(t, 'holder') not in (None, '0') and alive(chars, pre(t, 'holder'), D)]
    # ---- 160.1.25 持有者已死、160 不写的头衔（县会留在死人名下） ----
    dead_left = [(t, pre(t, 'holder')) for t in tier if t not in entry and t not in other_gen
                 and pre(t, 'holder') not in (None, '0') and not alive(chars, pre(t, 'holder'), D)]
    if dead_left:
        raise SystemExit('160.1.25 挂在死人名下、160 又不写的头衔: %r' % dead_left[:40])

    # ---- 键检查 ----
    def covered_later(t, k):
        return any(UND < e[0] <= NEXT for e in hist.get(t, {}).get(k, ()))
    classA, nokey = [], []
    for t, (f, _) in entry.items():
        for k in f:
            if pre(t, k) is None:
                if k == 'holder':
                    classA.append((t, k, f[k], '撤销写 0'))
                elif covered_later(t, k):
                    classA.append((t, k, f[k], '(160.1.27, 184.1.1] 同键覆盖，撤销不写'))
                else:
                    nokey.append((t, k, f[k]))
    if nokey:
        raise SystemExit('写了 160.1.25 无值、184.1.1 前也无人覆盖的键（撤销不掉）: %r' % nokey[:40])

    # ---- 输出 ----
    def section(t):
        return {'h': 0, 'e': 1, 'k': 2, 'd': 3, 'c': 4}[tier[t]]
    heads = ['######## 霸权 ########', '######## 帝国 ########', '######## 州 ########', '######## 郡 ########', '######## 县 ########']
    groups = collections.defaultdict(list)
    for t in entry:
        groups[section(t)].append(t)
    out = ['# 160 年剧本「苍天已死」头衔历史。由 tools/hd_160/gen_160_titles.py 生成，勿手改：改 tools/hd_160/changes_160.txt 后重跑。',
           '# 底稿是 89 剧本的头衔文件（tools/hd_160/base_89_titles.txt），键集合逐行沿用；计划见 docs/160剧本_甲_开局剧本_计划.md。',
           '# 只写 160.1.26 一个日期（汉延熹三年正月丙申朔）。160 夹在 89 与 184 底板之间，次日由 zz_hd_160_undo.txt 逐字撤销，保护 184 底板（190 及以后各剧本的回放基础）。',
           '# h_china 不写（历史 146.8.1 起已是刘志）。张角营地、南阳刘氏家族头衔见 zz_hd_160_special_titles.txt；日本补全、乐浪新县由各自生成器写。']
    undo = ['# 160 剧本头衔条目的撤销：开局次日 160.1.27 把 zz_hd_160_titles.txt 写过的每个头衔、每个键逐字恢复成 160.1.25 的有效值。',
            '# 开局之后的历史不执行，160 开局读不到本文件；190 等开局重放时 160 条目在此撤销，再由 184.1.1 底板与各剧本文件覆盖。',
            '# 160.1.25 没有持有者的头衔写 holder = 0（县一律有原持有者，即 89 那批）。由 tools/hd_160/gen_160_titles.py 生成，勿手改。',
            '']
    for i, hd in enumerate(heads):
        ts = groups.get(i, [])
        if not ts:
            continue
        out.append(hd)
        for t in ts:
            f, tail = entry[t]
            out.append(f'{t} = {{ {DATE} = {{ ' + ' '.join(f'{k} = {v}' for k, v in f.items()) + f' }} }}{tail}')
            uf = []
            for k in f:
                pv = pre(t, k)
                if pv is None:
                    if k == 'holder':
                        pv = '0'
                    else:
                        continue
                uf.append(f'{k} = {pv}')
            undo.append(f'{t} = {{ {UNDO_DATE} = {{ ' + ' '.join(uf) + f' }} }}{tail}')
        out.append('')
    while out and out[-1] == '':
        out.pop()
    open(OUT, 'w', encoding='utf-8-sig', newline='\r\n').write('\n'.join(out) + '\n')
    open(UNDO, 'w', encoding='utf-8-sig', newline='\r\n').write('\n'.join(undo) + '\n')

    rep.append('')
    rep.append(f'== 底稿中由日本补全 / 乐浪新县生成器负责、整行排除的头衔 {len(skipped_other)} ==')
    rep.append(' '.join(skipped_other))
    rep.append('')
    rep.append(f'== 160.1.25 持有者仍在世、160 不写而沿用的头衔 {len(leftover)} ==')
    for t, ph in leftover:
        rep.append(f'{t}（{zh.get(t, "")}）: {ph}')
    rep.append('')
    rep.append(f'== A 类键（160.1.25 无值）{len(classA)} ==')
    for t, k, v, how in classA:
        rep.append(f'{t}（{zh.get(t, "")}） {k} = {v}：{how}')
    open(REPORT, 'w', encoding='utf-8', newline='\n').write('\n'.join(rep) + '\n')
    print('written', OUT, len(entry), 'titles; classA', len(classA), '; skipped other-gen', len(skipped_other), '; leftover', leftover)


main()
