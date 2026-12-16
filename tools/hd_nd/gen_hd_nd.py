# -*- coding: utf-8 -*-
"""更多自然灾害（hd_nd）生成器。设计见 docs/更多自然灾害_设计_2026-12-14.md。

用法（需要 numpy + Pillow，本机用 WindowsApps 的 Python 3.11）：
    python tools/hd_nd/gen_hd_nd.py [原版 game 目录]
默认原版目录：D:/SteamLibrary/steamapps/common/Crusader Kings III/game

产出：
- map_data/geographical_regions/hd_nd_regions.txt      各灾害区域（主区、重区、轻区、野火权重区）
- common/situation/situations/hd_nd_situations.txt     7 个局势（照原版 1.21 地震局势）
- common/great_projects/types/hd_nd_great_projects.txt  7 个重建大工程（照原版 1.21 地震重建）

何时重跑：改了地形、郡县归属、provinces.png；或原版更新了地震局势、地震重建大工程。
"""
import glob
import json
import os
import re
import sys

import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
VANILLA = sys.argv[1] if len(sys.argv) > 1 else 'D:/SteamLibrary/steamapps/common/Crusader Kings III/game'
OCEAN_THICKNESS = 10  # 海域面积 / 边长 ≥ 此值才算外海（排除做成海域的细长河道）
HEADER = '\ufeff# 本文件由 tools/hd_nd/gen_hd_nd.py 生成，勿手改。设计见 docs/更多自然灾害_设计_2026-12-14.md\n\n'

# ---------------------------------------------------------------- 地图数据

def toks(text):
    text = re.sub(r'#[^\n]*', '', text)
    return re.findall(r'[{}=]|"[^"]*"|[^\s{}=]+', text)


def load_counties():
    county = {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'common/landed_titles/*.txt'))):
        ts = toks(open(f, encoding='utf-8-sig', errors='ignore').read())
        stack, i, n = [], 0, len(ts)
        while i < n:
            t = ts[i]
            if t == '}':
                if stack:
                    stack.pop()
                i += 1
                continue
            if i + 2 < n and ts[i + 1] == '=' and ts[i + 2] == '{':
                name = t if re.match(r'^[ekdcbh]_', t) else None
                stack.append(name)
                if name and name.startswith('c_') and name not in county:
                    titles = [s for s in stack if s]
                    county[name] = {'k': next((s for s in titles if s.startswith('k_')), None),
                                    'e': next((s for s in titles if s.startswith('e_')), None),
                                    'prov': []}
                i += 3
                continue
            if t == 'province' and i + 2 < n and ts[i + 1] == '=':
                cur = [s for s in stack if s]
                if len(cur) >= 2 and cur[-1].startswith('b_') and cur[-2].startswith('c_'):
                    county[cur[-2]]['prov'].append(int(ts[i + 2]))
                i += 3
                continue
            i += 1
    return {c: v for c, v in county.items() if v['prov']}


def load_terrain():
    terrain, winter = {}, {}
    for line in open(os.path.join(ROOT, 'common/province_terrain/00_province_terrain.txt'), encoding='utf-8-sig'):
        m = re.match(r'\s*(\d+)\s*=\s*([a-z_]+)', line)
        if m:
            terrain[int(m.group(1))] = m.group(2)
    txt = open(os.path.join(ROOT, 'common/province_terrain/zz_county_painter.txt'), encoding='utf-8-sig').read()
    for m in re.finditer(r'(\d+)\s*=\s*\{[^}]*?winter_severity_bias\s*=\s*([\d.]+)', txt):
        winter[int(m.group(1))] = float(m.group(2))
    return terrain, winter


def load_ocean_adjacency():
    """返回与外海相接的陆地省份集合。外海 = 从接地图外围空白（589）或图边的海域出发，
    只经过“面积/边长 ≥ OCEAN_THICKNESS”的海域连通到的海域。"""
    md = os.path.join(ROOT, 'map_data')
    im = np.array(Image.open(os.path.join(md, 'provinces.png')).convert('RGB')).astype(np.int32)
    key = (im[..., 0] << 16) | (im[..., 1] << 8) | im[..., 2]
    del im
    c2id = {}
    for row in open(os.path.join(md, 'definition.csv'), encoding='utf-8-sig', errors='ignore'):
        p = row.strip().split(';')
        if len(p) < 4 or not p[0].isdigit():
            continue
        try:
            c2id[(int(p[1]) << 16) | (int(p[2]) << 8) | int(p[3])] = int(p[0])
        except ValueError:
            pass
    u, inv = np.unique(key, return_inverse=True)
    pid = np.array([c2id.get(int(x), 0) for x in u], dtype=np.int32)[inv].reshape(key.shape)
    del key, inv
    dm = open(os.path.join(md, 'default.map'), encoding='utf-8-sig').read()
    sea = set()
    for m in re.finditer(r'sea_zones\s*=\s*(RANGE|LIST)\s*\{([^}]*)\}', dm):
        v = list(map(int, m.group(2).split()))
        sea |= set(range(v[0], v[1] + 1)) if m.group(1) == 'RANGE' else set(v)
    n = int(pid.max()) + 1
    area = np.bincount(pid.ravel(), minlength=n)
    per = np.zeros(n, dtype=np.int64)
    adj = {}
    for a, b in ((pid[:, :-1], pid[:, 1:]), (pid[:-1, :], pid[1:, :])):
        m = a != b
        per += np.bincount(a[m], minlength=n) + np.bincount(b[m], minlength=n)
        for x, y in np.unique(np.stack([a[m], b[m]], 1), axis=0):
            x, y = int(x), int(y)
            adj.setdefault(x, set()).add(y)
            adj.setdefault(y, set()).add(x)
    edge = set(np.unique(np.concatenate([pid[0], pid[-1], pid[:, 0], pid[:, -1]])).tolist())
    thick = {s: area[s] / max(per[s], 1) for s in sea if s < n and area[s] > 0}
    big_void = max(thick, key=lambda s: area[s])  # 地图外围的大块空白海域
    seeds = [s for s in thick if s != big_void and (big_void in adj.get(s, ()) or s in edge)
             and thick[s] >= OCEAN_THICKNESS]
    ocean, st = set(), list(seeds)
    while st:
        s = st.pop()
        if s in ocean:
            continue
        ocean.add(s)
        st += [x for x in adj.get(s, ()) if x in thick and x != big_void and thick[x] >= OCEAN_THICKNESS and x not in ocean]
    return {p for p, nb in adj.items() if p not in sea and nb & ocean}


# ---------------------------------------------------------------- 区域规则（设计 §3）

CHINA_SOUTH_RAIN = {'k_uuii_yizhou', 'k_uuii_ningzhou', 'k_uuii_jingzhou', 'k_uuii_yangzhou', 'k_hd_yizhou', 'k_uuii_jiaozhou',
                    'k_uuii_sili', 'k_uuii_liangzhou', 'k_uuii_yamatai_region', 'k_uuii_kunu_region', 'k_azuma',
                    'k_hitakami', 'k_uuii_mahan_region', 'k_uuii_byeonhan_region', 'k_uuii_fuyu_region',
                    'k_uuii_goguryeo_region'}
SNOW_EXCLUDE = {'k_uuii_ningzhou', 'k_uuii_jiaozhou', 'k_uuii_jingzhou', 'k_uuii_yangzhou', 'k_hd_yizhou', 'k_uuii_xuzhou',
                'k_uuii_qingzhou', 'k_uuii_yuzhou', 'k_uuii_yanzhou', 'k_uuii_mahan_region', 'k_uuii_byeonhan_region',
                'k_uuii_yamatai_region', 'k_uuii_kunu_region'}
SNOW_LIGHT = {'k_uuii_jizhou', 'k_uuii_sili', 'k_azuma'}
SAND_EMPIRES = {'e_mongolia', 'e_andong', 'e_bingliang', 'e_xiyu', 'e_bingzhou', 'e_youyan'}
COAST_KINGDOMS = {'k_uuii_youzhou', 'k_uuii_jizhou', 'k_uuii_qingzhou', 'k_uuii_xuzhou', 'k_uuii_yangzhou', 'k_hd_yizhou',
                  'k_uuii_jiaozhou', 'k_uuii_mahan_region', 'k_uuii_byeonhan_region', 'k_uuii_fuyu_region',
                  'k_uuii_yamatai_region', 'k_uuii_kunu_region', 'k_azuma', 'k_hitakami', 'k_aynumosir',
                  'k_balhae', 'k_luzhen'}
COAST_CHINA = {'k_uuii_youzhou', 'k_uuii_jizhou', 'k_uuii_qingzhou', 'k_uuii_xuzhou', 'k_uuii_yangzhou', 'k_hd_yizhou',
               'k_uuii_jiaozhou'}
TIBET = {'k_hdtb_faqiang', 'k_hdtb_zhangzhung'}
VOLCANO = ['c_uuii_p_4010', 'c_uuii_p_3514', 'c_uuii_p_3976', 'c_uuii_p_4352', 'c_kai', 'c_BAL_east_hyeondeok']


def classify(c, x):
    """返回 {类型: {'heavy':bool,'light':bool,'w':权重档}}"""
    t, w, k, e = x['ter'], x['winter'], x['k'], x['e']
    r = {}
    if t in ('forest', 'jungle', 'farmlands', 'steppe', 'drylands') and k not in TIBET:
        r['bushfire'] = {'light': t in ('jungle', 'farmlands'),
                         'w': {'drylands': 'w15', 'steppe': 'w15', 'farmlands': 'w075', 'jungle': 'w05'}.get(t)}
    if t in ('mountains', 'hills', 'terraced_hills') and k in CHINA_SOUTH_RAIN:
        r['landslide'] = {'light': t == 'hills'}
    if w >= 0.6 and t not in ('desert', 'desert_mountains', 'oasis') and k not in SNOW_EXCLUDE:
        # 重区按地域（漠北、东胡、青藏、吐谷浑）：汉晋的冬季严酷度并州大半 ≥0.95，按数值划会把并州划成重区
        heavy = e in ('e_mongolia', 'e_andong', 'e_tibet') or k == 'k_tuyuhun'
        r['snowstorm'] = {'heavy': heavy, 'light': k in SNOW_LIGHT and not heavy}
    if (e in SAND_EMPIRES or k == 'k_uuii_jizhou') and (t in ('desert', 'drylands', 'oasis', 'desert_mountains') or (t == 'steppe' and w >= 0.7)):
        r['sandstorm'] = {'heavy': t in ('desert', 'desert_mountains'), 'light': t == 'steppe'}
    if t in ('mountains', 'desert_mountains') and w >= 0.8 and (
            e in ('e_tibet', 'e_xiyu') or k in ('k_uuii_liangzhou', 'k_tuyuhun', 'k_uuii_yizhou')):
        r['avalanche'] = {}
    if x['coastal'] and k in COAST_KINGDOMS:
        r['coastal_earthquake'] = {'light': k in COAST_CHINA}
    if c in VOLCANO:
        r['volcanic_eruption'] = {'heavy': True}
    return r


# ---------------------------------------------------------------- 局势与大工程外观（设计 §8、§9）

TYPES = {
    #  类型: (中文, 地图色, 预警插图, 冲击插图, 地图特效, 大工程兜底插图, 饥荒掷骰(重,中) 或 None)
    'bushfire': ('野火', '{ 1 0.45 0.1 }', 'forest.dds', 'hd_bushfire_village.dds', 'drought', 'hd_bushfire_village.dds', (40, 15)),
    'landslide': ('山崩', '{ 0.6 0.4 0.2 }', 'mountains.dds', 'mountains.dds', 'drought', 'mountains.dds', None),
    'snowstorm': ('雪灾', '{ 0.75 0.9 1 }', 'bp3_steppe_winter.dds', 'bp3_steppe_winter.dds', 'snow',
                  'bp3_plains_winter.dds', (40, 15)),
    'sandstorm': ('沙暴', '{ 0.85 0.7 0.35 }', 'ep2_travel_desert.dds', 'ep2_travel_desert.dds', 'drought',
                  'ep2_travel_desert.dds', (40, 15)),
    'avalanche': ('雪崩', '{ 0.9 0.95 1 }', 'bp3_mountain_winter.dds', 'bp3_mountain_winter.dds', 'snow',
                  'bp3_mountain_winter.dds', None),
    'coastal_earthquake': ('沿海地震', '{ 0.2 0.5 1 }', 'bp3_coast.dds', 'tgp_village_sea.dds', 'flood',
                           'tgp_village_sea.dds', None),
    'volcanic_eruption': ('火山', '{ 0.6 0.1 0.1 }', 'mountains.dds', 'mountains.dds', 'drought', 'mountains.dds',
                          (100, 0)),
}


def block(text, key):
    """取顶层块 key = { ... } 的完整文本。"""
    m = re.search(r'^' + re.escape(key) + r'\s*=\s*\{', text, re.M)
    if not m:
        raise SystemExit('原版模板里找不到 ' + key)
    i, depth = m.end() - 1, 0
    while True:
        ch = text[i]
        if ch == '{':
            depth += 1
        elif ch == '}':
            depth -= 1
            if depth == 0:
                return text[m.start():i + 1]
        i += 1


def must_sub(pattern, repl, s, count=0, expect=None):
    s2, n = re.subn(pattern, repl, s, count=count)
    if n == 0 or (expect is not None and n != expect):
        raise SystemExit('模板替换失败（原版结构可能已变）：%s，命中 %d 次' % (pattern, n))
    return s2


def gen_situations():
    src = open(os.path.join(VANILLA, 'common/situation/situations/tgp_natural_disaster.txt'),
               encoding='utf-8-sig').read().replace('\r\n', '\n')
    tpl = block(src, 'natural_disaster_earthquake')
    out = [HEADER, '# 结构照原版 1.21.1.1 common/situation/situations/tgp_natural_disaster.txt 的 natural_disaster_earthquake。\n\n']
    for t, (zh, color, warn, impact, mpe, _gp, famine) in TYPES.items():
        s = tpl
        s = must_sub(r'^natural_disaster_earthquake = \{[^\n]*', 'natural_disaster_%s = {\t# %s' % (t, zh), s, expect=1)
        s = must_sub(r'situation_types/natural_disaster_earthquake\.dds',
                     'situation_types/natural_disaster_%s.dds' % t, s, expect=2)
        s = must_sub(r'map_color = \{ 1 0\.2 0\.2 \}', 'map_color = ' + color, s, expect=1)
        s = must_sub(r'name = ongoing_earthquakes', 'name = ongoing_%ss' % t, s, expect=1)
        s = must_sub(r'event_scenes/mountains\.dds', 'event_scenes/' + warn, s, expect=1)
        s = must_sub(r'situation_phase/impact\.dds', 'event_scenes/' + impact, s, expect=1)
        s = must_sub(r'map_province_effect = drought', 'map_province_effect = ' + mpe, s, expect=2)
        if famine:
            s = must_sub(r'(\t+)natural_disaster_fire_spaced_impact_events_effect = yes\n',
                         lambda m: m.group(0) + '%s# hd_nd：重灾引发饥荒\n%shd_nd_famine_roll_effect = { HEAVY = %d MEDIUM = %d }\n'
                         % (m.group(1), m.group(1), famine[0], famine[1]), s, expect=1)
        out.append(s + '\n\n')
    path = os.path.join(ROOT, 'common/situation/situations/hd_nd_situations.txt')
    open(path, 'w', encoding='utf-8', newline='\n').write(''.join(out))
    return path


def gen_great_projects():
    src = open(os.path.join(VANILLA, 'common/great_projects/types/00_natural_disasters.txt'),
               encoding='utf-8-sig').read().replace('\r\n', '\n')
    header_vars = ''.join(l + '\n' for l in src.split('\n') if l.startswith('@'))
    tpl = block(src, 'great_project_earthquake')
    out = [HEADER, '# 结构照原版 1.21.1.1 common/great_projects/types/00_natural_disasters.txt 的 great_project_earthquake。\n',
           '# 原版 @ 变量只在本文件内有效，照抄一份。\n', header_vars, '\n']
    for t, (zh, _c, _w, _i, _m, gp_illu, _f) in TYPES.items():
        s = tpl
        s = must_sub(r'^great_project_earthquake = \{', 'great_project_%s = {\t# %s重建' % (t, zh), s, expect=1)
        s = must_sub(r'reference = @disaster_relief_generic_earthquake',
                     'reference = "gfx/interface/illustrations/event_scenes/%s"' % gp_illu, s, expect=1)
        s = must_sub(r'(?s)\ticon = \{\n\t\ttrigger = \{.*?\n\t\}\n\ticon = \{\n\t\treference = @icon_generic_great_project\n\t\}',
                     '\ticon = {\n\t\treference = "gfx/interface/icons/great_projects/great_project_%s.dds"\n\t}' % t, s, expect=1)
        s = must_sub(r'desc = great_project_type_great_project_earthquake',
                     'desc = great_project_type_great_project_%s' % t, s, expect=1)
        s = must_sub(r'tgp_natural_disaster_great_project_trigger = \{ TYPE = earthquake \}',
                     'tgp_natural_disaster_great_project_trigger = { TYPE = %s }' % t, s, expect=1)
        if re.search(r'(?<!coastal_)earthquake', s):
            raise SystemExit('大工程模板里还有未替换的 earthquake：' + t)
        out.append(s + '\n\n')
    path = os.path.join(ROOT, 'common/great_projects/types/hd_nd_great_projects.txt')
    open(path, 'w', encoding='utf-8', newline='\n').write(''.join(out))
    return path


def gen_regions():
    counties = load_counties()
    terrain, winter = load_terrain()
    coastal_prov = load_ocean_adjacency()
    sets = {t: {'main': [], 'heavy': [], 'light': [], 'w15': [], 'w075': [], 'w05': []} for t in TYPES}
    for c in sorted(counties, key=lambda c: (counties[c]['k'] or '', c)):
        v = counties[c]
        ps = v['prov']
        x = {'ter': terrain.get(ps[0], 'plains'), 'winter': sum(winter.get(p, 0) for p in ps) / len(ps),
             'k': v['k'], 'e': v['e'], 'coastal': any(p in coastal_prov for p in ps)}
        for t, info in classify(c, x).items():
            sets[t]['main'].append(c)
            for f in ('heavy', 'light'):
                if info.get(f):
                    sets[t][f].append(c)
            if info.get('w'):
                sets[t][info['w']].append(c)
    missing = [c for c in VOLCANO if c not in counties]
    if missing:
        raise SystemExit('火山县不存在：' + ' '.join(missing))
    lines = [HEADER, '# 每种灾害：主区 hd_nd_<类型>_region；重区 _heavy_region（严重度下限 2）；轻区 _light_region（上限 2）；\n',
             '# 野火选县权重区 _w15/_w075/_w05（×1.5/×0.75/×0.5）。脚本统一引用这些区域，所以即使为空也要定义。\n\n']
    stats = {}
    for t in TYPES:
        for part, suffix in (('main', 'region'), ('heavy', 'heavy_region'), ('light', 'light_region'),
                             ('w15', 'w15_region'), ('w075', 'w075_region'), ('w05', 'w05_region')):
            cs = sets[t][part]
            name = 'hd_nd_%s_%s' % (t, suffix)
            if cs:
                body = '\n'.join('\t\t' + ' '.join(cs[i:i + 12]) for i in range(0, len(cs), 12))
                lines.append('%s = {\n\tcounties = {\n%s\n\t}\n}\n\n' % (name, body))
            else:
                lines.append('%s = { }\n\n' % name)
        stats[t] = {p: len(v) for p, v in sets[t].items()}
    path = os.path.join(ROOT, 'map_data/geographical_regions/hd_nd_regions.txt')
    open(path, 'w', encoding='utf-8', newline='\n').write(''.join(lines))
    return path, stats


if __name__ == '__main__':
    p, stats = gen_regions()
    print(p)
    for t, s in stats.items():
        print('  %-20s %s' % (t, json.dumps(s)))
    print(gen_situations())
    print(gen_great_projects())
