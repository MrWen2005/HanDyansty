# -*- coding: utf-8 -*-
"""160 苍天已死剧本头衔静态校验（2026-12-14，由 tools/hd_160/validate_160.py 改造）。不启动游戏，只按文件实算。

用法：python -X utf8 tools/hd_160/validate_160.py [--no-replay]（要 numpy、PIL，不能加 -I）
输出：tools/hd_160/validate_160_report.md

一、开局日 160.1.26（读 history/titles 全部文件，按文件名序、文件内先后取各头衔当日的 holder / liege / government）：
  1. 每个头衔的持有者已在 history/characters 定义，且当日在世（已出生、未死亡）
  2. liege 指向的头衔当日有持有者
  3. 同一持有者的各头衔，主君（liege 头衔的持有者，指向自己的不算）一致
  4. 封臣头衔等级低于 liege 头衔
  5. 有地县（landed_titles 里带男爵领省份、非 landless）全部有持有者
二、顶层势力的连通块：省份按 provinces.png 逐像素相邻，排除海、河、湖、不可通行地块，加上 adjacencies.csv 的跨越；
  按县连通。每个顶层势力取首府县所在块为主块，其余块逐个列出（飞地）。
三、重放比对：tools/hd_160/baseline_before/（改动前冻结的 history/titles、history/characters、common/landed_titles）
  与当前文件，分别重放其余 15 个开局日与 184.1.1（184 底板，190 及以后各剧本的回放基础），所有头衔的 holder、liege、government 逐项比对。
五、顶层势力（liege = 0）及县数；断言（见 checks）。
六、新人物：hd_160_ 史实人物列出生卒；虚构郡守、刺史、首领（含 jpfill 160、county5 s160）在 89.1.30 与 184.1.1 都不在世、160.1.26 在世且成年；无地者列出。
七、全库人物引用（father / mother / killer / 配偶 / 头衔持有者）指向未定义人物的，与改动前比对，只报新增。
"""
import os, re, sys, json, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from geo import ROOT, load_titles, load_hist, load_chars, alive, val, load_zh, dk
import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
D = (160, 1, 26)
OTHER = ['22.11.13', '89.1.30', '184.1.1', '190.1.1', '218.1.1', '253.3.1', '263.9.20', '304.11.20',
         '346.12.10', '370.2.13', '404.3.24', '466.1.9', '528.5.18', '550.2.2', '580.6.23', '617.6.23']
RANK = {'h': 5, 'e': 4, 'k': 3, 'd': 2, 'c': 1, 'b': 0}
REPORT = os.path.join(HERE, 'validate_160_report.md')
BASE = os.path.join(HERE, 'baseline_before')


def county_provinces(lt_dir):
    import pdx
    cp = collections.defaultdict(list)

    def walk(items, cur):
        for k, o, v in items:
            if not isinstance(v, list):
                if k == 'province' and cur and v.isdigit():
                    cp[cur].append(int(v))
                continue
            walk(v, k if (k and k.startswith('c_')) else cur)
    for f in sorted(glob.glob(lt_dir + '/*.txt')):
        walk(pdx.load(f), None)
    return cp


def ranges(key):
    s = set()
    for line in open(ROOT + '/map_data/default.map', encoding='utf-8-sig', errors='ignore'):
        m = re.match(r'^\s*(\w+)\s*=\s*(RANGE|LIST)\s*\{([^}]*)\}', line)
        if not m or m.group(1) not in key:
            continue
        nums = [int(x) for x in m.group(3).split() if x.lstrip('-').isdigit()]
        if m.group(2) == 'RANGE' and len(nums) == 2:
            s.update(range(nums[0], nums[1] + 1))
        else:
            s.update(nums)
    return s


def county_adjacency(cp):
    cache = os.path.join(HERE, '_adj160_cache.json')
    if os.path.exists(cache):
        return {k: set(v) for k, v in json.load(open(cache, encoding='utf-8')).items()}
    im = np.asarray(Image.open(ROOT + '/map_data/provinces.png').convert('RGB'))
    key = (im[:, :, 0].astype(np.uint32) << 16) | (im[:, :, 1].astype(np.uint32) << 8) | im[:, :, 2].astype(np.uint32)
    pairs = set()
    for a, b in ((key[:, :-1], key[:, 1:]), (key[:-1, :], key[1:, :])):
        m = a != b
        lo = np.minimum(a[m], b[m]).astype(np.uint64)
        hi = np.maximum(a[m], b[m]).astype(np.uint64)
        pairs.update(np.unique((lo << np.uint64(32)) | hi).tolist())
    color2id = {}
    for line in open(ROOT + '/map_data/definition.csv', encoding='utf-8-sig', errors='ignore'):
        p = line.strip().split(';')
        if len(p) >= 4 and p[0].isdigit():
            try:
                color2id[(int(p[1]) << 16) | (int(p[2]) << 8) | int(p[3])] = int(p[0])
            except ValueError:
                pass
    blocked = ranges({'sea_zones', 'river_provinces', 'lakes', 'impassable_mountains', 'impassable_seas'})
    p2c = {p: c for c, ps in cp.items() for p in ps}
    adj = collections.defaultdict(set)

    def link(a, b):
        ca, cb = p2c.get(a), p2c.get(b)
        if ca and cb and ca != cb and a not in blocked and b not in blocked:
            adj[ca].add(cb)
            adj[cb].add(ca)
    for code in pairs:
        a, b = color2id.get(code >> 32), color2id.get(code & 0xFFFFFFFF)
        if a is not None and b is not None:
            link(a, b)
    for line in open(ROOT + '/map_data/adjacencies.csv', encoding='utf-8-sig', errors='ignore'):
        p = line.split(';')
        if len(p) > 2 and p[0].strip().isdigit() and p[1].strip().isdigit():
            link(int(p[0]), int(p[1]))
    json.dump({k: sorted(v) for k, v in adj.items()}, open(cache, 'w', encoding='utf-8'))
    return adj


def state(hist, titles, date):
    st = {}
    for t in titles:
        h = val(hist, t, 'holder', date)
        if h is None:
            continue
        st[t] = (h, val(hist, t, 'liege', date), val(hist, t, 'government', date))
    return st


def main():
    out = ['# 160 苍天已死剧本头衔静态校验报告', '', '由 tools/hd_160/validate_160.py 生成。未进游戏。', '']
    sub = lambda n: {'landed_titles': ROOT + '/common/landed_titles', 'titles': ROOT + '/history/titles', 'characters': ROOT + '/history/characters'}[n]
    parent, tier, capital, landless = load_titles(sub('landed_titles'))
    zh = load_zh()
    chars = load_chars(sub('characters'))
    hist = load_hist(sub('titles'))
    cp = county_provinces(ROOT + '/common/landed_titles')
    st = state(hist, tier, D)
    holder = {t: s[0] for t, s in st.items() if s[0] and s[0] != '0'}
    nm = lambda t: f'{t}（{zh.get(t, "")}）'

    errs = collections.defaultdict(list)
    for t, h in holder.items():
        if h not in chars:
            errs['1 持有者未定义'].append(f'{nm(t)} {h}')
        elif not alive(chars, h, D):
            errs['1 持有者开局日不在世'].append(f'{nm(t)} {h} 生{chars[h].get("birth")} 卒{chars[h].get("death")}')
    for t, h in holder.items():
        lg = st[t][1]
        if lg and lg != '0':
            if lg not in tier:
                errs['2 liege 头衔不存在'].append(f'{nm(t)} -> {lg}')
            elif lg not in holder:
                errs['2 liege 头衔无持有者'].append(f'{nm(t)} -> {nm(lg)}')
            elif RANK[tier[lg]] <= RANK[tier[t]]:
                errs['4 封臣头衔不低于主君头衔'].append(f'{nm(t)} -> {nm(lg)}')
    # 89 底稿的县（及部分郡）不写 liege：无 liege 时，取同一持有者其他头衔里级别最高、写了 liege 的那个的主君
    eff_lg = {}
    for t, h in holder.items():
        lg = st[t][1]
        if lg and lg != '0':
            continue
        if not lg:
            cand = sorted((RANK[tier[x]], x) for x in holder if holder[x] == h and st[x][1] not in (None,) and RANK[tier[x]] > RANK[tier[t]])
            if cand:
                eff_lg[t] = st[cand[-1][1]][1]

    def lg_of(t):
        lg = st.get(t, (None, None))[1]
        return eff_lg.get(t, lg) if not lg else lg

    lords = collections.defaultdict(set)
    for t, h in holder.items():
        lg = lg_of(t)
        lh = holder.get(lg) if lg and lg != '0' else None
        if lh != h:
            lords[h].add(lh)
    for h, s in lords.items():
        if len(s) > 1:
            ts = sorted(t for t in holder if holder[t] == h)
            errs['3 同一持有者主君不一致'].append(f'{h}: 主君 {sorted(map(str, s))}；头衔 ' + ' '.join(f'{t}->{lg_of(t)}' for t in ts))
    landed_c = [c for c in cp if c in tier and c not in landless]
    for c in sorted(landed_c):
        if c not in holder:
            errs['5 有地县无持有者'].append(nm(c))
    out.append('## 一、开局日 160.1.26')
    out.append('')
    out.append(f'头衔有持有者 {len(holder)} 个；有地县 {len(landed_c)} 个。')
    for k in ['1 持有者未定义', '1 持有者开局日不在世', '2 liege 头衔不存在', '2 liege 头衔无持有者',
              '3 同一持有者主君不一致', '4 封臣头衔不低于主君头衔', '5 有地县无持有者']:
        v = errs.get(k, [])
        out.append(f'- 检查 {k}：{len(v)} 处')
        for x in v[:60]:
            out.append(f'  - {x}')
    out.append('')

    # 连通块
    adj = county_adjacency(cp)

    def top_of(t):
        seen = 0
        while seen < 12:
            lg = lg_of(t)
            if not lg or lg == '0' or lg not in holder:
                return holder.get(t)
            t = lg
            seen += 1
        return holder.get(t)
    realm = collections.defaultdict(set)
    for c in landed_c:
        if c in holder:
            realm[top_of(c)].add(c)

    def comps(cs):
        cs = set(cs)
        seen, res = set(), []
        for c in sorted(cs):
            if c in seen:
                continue
            comp, q = {c}, [c]
            seen.add(c)
            while q:
                x = q.pop()
                for y in adj.get(x, ()):
                    if y in cs and y not in seen:
                        seen.add(y)
                        comp.add(y)
                        q.append(y)
            res.append(comp)
        return sorted(res, key=lambda z: (-len(z), sorted(z)[0]))

    def primary(h):
        ts = [t for t in holder if holder[t] == h]
        return max(ts, key=lambda x: (RANK[tier[x]], x in ('h_china', 'e_han', 'e_mongolia', 'k_uuii_goguryeo_region', 'k_balhae', 'd_golong', 'd_hd_yellow_turbans', 'd_fuyu'), x)) if ts else None
    out.append('## 二、顶层势力连通块（飞地）')
    out.append('')
    out.append('主块 = 首府县所在块（无则取最大块）。下表只列有飞地的势力；每块列出所含郡与县数。')
    out.append('')
    n_realm = 0
    for top in sorted(realm, key=lambda h: -len(realm[h])):
        cs = realm[top]
        cc = comps(cs)
        if len(cc) <= 1:
            continue
        n_realm += 1
        pt = primary(top)
        cap = capital.get(pt)
        while cap and tier.get(cap) != 'c':
            cap = capital.get(cap)
        main = next((z for z in cc if cap in z), cc[0])
        out.append(f'- **{top}**（{nm(pt)}，{len(cs)} 县，{len(cc)} 块）主块 {len(main)} 县')
        for z in cc:
            if z is main:
                continue
            ds = collections.Counter(parent.get(c) for c in z)
            out.append(f'  - 飞地 {len(z)} 县：' + '、'.join(f'{zh.get(d, d)}{n}' for d, n in ds.most_common()) +
                       '（' + '、'.join(zh.get(c, c) for c in sorted(z)[:12]) + ('…' if len(z) > 12 else '') + '）')
    out.append(f'\n有飞地的顶层势力 {n_realm} 个。\n')

    # 重放比对
    if '--no-replay' not in sys.argv:
        out.append('## 三、其余 15 个开局与 184.1.1 重放比对（改动前 / 改动后）')
        out.append('')
        b_parent, b_tier, _, _ = load_titles(BASE + '/landed_titles')
        b_hist = load_hist(BASE + '/titles')
        ren = lambda s: s
        all_t = set(tier) | set(b_tier)
        total = 0
        for ds in OTHER:
            d = dk(ds)
            a = {t: tuple(ren(x) for x in v) for t, v in state(b_hist, all_t, d).items()}
            b = state(hist, all_t, d)
            norm = lambda v: v and tuple(None if x in (None,) else x for x in v)
            diffs = []
            for t in sorted(set(a) | set(b)):
                va, vb = a.get(t), b.get(t)
                # 没有任何条目与「holder = 0」等价，不算差异
                if (va is None or va[0] == '0') and (vb is None or vb[0] == '0'):
                    continue
                if va != vb:
                    diffs.append((t, va, vb))
            total += len(diffs)
            out.append(f'- {ds}：{len(diffs)} 处差异')
            for t, va, vb in diffs[:40]:
                out.append(f'  - {nm(t)} 前 {va} → 后 {vb}')
            if len(diffs) > 40:
                out.append(f'  - ……另 {len(diffs) - 40} 处')
        out.append(f'\n合计 {total} 处。\n')
    # 五、顶层势力
    out.append('## 五、顶层势力与县数')
    out.append('')
    tops = sorted(realm, key=lambda h: -len(realm[h]))
    for h in tops:
        if len(realm[h]) >= 3:
            out.append(f'- {h}（{nm(primary(h))}）：{len(realm[h])} 县')
    small = [h for h in tops if len(realm[h]) < 3]
    out.append(f'- 另有 {len(small)} 个 3 县以下的顶层势力')
    def lord_of(t):
        lg = lg_of(t)
        return holder.get(lg) if lg and lg != '0' else None
    top0 = lambda t: st.get(t, (None, '?'))[1] in ('0', None)
    def titles_of(h):
        return [t for t in holder if holder[t] == h]
    emp = 'liu_zhi'
    gov_of = lambda t: st.get(t, (None, None, None))[2]
    checks = [
        ('h_china 持有者是桓帝 liu_zhi', holder.get('h_china') == emp),
        ('h_china 为顶层（liege = 0）', top0('h_china')),
        ('e_han 持有者是 liu_zhi 且为顶层', holder.get('e_han') == emp and top0('e_han')),
        ('k_uuii_sili 持有者是 liu_zhi', holder.get('k_uuii_sili') == emp),
        ('檀石槐 tan_shi_huai 持 e_mongolia、k_otuken、k_xianbei、d_xixianbei，e_mongolia 为顶层',
         all(holder.get(t) == 'tan_shi_huai' for t in ('e_mongolia', 'k_otuken', 'k_xianbei', 'd_xixianbei')) and top0('e_mongolia')),
        ('檀石槐的所有头衔都无外主', all(lord_of(t) in (None, 'tan_shi_huai') for t in titles_of('tan_shi_huai'))),
        ('慕容 changli_murong_murong、拓跋盖 tuoba_gai 有地且是檀石槐封臣',
         all(titles_of(x) and all(lord_of(t) == 'tan_shi_huai' for t in titles_of(x)) for x in ('changli_murong_murong', 'tuoba_gai'))),
        ('张角 zhang_jiao 持 d_hd_yellow_turbans，顶层，政体 landless_adventurer_government',
         holder.get('d_hd_yellow_turbans') == 'zhang_jiao' and top0('d_hd_yellow_turbans') and gov_of('d_hd_yellow_turbans') == 'landless_adventurer_government'),
        ('张角只持营地一个头衔', titles_of('zhang_jiao') == ['d_hd_yellow_turbans']),
        ('段颎 duan_jiong_2 持 d_longxi，主君为凉州刺史头衔', holder.get('d_longxi') == 'duan_jiong_2' and st['d_longxi'][1] == 'k_uuii_liangzhou'),
        ('居车儿 hd_160_ju_che_er 持 d_hexi，主君天子', holder.get('d_hexi') == 'hd_160_ju_che_er' and lord_of('d_hexi') == emp),
        ('滇那 hd_160_dian_na 持 d_golong 且为顶层', holder.get('d_golong') == 'hd_160_dian_na' and top0('d_golong')),
        ('夫台 hd_160_fu_tai 持 k_balhae、d_fuyu，d_fuyu 为顶层', holder.get('k_balhae') == 'hd_160_fu_tai' and holder.get('d_fuyu') == 'hd_160_fu_tai' and top0('d_fuyu')),
        ('遂成 korean_go_goguryeo_35 持 k_uuii_goguryeo_region 且为顶层', holder.get('k_uuii_goguryeo_region') == 'korean_go_goguryeo_35' and top0('k_uuii_goguryeo_region')),
        ('南阳刘氏家族头衔 c_hd_nf_pengcheng_liu 由 liu_zhi 持有', holder.get('c_hd_nf_pengcheng_liu') == emp),
        ('十二州刺史（k_uuii_*，司隶、高句丽除外）都是天子封臣',
         all(lord_of(t) == emp for t in holder if t.startswith('k_uuii_') and t not in ('k_uuii_sili', 'k_uuii_goguryeo_region'))),
    ]
    for k, ok in checks:
        out.append(f'- 断言 {k}：{"通过" if ok else "失败"}')
    out.append('')
    # 三、新人物生卒
    out.append('## 六、新人物生卒')
    out.append('')
    hist_new = []
    for cid, c in chars.items():
        if not re.match(r'^hd_160_(?!gov_|chief_|cishi_)', cid):
            continue
        b, d = c.get('birth'), c.get('death')
        hist_new.append(f'{cid} 生{b} 卒{d}' + ('（89 开局在世！）' if alive(chars, cid, (89, 1, 30)) else '')
                        + ('（184.1.1 在世！）' if alive(chars, cid, (184, 1, 1)) else '')
                        + ('' if alive(chars, cid, D) else '（160 开局不在世！）'))
    out.append(f'史实新人物 {len(hist_new)} 人：')
    out += [f'  - {x}' for x in sorted(hist_new)]
    held_set = set(holder.values())
    for label, pat in (('160 虚构郡守、刺史、首领', r'^hd_160_(gov|chief|cishi)_'), ('jpfill 160 首领', r'^hd_jpfill_160_'), ('county5 s160 县令', r'^hd_fill_c5_s160_')):
        fict = sorted(x for x in chars if re.match(pat, x))
        bad = []
        for x in fict:
            c = chars[x]
            b = c.get('birth')
            adult = b and ((D[0] - b[0]) - ((D[1], D[2]) < b[1:])) >= 16
            if alive(chars, x, (89, 1, 30)) or alive(chars, x, (184, 1, 1)) or not alive(chars, x, D) or not adult:
                bad.append(f'{x} 生{b} 卒{c.get("death")}')
        landless_f = sorted(x for x in fict if x not in held_set)
        out.append(f'{label} {len(fict)} 人；89.1.30 或 184.1.1 在世、160.1.26 不在世或未成年的：{len(bad)} 人' + ('：' + '、'.join(bad[:30]) if bad else ''))
        out.append(f'  其中开局无地 {len(landless_f)} 人' + ('：' + '、'.join(landless_f[:30]) if landless_f else ''))
    old = [x for x in held_set if re.match(r'^hd_(89_|fill_c5_s89_|jpfill_89_)', x)]
    out.append(f'160 开局仍持有头衔的 89 虚构人物：{len(old)} 人' + ('：' + '、'.join(sorted(old)) if old else ''))
    out.append('')
    # 四、悬空引用
    def dangling(char_dir, title_dir):
        ids = set()
        refs = []
        for f in sorted(glob.glob(char_dir + '/*.txt')):
            txt = open(f, encoding='utf-8-sig', errors='replace').read()
            txt = re.sub(r'#[^\n]*', '', txt)
            for m in re.finditer(r'^(\S+)\s*=\s*\{', txt, re.M):
                ids.add(m.group(1))
            for m in re.finditer(r'\b(father|mother|killer|add_spouse|add_matrilineal_spouse|real_father)\s*=\s*([\w.]+)', txt):
                refs.append((os.path.basename(f), m.group(1), m.group(2)))
        for f in sorted(glob.glob(title_dir + '/*.txt')):
            txt = re.sub(r'#[^\n]*', '', open(f, encoding='utf-8-sig', errors='replace').read())
            for m in re.finditer(r'\bholder\s*=\s*([\w.]+)', txt):
                refs.append((os.path.basename(f), 'holder', m.group(1)))
        return set((a, b, c) for a, b, c in refs if c not in ids and c != '0' and not c.startswith('scope:'))
    now = dangling(ROOT + '/history/characters', ROOT + '/history/titles')
    before = dangling(BASE + '/characters', BASE + '/titles')
    newd = sorted(now - before)
    out.append('## 七、指向未定义人物的引用')
    out.append('')
    out.append(f'改动前 {len(before)} 处，改动后 {len(now)} 处，新增 {len(newd)} 处')
    out += [f'  - {a} {b} = {c}' for a, b, c in newd[:60]]
    out.append('')
    open(REPORT, 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
    print('\n'.join(l for l in out if not l.startswith('  - ')))


main()
