# -*- coding: utf-8 -*-
"""history 手工改动覆盖表（2026-12-15）。

有几个生成器会整份重写 history 文件（tools/hd_oe_import/import_oe.py、tools/hd_county5/gen_county5.py、
tools/hd_faction_fill/gen_faction_fill.py、tools/hd_580/gen_580_chars.py）。之后在这些文件里手工做的改动
（开局脚本搬入 history 的文化、礼制、雇主、卒日等）记在同目录 overlay.json，各生成器写完文件后调用
apply_file() 套回，重跑就直接得到现值。

overlay.json：{ 相对路径: { 人物/头衔 ID: [ [上下文行, 旧片段, 新片段], ... ] 或 "删除" } }
  片段是若干整行（不含换行符）；在该 ID 的顶层块里把「上下文 + 旧片段」换成「上下文 + 新片段」（上下文为改动处前 1~3 行）。
  已是新内容的跳过（可重复套用）；找不到的打印警告，不中断。

用法：
  python -I history_overlay.py apply <文件> <相对路径>      套用到一个文件（生成器末尾自动调用）
  python -I history_overlay.py capture <旧文件> <新文件> <相对路径>   从改前/改后两份文件生成该文件的条目（维护用）
"""
import os, re, sys, json, difflib

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, 'overlay.json')
ENT = re.compile(r'(?m)^([A-Za-z0-9_\.]+)[ \t]*=[ \t]*\{')


def _blocks(t):
    out = {}
    for m in ENT.finditer(t):
        i = m.end(); d = 1
        while d and i < len(t):
            c = t[i]
            if c == '#':
                j = t.find('\n', i); i = len(t) if j < 0 else j; continue
            if c == '"':
                i = t.find('"', i + 1) + 1; continue
            d += (c == '{') - (c == '}'); i += 1
        out.setdefault(m.group(1), (m.start(), i))
    return out


def _load():
    return json.load(open(TABLE, encoding='utf-8')) if os.path.exists(TABLE) else {}


def _find(lines, seq):
    n = len(seq)
    hits = [i for i in range(len(lines) - n + 1) if lines[i:i + n] == seq] if n else []
    return hits


def apply_text(text, rel, table=None, log=None):
    table = _load() if table is None else table
    ents = table.get(rel.replace('\\', '/'), {})
    nl = '\r\n' if '\r\n' in text else '\n'
    miss = 0
    blocks = _blocks(text)
    # 从文件尾往前改，前面的偏移不变
    todo = sorted(ents, key=lambda k: -blocks[k][0] if k in blocks else 1)
    for ent in todo:
        patches = ents[ent]; b = blocks.get(ent)
        if patches == '删除':                 # 整块删掉（连同块尾换行）
            if b:
                e = b[1]
                m = re.match(r'\r?\n', text[e:])
                text = text[:b[0]] + text[e + (m.end() if m else 0):]
            continue
        if not b:
            miss += 1
            if log is not None: log.append('缺少 %s' % ent)
            continue
        L = text[b[0]:b[1]].replace('\r\n', '\n').split('\n')
        for ctx, old, new in patches:
            o, n = ctx + old, ctx + new
            ho, hn = _find(L, o), _find(L, n)
            if old and ho:
                i = ho[0]; L[i:i + len(o)] = n
            elif hn:
                continue                      # 已是新内容
            elif not old and ho:
                i = ho[0]; L[i:i + len(o)] = n
            else:
                miss += 1
                if log is not None: log.append('%s 套不上：%r' % (ent, (ctx[-1:], old[:1], new[:1])))
        text = text[:b[0]] + nl.join(L) + text[b[1]:]
    return text, miss


def apply_file(path, rel):
    raw = open(path, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf')
    text = raw.decode('utf-8-sig'); log = []
    new, miss = apply_text(text, rel, log=log)
    if new != text:
        open(path, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + new.encode('utf-8'))
    print('history_overlay: %s 套用完毕，未套上 %d 处' % (rel, miss))
    for x in log[:20]: print('  ', x)
    return miss


def capture(old_text, new_text):
    """逐个 ID 比对两份文件，生成补丁（上下文取改动段前面最多 3 行，保证在块内唯一）"""
    ob, nb = _blocks(old_text), _blocks(new_text)
    res = {}
    for ent, (s, e) in nb.items():
        if ent not in ob: continue
        a = old_text[ob[ent][0]:ob[ent][1]].replace('\r\n', '\n').split('\n')
        b = new_text[s:e].replace('\r\n', '\n').split('\n')
        if a == b: continue
        ps = []
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if tag == 'equal': continue
            k = 1
            while True:
                ctx = b[max(0, j1 - k):j1]
                if k >= 3 or j1 - k <= 0 or len(_find(b, ctx + b[j1:j2])) <= 1: break
                k += 1
            ps.append([ctx, a[i1:i2], b[j1:j2]])
        res[ent] = ps
    for ent in ob:
        if ent not in nb: res[ent] = '删除'
    return res


if __name__ == '__main__':
    if sys.argv[1] == 'apply':
        sys.exit(1 if apply_file(sys.argv[2], sys.argv[3]) else 0)
    elif sys.argv[1] == 'capture':
        rd = lambda p: open(p, 'rb').read().decode('utf-8-sig')
        t = _load(); t[sys.argv[4]] = capture(rd(sys.argv[2]), rd(sys.argv[3]))
        json.dump(t, open(TABLE, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
        print(sys.argv[4], len(t[sys.argv[4]]), '个 ID')
