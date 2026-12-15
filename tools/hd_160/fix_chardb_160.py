# -*- coding: utf-8 -*-
"""160 人物库直接修订（2026-12-14，160「苍天已死」剧本第一步；写法照 tools/hd_580/fix_chardb_580.py）。
清单与理由见 docs/160剧本_人物库修订清单.md。按人物块定点改，原值不符即停（assert）。
  1 邓猛女 xingye_deng_038 生 146 -> 140；补 159.9.14 嫁桓帝 liu_zhi（延熹二年八月壬午立后）
  2 147 年嫁桓帝的婚配从梁妠 anding_liang_019（顺帝后）挪给梁女莹 1804171（147.9.30 立后）；梁妠改嫁顺帝 liu_bao（132.2.1，阳嘉元年立后）
  3 田圣 tian_sheng 改女性
  4 檀石槐重复：删 tuo_ba_tan_shi_huai，其子 tuo_ba_zhe_ju、tuo_ba_he_lian 父亲改指 tan_shi_huai
  （张衡重复是整家重复：zhang_heng 有张鲁等 4 个子女、OE 那份也有子女，不在此直接修，见清单）
  6 杜乔 du_qiao 卒 177 -> 147.12.1；李云 li_yun 卒 182 -> 159.12.1；杜众 du_zhong 卒 175 -> 159.12.1（均下狱死）
  7 范滂 fan_pang：文化 qiang -> han、礼仪 shamanism -> jingxue、卒 202 -> 169.11.1（下狱死）
  8 郑飒 zheng_sa：礼仪 shamanism -> jingxue、卒 210 -> 172.10.1（熹平元年下北寺狱死）
用法：python -X utf8 tools/hd_160/fix_chardb_160.py [--write]
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import ROOT, load_chars

WRITE = '--write' in sys.argv
CD = 'history/characters/'
files = {}
TAG = '2026-12-14 160 剧本改'


def load(f):
    if f not in files:
        raw = open(os.path.join(ROOT, f), 'rb').read()
        files[f] = [raw.startswith(b'\xef\xbb\xbf'), raw.decode('utf-8-sig')]
    return files[f][1]


def put(f, t):
    files[f][1] = t


def span(t, cid):
    ms = list(re.finditer(r'(?m)^%s\s*=\s*\{' % re.escape(cid), t))
    assert len(ms) == 1, (cid, len(ms))
    m = ms[0]
    j = m.end(); d = 1
    while d:
        d += (t[j] == '{') - (t[j] == '}'); j += 1
    return m.start(), j


def sub_in(f, cid, old, new, regex=False):
    t = load(f)
    a, b = span(t, cid)
    body = t[a:b]
    if regex:
        n = len(re.findall(old, body))
        assert n == 1, (cid, old, n)
        body2 = re.sub(old, new, body)
    else:
        assert body.count(old) == 1, (cid, old, body.count(old))
        body2 = body.replace(old, new)
    put(f, t[:a] + body2 + t[b:])


def delete(f, cid, heading=None):
    """删人物块；heading 给出时连同紧邻其上的标题注释行（以及块后的一个空行）一起删。"""
    t = load(f)
    a, b = span(t, cid)
    if heading:
        pre = t[:a]
        m = re.search(r'(?:\r?\n)' + re.escape(heading) + r'[^\n]*\r?\n$', pre)
        assert m, (cid, heading)
        a = m.start() + (2 if pre[m.start():m.start() + 2] == '\r\n' else 1)
    m2 = re.match(r'\r?\n', t[b:])
    if m2:
        b += m2.end()
    put(f, t[:a] + t[b:])


log = []
ch = load_chars(ROOT + '/history/characters')


def where(cid):
    return CD + ch[cid]['file']


def nl(f):
    return '\r\n' if '\r\n' in load(f)[:5000] else '\n'


# 1 邓猛女：后汉书·皇后纪下，永兴中入掖庭为采女，延熹二年立为皇后（桓帝纪：延熹二年八月壬午，立皇后邓氏；八月戊辰朔，壬午 = 159.9.14）
f = where('xingye_deng_038')
sub_in(f, 'xingye_deng_038', '146.7.1={', '140.7.1={ # %s：原 146（永兴中入掖庭，取约 140 年生）' % TAG)
sub_in(f, 'xingye_deng_038', '\tfemale = yes' + nl(f),
       '\tfemale = yes' + nl(f) + '\t159.9.14 = { add_spouse = liu_zhi } # %s：延熹二年八月壬午立为皇后' % TAG + nl(f))
log.append('xingye_deng_038 邓猛女 生 146 -> 140；加 159.9.14 嫁 liu_zhi')

# 2 婚配：桓帝梁皇后是梁女莹（后汉书·皇后纪：建和元年六月始入掖庭，八月立为皇后；1804171 注 147.9.30 立后）
f = where('anding_liang_019')
sub_in(f, 'anding_liang_019', '\t147.1.1 = { add_spouse = liu_zhi } #并自 anding_liang_026',
       '\t132.2.1 = { add_spouse = liu_bao } # %s：原 147.1.1 嫁 liu_zhi（那是梁女莹 1804171 的）；梁妠阳嘉元年正月立为顺帝皇后' % TAG)
f = where('1804171')
sub_in(f, '1804171', '\t159.8.9 = { death = yes }',
       '\t147.9.30 = { add_spouse = liu_zhi } # %s：建和元年立为桓帝皇后（原错挂在梁妠身上）' % TAG + nl(f) + '\t159.8.9 = { death = yes }')
log.append('anding_liang_019 梁妠 婚配 liu_zhi(147) -> liu_bao(132.2.1)；1804171 梁女莹 加 147.9.30 嫁 liu_zhi')

# 3 田圣：桓帝采女，延熹八年欲立为后（后汉书·陈蕃传）
f = where('tian_sheng')
sub_in(f, 'tian_sheng', '\trite="jingxue"' + nl(f), '\trite="jingxue"' + nl(f) + '\tfemale = yes # %s：田圣是桓帝采女' % TAG + nl(f))
log.append('tian_sheng 田圣 改女性')

# 4 檀石槐：正主 tan_shi_huai（素和氏，137–181，与鲜卑一支同文件）；tuo_ba_tan_shi_huai 是重复导入（拓跋家，135–181）
assert sorted(k for k, c in ch.items() if c.get('father') == 'tuo_ba_tan_shi_huai') == ['tuo_ba_he_lian', 'tuo_ba_zhe_ju']
delete(where('tuo_ba_tan_shi_huai'), 'tuo_ba_tan_shi_huai', heading='##### 【拓拔檀石槐】')
sub_in(where('tuo_ba_zhe_ju'), 'tuo_ba_zhe_ju', '\tfather="tuo_ba_tan_shi_huai"', '\tfather="tan_shi_huai" # %s：原指重复条目 tuo_ba_tan_shi_huai（已删）' % TAG)
sub_in(where('tuo_ba_he_lian'), 'tuo_ba_he_lian', '\tfather="tuo_ba_tan_shi_huai"', '\tfather="tan_shi_huai" # %s：原指重复条目 tuo_ba_tan_shi_huai（已删）' % TAG)
log.append('删 tuo_ba_tan_shi_huai；tuo_ba_zhe_ju、tuo_ba_he_lian 父亲改 tan_shi_huai')

# 6 下狱死三人
DUN = 'death = { death_reason = death_dungeon }'
sub_in(where('du_qiao'), 'du_qiao', r'177\.7\.1=\{(\s*)death=yes', r'147.12.1={ # %s：原 177；建和元年冬与李固同下狱死\1%s' % (TAG, DUN), regex=True)
sub_in(where('li_yun'), 'li_yun', r'182\.7\.1=\{(\s*)death=yes', r'159.12.1={ # %s：原 182；延熹二年白马令李云上书，下狱死\1%s' % (TAG, DUN), regex=True)
sub_in(where('du_zhong'), 'du_zhong', r'175\.7\.1=\{(\s*)death=yes', r'159.12.1={ # %s：原 175；延熹二年上书愿与李云同日死，下狱死\1%s' % (TAG, DUN), regex=True)
log.append('du_qiao 卒 177 -> 147.12.1；li_yun 卒 182 -> 159.12.1；du_zhong 卒 175 -> 159.12.1（death_dungeon）')

# 7 范滂：汝南征羌人，建宁二年（169）大诛党人，死狱中，年三十三（后汉书·党锢列传）
f = where('fan_pang')
sub_in(f, 'fan_pang', '\tculture="qiang"', '\tculture="han" # %s：原 qiang；范滂汝南征羌人（征羌是县名）' % TAG)
sub_in(f, 'fan_pang', '\trite="shamanism"', '\trite="jingxue" # %s：原 shamanism' % TAG)
sub_in(f, 'fan_pang', r'202\.7\.1=\{(\s*)death=yes', r'169.11.1={ # %s：原 202；建宁二年党锢，死狱中\1%s' % (TAG, DUN), regex=True)
log.append('fan_pang 范滂 文化 qiang -> han、礼仪 -> jingxue、卒 202 -> 169.11.1')

# 8 郑飒：中常侍，熹平元年以交通勃海王悝收送北寺狱死（后汉书·勃海孝王悝传）
f = where('zheng_sa')
sub_in(f, 'zheng_sa', '\trite="shamanism"', '\trite="jingxue" # %s：原 shamanism' % TAG)
sub_in(f, 'zheng_sa', r'210\.7\.1=\{(\s*)death=yes', r'172.10.1={ # %s：原 210；熹平元年下北寺狱死\1%s' % (TAG, DUN), regex=True)
log.append('zheng_sa 郑飒 礼仪 -> jingxue、卒 210 -> 172.10.1')

print('\n'.join(log))
if WRITE:
    for f, (bom, s) in files.items():
        open(os.path.join(ROOT, f), 'wb').write((b'\xef\xbb\xbf' if bom else b'') + s.encode('utf-8'))
    print('已写入', list(files))
