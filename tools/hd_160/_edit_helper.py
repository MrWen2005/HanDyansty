# -*- coding: utf-8 -*-
"""精确替换小工具：保留 BOM 与原换行符；每个旧串必须恰好出现一次。"""
def edit(p, pairs):
    raw = open(p, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf'); t = raw.decode('utf-8-sig')
    eol = '\r\n' if '\r\n' in t else '\n'
    for a, b in pairs:
        a = a.replace('\n', eol); b = b.replace('\n', eol)
        assert t.count(a) == 1, (p, a, t.count(a)); t = t.replace(a, b)
    open(p, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + t.encode('utf-8'))
