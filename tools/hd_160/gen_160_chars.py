# -*- coding: utf-8 -*-
"""160 苍天已死剧本人物文件生成器（2026-12-14，由 tools/hd_580/gen_580_chars.py 改造）。

输入：
  tools/hd_160/hist_chars_160.txt        5 个史实新人物（手写，逐条注明依据），原样放在输出文件前半
  history/titles/zz_hd_160_titles.txt    取全部 hd_160_gov_* / hd_160_cishi_* / hd_160_chief_* 持有者
  history/characters/*.txt               照抄同名 89 虚构人物 hd_89_<同后缀> 的文化、礼制；名字从同文化的虚构人物名字池里取
输出：
  history/characters/zz_hd_160_characters.txt

虚构人物规则：生于 105.3.1–140.1.1（89.1.30 以后出生、160.1.26 已满 20 岁；按儒略日均匀取），卒于 165–183（184.1.1 以前），
不漏进 89 与 184 底板。文化、礼制优先照抄 hd_89_<同后缀>（89 虚构人物的礼制都是经学、地方礼仪或西域大乘，没有时代错置的，原样照抄），
其次 89 底稿里该郡持有者（即被换下的史实人物），再次本郡首府县省份；湟中、铁弗两郡守手定（见 GOV_OVERRIDE）。
例外：主君为 e_mongolia（檀石槐）的首领一律改鲜卑文化、腾格里礼仪（89 是北匈奴部众，160 年漠北已归鲜卑）。
种子只看人物 ID，重跑结果不变。
用法：python -I -X utf8 tools/hd_160/gen_160_chars.py
"""
import os, re, sys, glob, hashlib, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(ROOT, 'history', 'characters', 'zz_hd_160_characters.txt')
HIST = os.path.join(HERE, 'hist_chars_160.txt')
TITLES = os.path.join(ROOT, 'history', 'titles', 'zz_hd_160_titles.txt')
BASE89 = os.path.join(HERE, 'base_89_titles.txt')
POOL_RE = re.compile(r'^hd_(89|22|nbc404|nbc346|370|304|528|466|550|580)_(gov|chief|cishi)_\w+$')
XIANBEI = ('xianbei', 'tengri_pagan')
# 89 由邓训、邓鸿（新野邓氏，荆州文化）持有的两郡，160 交汉人郡守：按所在州取文化，礼制经学
SAMHAN = ('silla', 'baekje', 'goguryeo', 'byeonhan', 'mahan', 'jinhan')
GOV_OVERRIDE = {'hd_160_gov_longyou': ('liangzhou', 'jingxue'), 'hd_160_gov_tiefu': ('bingzhou', 'jingxue')}


def jdn(y, m, d):
    a = (14 - m) // 12; y2 = y + 4800 - a; m2 = m + 12 * a - 3
    return d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - 32083


def jcal(j):
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153
    return d - 4800 + m // 10, m + 3 - 12 * (m // 10), e - (153 * m + 2) // 5 + 1


def h(s, k=0):
    return int(hashlib.md5(f'{s}#{k}'.encode('utf-8')).hexdigest(), 16)


def blocks():
    res = {}
    for f in sorted(glob.glob(ROOT + '/history/characters/*.txt')):
        if os.path.basename(f) == os.path.basename(OUT):
            continue
        txt = open(f, encoding='utf-8-sig', errors='replace').read().replace('\r\n', '\n')
        for m in re.finditer(r'^(\w+)\s*=\s*\{[^\n]*\n(.*?)\n\}', txt, re.M | re.S):
            body = m.group(2)
            d = {}
            for k in ('name', 'culture', 'rite', 'religion'):
                mm = re.search(r'^\s*' + k + r'\s*=\s*"?([\w.]+)"?', body, re.M)
                if mm:
                    d[k] = mm.group(1)
            res[m.group(1)] = d
    return res


def main():
    sys.path.insert(0, HERE)
    from geo import load_zh, load_titles
    import pdx
    zh = load_zh()
    chars = blocks()
    parent, _tier, capital, _ll = load_titles(ROOT + '/common/landed_titles')
    cprov = {}

    def walk(items, cur):
        for k, o, v in items:
            if not isinstance(v, list):
                if k == 'province' and cur and v.isdigit():
                    cprov.setdefault(cur, v)
                continue
            walk(v, k if (k and k.startswith('c_')) else cur)
    for f in sorted(glob.glob(ROOT + '/common/landed_titles/*.txt')):
        walk(pdx.load(f), None)
    pcul = {}
    for f in sorted(glob.glob(ROOT + '/history/provinces/*.txt')):
        txt = re.sub(r'#[^\n]*', '', open(f, encoding='utf-8-sig', errors='replace').read())
        for m in re.finditer(r'^(\d+)\s*=\s*\{(.*?)^\}', txt, re.M | re.S):
            cu = re.search(r'\bculture\s*=\s*(\w+)', m.group(2))
            ri = re.search(r'\b(?:rite|religion)\s*=\s*(\w+)', m.group(2))
            if cu and ri:
                pcul[m.group(1)] = {'culture': cu.group(1), 'rite': ri.group(1)}
    base_holder = {}
    for line in open(BASE89, encoding='utf-8-sig'):
        m = re.match(r'^(d_\w+) = \{ [\d.]+ = \{ holder = (\S+)', line)
        if m and m.group(2) != '0':
            base_holder.setdefault(m.group(1), []).append(m.group(2))
    ttxt = open(TITLES, encoding='utf-8-sig').read()
    ids = sorted(set(re.findall(r'holder = (hd_160_(?:gov|chief|cishi)_\w+)', ttxt)))
    # 主君为 e_mongolia 的郡的持有者
    steppe = set()
    for m in re.finditer(r'^(d_\w+) = \{ [\d.]+ = \{ holder = (\S+) liege = e_mongolia', ttxt, re.M):
        steppe.add(m.group(2))
    pool = collections.defaultdict(list)
    for cid, d in chars.items():
        if POOL_RE.match(cid) and d.get('culture') and d.get('name'):
            pool[d['culture']].append(d['name'])
    for k in pool:
        pool[k] = sorted(set(pool[k]))
    out = [open(HIST, encoding='utf-8').read().rstrip('\n'), '',
           '# ======== 虚构郡守、刺史、首领（tools/hd_160/gen_160_chars.py 生成，勿手改） ========',
           '# 生于 105.3.1–140.1.1、卒于 165–183：只在 160 开局在世（已成年），不漏进 89（89.1.30）与 184 底板（184.1.1）。',
           '']
    src_rep = collections.Counter()
    used = collections.defaultdict(set)
    for cid in ids:
        m = re.match(r'^hd_160_(gov|chief|cishi)_(\w+)$', cid)
        kind, key = m.group(1), m.group(2)
        src = None
        if f'hd_89_{kind}_{key}' in chars and chars[f'hd_89_{kind}_{key}'].get('culture'):
            src = f'hd_89_{kind}_{key}'
        if not src and cid in GOV_OVERRIDE:
            src = 'fix:' + cid
            chars[src] = dict(zip(('culture', 'rite'), GOV_OVERRIDE[cid]), name=None)
        if not src:
            for hh in base_holder.get('d_' + key, []):
                if hh in chars and chars[hh].get('culture'):
                    src = hh
                    break
        if not src:
            cap = capital.get('d_' + key)
            pv = cprov.get(cap)
            if pv in pcul:
                src = 'prov:%s' % pv
                chars[src] = dict(pcul[pv], name=None)
        if not src:
            raise SystemExit('找不到文化来源: ' + cid)
        c = chars[src]
        cul, rite = c['culture'], c.get('rite') or c.get('religion')
        how = (f'照本郡首府省份 {src[5:]}' if src.startswith('prov:') else '按所在州取文化、礼制经学' if src.startswith('fix:')
               else f'照 {src}' if src.startswith('hd_89_') else f'照 89 底稿本郡持有者 {src}')
        if rite == 'mahayana' and cul in SAMHAN:
            rite = 'samhan_shamanism'   # 佛教 4 世纪才入朝鲜半岛：照抄来的大乘一律换三韩巫俗（时代错置）
            how += '；礼制大乘时代错置，改 samhan_shamanism'
        if cid in steppe:
            cul, rite = XIANBEI
            how = '檀石槐封臣，取鲜卑文化、腾格里礼仪'
            src_rep['檀石槐封臣（鲜卑）'] += 1
        else:
            src_rep['同名 89 虚构人物' if src.startswith('hd_89_') else '首府省份' if src.startswith('prov:') else '手定' if src.startswith('fix:') else '89 底稿持有者'] += 1
        names = pool.get(cul) or ([c['name']] if c.get('name') else pool['han'])
        nm = names[h(cid) % len(names)]
        k = 1
        while nm in used[cul] and k < 50 and len(names) > len(used[cul]):
            nm = names[h(cid, k) % len(names)]
            k += 1
        used[cul].add(nm)
        j0, j1 = jdn(105, 3, 1), jdn(140, 1, 1)
        by, bm, bd = jcal(j0 + h(cid, 101) % (j1 - j0 + 1))
        dy = 165 + h(cid, 104) % 19
        dm, dd = 1 + h(cid, 105) % 12, 1 + h(cid, 106) % 28
        label = zh.get('d_' + key) or zh.get('k_uuii_' + key) or key
        role = {'chief': '首领', 'gov': '郡守', 'cishi': '刺史'}[kind]
        out.append(f'# {label}{role}（虚构；文化、礼制{how}）')
        out.append(f'{cid} = {{')
        out.append(f'\tname = "{nm}"')
        out.append(f'\tculture = {cul}')
        out.append(f'\trite = {rite}')
        out.append(f'\t{by}.{bm}.{bd} = {{ birth = yes }}')
        out.append(f'\t{dy}.{dm}.{dd} = {{ death = yes }}')
        out.append('}')
        out.append('')
    open(OUT, 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(out).rstrip('\n') + '\n')
    print('written', OUT, len(ids), 'fictional;', dict(src_rep))


main()
