# -*- coding: utf-8 -*-
"""黄河局势窗口：生成河防图贴图 gfx/interface/window_hd_huanghe/*.dds。

用法（在 mod 根目录）：python tools/hd_hh/gen_hd_hh_window_map.py [预览图输出路径.png]
取材全部来自本 mod 现有地图，不手绘：
- 底图 hd_hh_map_base：裁自 gfx/map/terrain/flat_maps/flatmap.dds，海面染青，描三段边界，点出五处地名的位置
- 叠层 hd_hh_map_north / mid / south：各段黄泛区（灰度，界面里用 color 染红）
- 叠层 hd_hh_map_area：三段并集（海晏河清时染绿；不用三张叠，免得交界县重叠变深）
- 叠层 hd_hh_map_river：沿河 59 县一带的河道（灰度，界面里按阶段染色）
改了地图、三段区域或 yellow_river_region 后重跑。地名文字在界面里用文字控件叠加，不烧进贴图；
若改裁切范围，须同步改 gui/window_hd_huanghe.gui 里地名与段牌的 position（本脚本会打印换算后的坐标）。
"""
import glob
import os
import re
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_hd_hh_regions as g  # noqa: E402

Image.MAX_IMAGE_PIXELS = None
ROOT = g.ROOT
OUT = os.path.join(ROOT, 'gfx', 'interface', 'window_hd_huanghe')
UI = (562, 356)                         # 界面里的尺寸
TEX = (UI[0] * 2, UI[1] * 2)            # 贴图按两倍出，界面放大时不糊
X0, Y0, CH = 5732, 2415, 1440           # 地图裁切：左上角与高度（像素）
CW = CH * UI[0] // UI[1]
PLACES = {'洛阳': (6624, 3355), '荥阳': (6760, 3337), '濮阳': (6988, 3206),
          '平原': (7210, 2965), '彭城': (7297, 3467)}
PLATES = {'北段': (7252, 2655), '中段': (7522, 3565), '南段': (7052, 3650)}


def county_provinces():
    out = {}
    for f in glob.glob(os.path.join(ROOT, 'common', 'landed_titles', '*.txt')):
        t = g.strip_comments(open(f, encoding='utf-8-sig', errors='ignore').read())
        stack = []
        for m in re.finditer(r'([A-Za-z0-9_]+)\s*=\s*\{|\{|\}|\bprovince\s*=\s*(\d+)', t):
            if m.group(2):
                cs = [x for x in stack if x and x.startswith('c_')]
                if cs:
                    out.setdefault(cs[-1], set()).add(int(m.group(2)))
            elif m.group(0) == '}':
                if stack:
                    stack.pop()
            else:
                stack.append(m.group(1))
    return out


def region_masks():
    d2c = g.duchy_counties()
    regs = g.regions(set(g.SEGMENTS + ['yellow_river_region']))
    c2p = county_provinces()
    rgb = {}
    for line in open(os.path.join(ROOT, 'map_data', 'definition.csv'), encoding='utf-8-sig', errors='ignore'):
        a = line.split(';')
        if len(a) > 4 and a[0].isdigit():
            rgb[int(a[0])] = int(a[1]) << 16 | int(a[2]) << 8 | int(a[3])
    im = Image.open(os.path.join(ROOT, 'map_data', 'provinces.png')).convert('RGB')
    im = np.asarray(im.crop((X0, Y0, X0 + CW, Y0 + CH))).astype(np.uint32)
    code = im[..., 0] << 16 | im[..., 1] << 8 | im[..., 2]
    out = {}
    for n, (ds, cs) in regs.items():
        counties = set(cs) | {c for d in ds for c in d2c[d]}
        out[n] = np.isin(code, np.array([rgb[p] for c in counties for p in c2p[c]], dtype=np.uint32))
    return out


def river_mask(riverside):
    """rivers.png 里粉色是水面：宽处为海和湖，窄处为河道。只留沿河县附近连成一片的河道。"""
    r = Image.open(os.path.join(ROOT, 'map_data', 'rivers.png'))
    r = np.asarray(r.crop((X0, Y0, X0 + CW, Y0 + CH)).convert('RGB')).astype(int)
    water = (r == [255, 0, 128]).all(-1)
    wide = ndi.binary_dilation(ndi.binary_opening(water, iterations=9), iterations=12) & water
    narrow = water & ~wide
    near = ndi.binary_dilation(riverside, iterations=30)
    up = np.zeros_like(near)                    # 荥阳以上一小段干流，到洛阳北为止
    up[835:985, 860:1030] = True
    m = ndi.binary_dilation(narrow & (near | up), iterations=3)
    lab, n = ndi.label(ndi.binary_dilation(m, iterations=14))
    cnt = np.bincount(lab[m], minlength=n + 1)
    m &= cnt[lab] > 2500                        # 去掉零碎水面
    lakes = ndi.label(wide)[0]
    area = np.bincount(lakes.ravel())
    for k in set(np.unique(lakes[ndi.binary_dilation(m, iterations=12)])) - {0}:
        if 2000 < area[k] < 12000:              # 河道穿过的湖泽（大野泽）并入，免得断开
            m |= ndi.binary_dilation(lakes == k, iterations=4)
    m |= ndi.binary_closing(m, iterations=4)
    return ndi.binary_dilation(m, iterations=3), wide


def img(m):
    return Image.fromarray((m * 255).astype(np.uint8))


def edge(m, w):
    return m & ~ndi.binary_erosion(m, iterations=w, border_value=1)


def layer(gray, alpha):
    a = np.dstack([gray, gray, gray, alpha]).clip(0, 255).astype(np.uint8)
    return Image.fromarray(a, 'RGBA').resize(TEX, Image.LANCZOS)


def segment_layer(m):
    e = edge(m, 4)
    return layer(np.where(e, 255, 165), np.where(e, 235, m * 135))


def save(im, name, fmt):
    p = os.path.join(OUT, name + '.dds')
    im.save(p, pixel_format=fmt)
    back = Image.open(p).convert('RGBA')
    assert back.size == TEX, name
    print(name, fmt, os.path.getsize(p) // 1024, 'KB')
    return back


def main():
    os.makedirs(OUT, exist_ok=True)
    masks = region_masks()
    seg = [masks[n] for n in g.SEGMENTS]
    river, sea = river_mask(masks['yellow_river_region'])

    flat = Image.open(os.path.join(ROOT, 'gfx', 'map', 'terrain', 'flat_maps', 'flatmap.dds')).convert('RGB')
    flat = np.asarray(flat.crop((X0, Y0, X0 + CW, Y0 + CH))).astype(float)
    lum = flat.mean(-1, keepdims=True)
    base = lum * np.array([196, 178, 140]) / 255 * 0.86
    base[sea] = np.array([.42, .55, .66]) * lum[sea] * 1.35
    for m in seg:
        base[edge(m, 4)] = (70, 50, 30)
    base = Image.fromarray(base.clip(0, 255).astype(np.uint8)).resize(TEX, Image.LANCZOS)
    k = TEX[1] / CH
    d = ImageDraw.Draw(base)
    for x, y in PLACES.values():
        px, py = (x - X0) * k, (y - Y0) * k
        d.ellipse((px - 5, py - 5, px + 5, py + 5), fill=(20, 12, 5), outline=(240, 225, 190), width=2)

    # 河道：外圈柔光 → 深色描边 → 亮芯。描边是黑，界面染色时不受影响
    glow = np.asarray(img(ndi.binary_dilation(river, iterations=8)).filter(ImageFilter.GaussianBlur(16))).astype(float) * .55
    rim = ndi.binary_dilation(river, iterations=3)
    gray = np.where(river, 255, np.where(rim, 30, 255))
    alpha = np.where(river, 255, np.where(rim, 240, glow))

    b = save(base, 'hd_hh_map_base', 'DXT1')
    s = [save(segment_layer(m), 'hd_hh_map_' + n, 'DXT5') for n, m in zip(('north', 'mid', 'south'), seg)]
    u = save(segment_layer(seg[0] | seg[1] | seg[2]), 'hd_hh_map_area', 'DXT5')
    rv = save(layer(gray, alpha), 'hd_hh_map_river', 'DXT5')

    for t, src in (('地名', PLACES), ('段牌', PLATES)):
        print(t, {n: (round((x - X0) * UI[1] / CH), round((y - Y0) * UI[1] / CH)) for n, (x, y) in src.items()})

    if len(sys.argv) > 1:                       # 三种阶段的合成预览，染色值与界面一致
        def tint(im, c):
            a = np.asarray(im).astype(float)
            a[..., :3] *= c
            return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
        red, green = (1, .33, .22), (.42, .86, .6)
        sheets = [([], (.94, .74, .33)), ([tint(s[0], red), tint(s[1], red)], (.94, .59, .24)), ([tint(u, green)], (.51, .82, .89))]
        sheet = Image.new('RGB', (TEX[0] * 3 + 20, TEX[1]))
        for i, (ov, rc) in enumerate(sheets):
            c = b.copy()
            for o in ov + [tint(rv, rc)]:
                c.alpha_composite(o)
            sheet.paste(c.convert('RGB'), (i * (TEX[0] + 10), 0))
        sheet.save(sys.argv[1])


if __name__ == '__main__':
    main()
