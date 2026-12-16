# -*- coding: utf-8 -*-
"""特质图标合成：AI 画的器物 + 原版空白底布 -> 120×120 DDS（32 位 BGRA）。

器物图（PNG/JPG/WEBP/DDS）放进一个文件夹，文件名用编号（K7a.png）或成品名
（embattle_aggressive_attacker.png）。底布和成品名从 AI提示词.csv 查。

  python compose_trait_icon.py 器物文件夹 输出文件夹 [--small] [--fill 0.88] [--game 原版game目录]

--small  另出 60×60 无底布小图标（K7 的熟练度小图标）。
输入可以是透明底，也可以是单色浅底（自动去底）；器物自带投影时浅底会留一圈灰边，须无投影。只写输出文件夹，不碰模组贴图。
"""
import argparse, csv, struct, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[2]
GAME = 'D:/SteamLibrary/steamapps/common/Crusader Kings III/game'
TRAITS = 'gfx/interface/icons/traits/'


def table():
    fs = sorted((ROOT / 'docs').glob('美术替换清单_*/AI提示词.csv'))
    if not fs:
        sys.exit('找不到 AI提示词.csv')
    with open(fs[-1], encoding='utf-8-sig', newline='') as f:
        rows = [r for r in csv.DictReader(f) if r['合成底布']]
    return {k: r for r in rows for k in (r['编号'].lower(), Path(r['文件名']).stem.lower())}


def cutout(im):
    """已有透明底就直接用；否则把与边缘相连的单色底去掉。"""
    im = im.convert('RGBA')
    im.thumbnail((1024, 1024), Image.LANCZOS)
    a = np.asarray(im)
    if (a[..., 3] < 10).mean() > 0.05:
        return im
    rgb = im.convert('RGB')
    edge = np.concatenate([a[0, :, :3], a[-1, :, :3], a[:, 0, :3], a[:, -1, :3]]).astype(int)
    bg = np.median(edge, 0)
    if np.abs(edge - bg).max(1).mean() > 20:
        raise ValueError('四边不是单色底，请先手工去底')
    px = np.asarray(rgb).astype(float)
    d = np.abs(px - bg).max(2)
    pad = Image.new('L', (im.width + 2, im.height + 2), 255)
    pad.paste(Image.fromarray(np.where(d < 30, 255, 0).astype('uint8')), (1, 1))
    ImageDraw.floodfill(pad, (0, 0), 128)
    # 被主体围住的空隙：颜色与底色几乎一致、且面积够大才去掉，避免误伤金属高光
    # .copy()：fromarray 的图是只读的，floodfill 会静默失败
    hole = Image.fromarray(np.where(d < 10, 255, 0).astype('uint8')).copy()
    lim = max(9, im.width * im.height // 2000)
    seed = np.asarray(hole.filter(ImageFilter.MinFilter(5))).copy()
    seed[np.asarray(pad)[1:-1, 1:-1] == 128] = 0
    out = np.asarray(pad)[1:-1, 1:-1] == 128
    while seed.any():
        y, x = np.unravel_index(seed.argmax(), seed.shape)
        ImageDraw.floodfill(hole, (int(x), int(y)), 128)
        h = np.asarray(hole)
        area = h == 128
        if area.sum() >= lim:
            out = out | area
        seed[area] = 0
        hole = Image.fromarray(np.where(area, 0, h).astype('uint8')).copy()
    # 轮廓附近按与底色的差距算半透明，并把混进去的底色减掉
    band = out.copy()
    for _ in range(max(3, im.width // 100)):
        b = band.copy()
        b[1:] |= band[:-1]
        b[:-1] |= band[1:]
        b[:, 1:] |= band[:, :-1]
        b[:, :-1] |= band[:, 1:]
        band = b
    al = np.where(band, np.clip((d - 14) / 90, 0, 1), 1.0)
    al[out] = np.minimum(al[out], np.clip((d[out] - 14) / 90, 0, 1))
    k = np.maximum(al, 0.05)[..., None]
    px = np.where(band[..., None], np.clip((px - bg * (1 - k)) / k, 0, 255), px)
    return Image.fromarray(np.dstack([px, al * 255]).round().astype('uint8'), 'RGBA')


def fit(im, size, fill):
    """裁到主体，等比缩放到画框的 fill，居中。用预乘透明度缩放，避免白边。"""
    box = im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()
    if not box:
        raise ValueError('图里没有主体')
    im = im.crop(box)
    k = size * fill / max(im.size)
    im = im.convert('RGBa').resize([max(1, round(v * k)) for v in im.size], Image.LANCZOS).convert('RGBA')
    c = Image.new('RGBA', (size, size))
    c.paste(im, ((size - im.width) // 2, (size - im.height) // 2))
    return c


def shadow(im, s):
    a = im.getchannel('A').transform(im.size, Image.AFFINE, (1, 0, -2 * s, 0, 1, -2 * s))
    a = a.filter(ImageFilter.GaussianBlur(2.5 * s)).point(lambda v: int(v * 0.6))
    sh = Image.new('RGBA', im.size)
    sh.putalpha(a)
    return sh


def save_dds(im, path):
    w, h = im.size
    head = struct.pack('<4s7I44x', b'DDS ', 124, 0x100F, h, w, w * 4, 0, 1)
    head += struct.pack('<2I4x5I', 32, 0x41, 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000)
    head += struct.pack('<I16x', 0x1000)
    assert len(head) == 128
    path.write_bytes(head + im.tobytes('raw', 'BGRA'))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('src', type=Path)
    p.add_argument('out', type=Path)
    p.add_argument('--small', action='store_true')
    p.add_argument('--fill', type=float, default=0.88)
    p.add_argument('--game', default=GAME)
    a = p.parse_args()
    tab, bad, n = table(), 0, 0
    for f in sorted(a.src.iterdir()):
        if f.suffix.lower() not in ('.png', '.jpg', '.jpeg', '.webp', '.dds'):
            continue
        r = tab.get(f.stem.lower())
        if not r:
            print('跳过（不是特质编号或文件名）：', f.name)
            bad += 1
            continue
        try:
            obj = cutout(Image.open(f))
            base = Image.open(Path(a.game) / TRAITS / (r['合成底布'] + '.dds')).convert('RGBA')
            o = fit(obj, 120, a.fill)
            res = Image.alpha_composite(Image.alpha_composite(base, shadow(o, 1)), o)
            d = a.out / 'traits'
            d.mkdir(parents=True, exist_ok=True)
            save_dds(res, d / r['文件名'])
            if a.small and r['编号'].startswith('K7'):
                o = fit(obj, 60, 0.88)
                d = a.out / 'trait_level_tracks'
                d.mkdir(parents=True, exist_ok=True)
                save_dds(Image.alpha_composite(shadow(o, 0.5), o), d / r['文件名'])
            n += 1
            print('完成：', r['编号'], r['用途'], r['文件名'])
        except Exception as e:
            print('失败：', f.name, e)
            bad += 1
    print(f'共 {n} 张，跳过或失败 {bad} 张')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
