# -*- coding: utf-8 -*-
"""
人际关系大修·包 B：互动距离按关系分五档 —— 批量给人物互动打补丁。

做什么：
  对每个「会查外交距离」的互动（use_diplomatic_range 显式 yes、缺省、或已是触发器形式）：
    1. use_diplomatic_range 改成触发器形式：4 档关系时不查引擎外交距离；
       已是触发器形式的，在原块里追加一行（隐式 AND）。
    2. is_valid_showing_failures_only 里加 hd_gx_range_valid_trigger（没有该块就新建一行块）；
       原 use_diplomatic_range 是触发器形式的，新增调用包在 trigger_if = { limit = { 原条件 } } 里，
       原条件不成立（原版故意不查距离）时也不查新距离。
  原本 use_diplomatic_range = no 的不动；hidden = yes 的不动；调试/测试文件不动；hd_qx_*、hd_gx_*、zz_hd_ecp_* 文件不动。
  原版有、本 mod 没有同名文件、且其中至少一个生效定义需要改的互动文件：从原版复制到 mod 同路径再打补丁。
  另：00_prison_interactions.txt 的「转入地牢」加一行包 C 的牵连调用。

幂等：所有改动行行尾带 "# hd_gx_range"。每次运行先在内存里撤掉旧改动（删插入行、按 "was:" 还原替换行），
  再按当前内容重新打补丁；内容不变就不写盘。BOM 与每行换行符原样保留。

用法：python tools/hd_gx_range/gen_hd_gx_range.py [--check]
  --check 只报告会改哪些文件，不写盘（有改动时退出码 1）。
"""
import os
import re
import sys
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
MOD_ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
MOD_DIR = os.path.join(MOD_ROOT, 'common', 'character_interactions')
VAN_DIR = r'D:/SteamLibrary/steamapps/common/Crusader Kings III/game/common/character_interactions'
LIST_OUT = os.path.join(HERE, 'patched_list.txt')

MARK = '# hd_gx_range'
WAS = MARK + ' was: '
ARGS = '{ ACTOR = scope:actor RECIPIENT = scope:recipient }'
USE_CALL = 'hd_gx_range_use_engine_trigger = ' + ARGS
VALID_CALL = 'hd_gx_range_valid_trigger = ' + ARGS
RIPPLE_LINE = 'hd_gx_imprison_ripple_effect = { VICTIM = scope:recipient ACTOR = scope:puppet_or_actor TYPE = dungeon }'

EXCLUDE_FILE_RE = re.compile(r'(debug|test)', re.I)
# 其他会话/其他包独占的文件，不碰（hd_qx_* 属包 A，hd_gx_* 属包 C，zz_hd_ecp_* 属别的会话）
OWNED_ELSEWHERE_RE = re.compile(r'^(hd_qx_|hd_gx_|zz_hd_ecp_)')

TOK_RE = re.compile(r'#[^\n]*|"(?:[^"\\\n]|\\.)*"|\{|\}|=|[^\s{}=#"]+')


# ---------------------------------------------------------------- 读写
def read_file(path):
    raw = open(path, 'rb').read()
    bom = raw.startswith(b'\xef\xbb\xbf')
    text = raw[3:].decode('utf-8') if bom else raw.decode('utf-8')
    return bom, text


def write_file(path, bom, text):
    data = text.encode('utf-8')
    if bom:
        data = b'\xef\xbb\xbf' + data
    with open(path, 'wb') as f:
        f.write(data)


# ---------------------------------------------------------------- 撤销旧补丁
def unpatch(text):
    out = []
    for line in text.splitlines(keepends=True):
        body = line.rstrip('\r\n')
        eol = line[len(body):]
        if WAS in body:
            indent = re.match(r'[ \t]*', body).group(0)
            orig = body.split(WAS, 1)[1]
            out.append(indent + orig + eol)
        elif body.rstrip().endswith(MARK):
            continue
        else:
            out.append(line)
    return ''.join(out)


# ---------------------------------------------------------------- 解析
class Block:
    __slots__ = ('key', 'key_pos', 'open', 'close', 'children')

    def __init__(self, key, key_pos, open_pos):
        self.key, self.key_pos, self.open, self.close = key, key_pos, open_pos, None
        self.children = []  # (key, key_pos, value_str or Block)


def parse_top(text):
    """返回 (顶层块列表, 结束时深度)。每个顶层块带直接子项。"""
    tops = []
    stack = []
    toks = [(m.group(0), m.start()) for m in TOK_RE.finditer(text) if not m.group(0).startswith('#')]
    i = 0
    n = len(toks)
    while i < n:
        t, p = toks[i]
        if t == '{':
            # 匿名块
            stack.append(Block(None, p, p))
            i += 1
            continue
        if t == '}':
            if stack:
                b = stack.pop()
                b.close = p
                if not stack and b.key is not None:
                    tops.append(b)
            i += 1
            continue
        # key = value / key = { / key < value ...
        if i + 2 < n and toks[i + 1][0] == '=':
            v, vp = toks[i + 2]
            if v == '{':
                b = Block(t, p, vp)
                if len(stack) == 1:
                    stack[0].children.append((t, p, b))
                stack.append(b)
                i += 3
                continue
            else:
                if len(stack) == 1:
                    stack[0].children.append((t, p, v))
                i += 3
                continue
        i += 1
    return tops, len(stack)


def child(block, key):
    for k, p, v in block.children:
        if k == key:
            return k, p, v
    return None


def interaction_info(block):
    """互动定义返回 dict，否则 None。"""
    if child(block, 'category') is None:
        return None
    h = child(block, 'hidden')
    udr = child(block, 'use_diplomatic_range')
    if udr is None:
        mode = 'default'
    elif isinstance(udr[2], Block):
        mode = 'trigger'
    else:
        mode = udr[2]
    return {'hidden': h is not None and h[2] == 'yes', 'mode': mode, 'udr': udr,
            'ivsfo': child(block, 'is_valid_showing_failures_only')}


def needs_patch(info):
    return (not info['hidden']) and info['mode'] in ('default', 'yes', 'trigger')


# ---------------------------------------------------------------- 打补丁
def line_index_of(starts, pos):
    # starts: 每行起点偏移
    lo, hi = 0, len(starts) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if starts[mid] <= pos:
            lo = mid
        else:
            hi = mid - 1
    return lo


def flatten(s):
    s = re.sub(r'#[^\n]*', '', s)
    return re.sub(r'\s+', ' ', s).strip()


class Patcher:
    def __init__(self, text):
        self.text = text
        self.lines = text.splitlines(keepends=True)
        self.starts = []
        acc = 0
        for ln in self.lines:
            self.starts.append(acc)
            acc += len(ln)
        self.ops = []  # (line_idx, order, kind, payload)

    def li(self, pos):
        return line_index_of(self.starts, pos)

    def body(self, idx):
        ln = self.lines[idx]
        return ln.rstrip('\r\n')

    def eol(self, idx):
        ln = self.lines[idx]
        e = ln[len(ln.rstrip('\r\n')):]
        if e:
            return e
        return '\r\n' if '\r\n' in self.text else '\n'

    def indent(self, idx):
        return re.match(r'[ \t]*', self.body(idx)).group(0)

    def insert_after(self, idx, order, content_lines):
        self.ops.append((idx, order, 'ins', content_lines))

    def replace(self, idx, new_body):
        self.ops.append((idx, 0, 'rep', new_body))

    def apply(self):
        lines = list(self.lines)
        # 从下往上
        for idx, order, kind, payload in sorted(self.ops, key=lambda o: (o[0], o[1]), reverse=True):
            if kind == 'rep':
                lines[idx] = payload + self.eol(idx)
            else:
                e = self.eol(idx)
                if not lines[idx].endswith(('\n', '\r')):
                    lines[idx] = lines[idx] + e
                lines[idx + 1:idx + 1] = [c + e for c in payload]
        return ''.join(lines)


def child_indent(p, block):
    """块内子项缩进：取 category 行的缩进。"""
    c = child(block, 'category')
    return p.indent(p.li(c[1]))


def patch_block(p, block, info, problems, fname):
    ind = child_indent(p, block)
    key_line = p.li(block.open)
    if p.body(key_line).rstrip().split('#')[0].rstrip()[-1:] != '{':
        problems.append(f'{fname}:{block.key}: 定义开头行不以 {{ 结尾，跳过')
        return False
    mode = info['mode']
    limit_inner = None
    anchor = key_line  # 新建 is_valid_showing_failures_only 插在它后面
    anchor_order = 1
    if mode == 'default':
        p.insert_after(key_line, 0, [f'{ind}use_diplomatic_range = {{ {USE_CALL} }} {MARK}'])
        anchor, anchor_order = key_line, 1
    elif mode == 'yes':
        idx = p.li(info['udr'][1])
        b = p.body(idx)
        code = b.split('#', 1)[0].strip()
        if code != 'use_diplomatic_range = yes':
            problems.append(f'{fname}:{block.key}: use_diplomatic_range = yes 不独占一行（{b.strip()}），跳过')
            return False
        lead = p.indent(idx)
        p.replace(idx, f'{lead}use_diplomatic_range = {{ {USE_CALL} }} {WAS}{b[len(lead):]}')
        anchor, anchor_order = idx, 1
    elif mode == 'trigger':
        ub = info['udr'][2]
        oidx = p.li(ub.open)
        cidx = p.li(ub.close)
        if oidx == cidx or p.body(oidx).split('#', 1)[0].rstrip()[-1:] != '{':
            problems.append(f'{fname}:{block.key}: 触发器形式的 use_diplomatic_range 写在一行里，跳过')
            return False
        limit_inner = flatten(p.text[ub.open + 1:ub.close])
        p.insert_after(oidx, 0, [f'{ind}\t{USE_CALL} {MARK}'])
        anchor, anchor_order = cidx, 1

    call = VALID_CALL
    if limit_inner is not None:
        call = f'trigger_if = {{ limit = {{ {limit_inner} }} {VALID_CALL} }}'

    iv = info['ivsfo']
    if iv is None:
        p.insert_after(anchor, anchor_order, [f'{ind}is_valid_showing_failures_only = {{ {call} }} {MARK}'])
    elif isinstance(iv[2], Block):
        vb = iv[2]
        oidx = p.li(vb.open)
        cidx = p.li(vb.close)
        if p.li(iv[1]) != oidx:
            problems.append(f'{fname}:{block.key}: is_valid_showing_failures_only 的键与 {{ 不在同一行，跳过')
            return False
        if oidx == cidx:
            # 一行写完的块：整行替换，原文存进 was:
            b = p.body(oidx)
            lead = p.indent(oidx)
            code = b[len(lead):]
            if not code.startswith('is_valid_showing_failures_only'):
                problems.append(f'{fname}:{block.key}: 一行式 is_valid_showing_failures_only 前面还有别的内容，跳过')
                return False
            new = code.split('#', 1)[0].rstrip()
            new = new.replace('{', '{ ' + call, 1)
            p.replace(oidx, f'{lead}{new} {WAS}{code}')
        else:
            if p.body(oidx).split('#', 1)[0].rstrip()[-1:] != '{':
                problems.append(f'{fname}:{block.key}: is_valid_showing_failures_only 开头行 {{ 后还有内容，跳过')
                return False
            p.insert_after(oidx, 0, [f'{ind}\t{call} {MARK}'])
    else:
        problems.append(f'{fname}:{block.key}: is_valid_showing_failures_only 不是块，跳过')
        return False
    return True


def patch_ripple(p, block, problems):
    """move_to_dungeon_interaction：在 custom_tooltip = MOVE_PRISONER_TO_DUNGEON 之后加包 C 牵连。"""
    seg = p.text[block.open:block.close]
    m = re.search(r'custom_tooltip = MOVE_PRISONER_TO_DUNGEON', seg)
    if not m:
        problems.append('00_prison_interactions.txt: move_to_dungeon_interaction 里找不到 MOVE_PRISONER_TO_DUNGEON，未加牵连')
        return False
    idx = p.li(block.open + m.start())
    p.insert_after(idx, 5, [f'{p.indent(idx)}{RIPPLE_LINE} {MARK}'])
    return True


# ---------------------------------------------------------------- 主流程
def main():
    check = '--check' in sys.argv
    mod_files = sorted(f for f in os.listdir(MOD_DIR) if f.endswith('.txt'))
    van_files = sorted(f for f in os.listdir(VAN_DIR) if f.endswith('.txt'))
    sources = {}
    for f in van_files:
        sources[f] = ('v', os.path.join(VAN_DIR, f))
    for f in mod_files:
        sources[f] = ('m', os.path.join(MOD_DIR, f))

    # 读 + 撤销旧补丁 + 解析
    data = {}
    problems = []
    for f in sorted(sources):
        src, path = sources[f]
        bom, text = read_file(path)
        clean = unpatch(text) if src == 'm' else text
        tops, depth = parse_top(clean)
        if depth != 0:
            problems.append(f'{f}: 括号不配平（深度 {depth}），整份跳过')
            tops = []
        data[f] = {'src': src, 'path': path, 'bom': bom, 'orig': text, 'clean': clean, 'tops': tops}

    # 生效定义（文件名字母序，后者覆盖前者）
    effective = {}
    for f in sorted(data):
        for b in data[f]['tops']:
            info = interaction_info(b)
            if info is not None:
                effective[b.key] = f

    patched = []      # (file, key, mode, effective?)
    new_copies = []
    skipped_hidden = []
    changed = []
    for f in sorted(data):
        d = data[f]
        if EXCLUDE_FILE_RE.search(f) or OWNED_ELSEWHERE_RE.match(f):
            continue
        targets = []
        for b in d['tops']:
            info = interaction_info(b)
            if info is None:
                continue
            if info['hidden'] and info['mode'] in ('default', 'yes', 'trigger'):
                if effective.get(b.key) == f:
                    skipped_hidden.append((f, b.key))
                continue
            if needs_patch(info):
                targets.append((b, info))
        if not targets:
            continue
        if d['src'] == 'v':
            if not any(effective.get(b.key) == f for b, _ in targets):
                continue  # 全部被别处同名定义遮蔽，不复制
            new_copies.append(f)
        else:
            # 往次运行复制过来的原版覆盖：撤掉补丁后与原版逐字相同
            vp = os.path.join(VAN_DIR, f)
            if os.path.exists(vp) and read_file(vp)[1] == d['clean']:
                new_copies.append(f)
        p = Patcher(d['clean'])
        for b, info in targets:
            if patch_block(p, b, info, problems, f):
                patched.append((f, b.key, info['mode'], effective.get(b.key) == f))
        if f == '00_prison_interactions.txt':
            for b in d['tops']:
                if b.key == 'move_to_dungeon_interaction':
                    patch_ripple(p, b, problems)
        new_text = p.apply()
        target_path = os.path.join(MOD_DIR, f)
        if d['src'] == 'v' or new_text != d['orig']:
            changed.append(f)
            if not check:
                write_file(target_path, d['bom'], new_text)

    # 清单
    eff_cnt = sum(1 for x in patched if x[3])
    lines = ['# hd_gx_range 生成器输出清单（自动生成，勿手改）',
             f'# 打补丁的互动定义 {len(patched)} 个，其中最终生效的 {eff_cnt} 个',
             f'# 从原版复制的新覆盖文件 {len(new_copies)} 份', '']
    lines.append('[新增原版覆盖]')
    lines += new_copies
    lines.append('')
    lines.append('[跳过：hidden = yes 且会查距离的生效定义]')
    lines += [f'{f}\t{k}' for f, k in skipped_hidden]
    lines.append('')
    lines.append('[打补丁的互动]  文件\t互动\t原 use_diplomatic_range\t是否最终生效')
    lines += [f'{f}\t{k}\t{m}\t{"生效" if e else "被遮蔽"}' for f, k, m, e in patched]
    lines.append('')
    lines.append('[问题]')
    lines += problems
    out = '\n'.join(lines) + '\n'
    if not check:
        with open(LIST_OUT, 'w', encoding='utf-8-sig', newline='\n') as fh:
            fh.write(out)
    print(f'patched={len(patched)} effective={eff_cnt} copies={len(new_copies)} '
          f'hidden_skipped={len(skipped_hidden)} files_changed={len(changed)} problems={len(problems)}')
    for pr in problems:
        print('  !', pr)
    if check and changed:
        print('会改动：', ', '.join(changed))
        sys.exit(1)


if __name__ == '__main__':
    main()
