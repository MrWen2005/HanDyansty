# -*- coding: utf-8 -*-
"""汉晋春秋脚本调用图（160 误触发清理用，2026-12-15）。在 mod 根目录运行的其它脚本 import 本文件。

做什么：
  - 解析 common/ 下逻辑目录与 events/ 的 .txt（去注释、按花括号建树）
  - 定义：scripted_effects / scripted_triggers / 事件 ID / on_action / 其它目录顶层块（决议、互动、故事、局势、scripted_gui……）
  - 引用边：定义体内任一键名或标量值恰为某个已定义名字（effect、trigger、事件、on_action），即记一条边
  - 开局日求值：对 game_start_date 比较、以及只含这类比较的 scripted_trigger 做三值求值（真/假/不知）；
    在给定开局日下为「假」的 trigger / limit 视为挡住，其下内容不算可达

可选 overlay：传入 {相对路径: 文件文本}，用来替换某些文件（例如用 baseline 旧文件算「改前」的图）。
"""
import os, re, glob

ROOT = os.getcwd()

LOGIC_DIRS = [
    'scripted_effects', 'scripted_triggers', 'on_action', 'decisions', 'character_interactions',
    'story_cycles', 'situation', 'scripted_guis', 'activities', 'schemes', 'casus_belli_types',
    'great_projects', 'important_actions', 'laws', 'buildings', 'struggle', 'factions',
    'council_tasks', 'court_positions', 'artifacts', 'legends', 'epidemics', 'travel', 'traits',
    'secret_types', 'task_contracts', 'house_aspirations', 'diarchies', 'governments',
    'script_values', 'scripted_modifiers', 'game_rules', 'succession_election', 'confederation_types',
    'courtier_guest_management', 'achievements', 'domiciles', 'subject_contracts', 'house_unities',
    'vassal_stances', 'holy_orders', 'combat_phase_events', 'tutorial_lesson_chains', 'scripted_rules',
    'trade', 'legitimacy', 'puppets', 'districts', 'religion',
    'customizable_localization', 'event_backgrounds', 'event_themes', 'effect_localization',
    'trigger_localization', 'messages', 'bookmarks', 'culture', 'dynasty_houses', 'coat_of_arms',
]

EVENT_RE = re.compile(r'^[A-Za-z_][\w]*\.\d+$')


class Node:
    __slots__ = ('key', 'op', 'val', 'line')

    def __init__(self, key, op, val, line):
        self.key, self.op, self.val, self.line = key, op, val, line


def tokenize(text):
    toks = []
    i, n, line = 0, len(text), 1
    while i < n:
        c = text[i]
        if c == '\n':
            line += 1; i += 1; continue
        if c in ' \t\r\ufeff':
            i += 1; continue
        if c == '#':
            j = text.find('\n', i)
            i = n if j < 0 else j
            continue
        if c in '{}':
            toks.append((c, line)); i += 1; continue
        if c == '"':
            j = i + 1
            while j < n and text[j] != '"':
                if text[j] == '\n':
                    line += 1
                j += 1
            toks.append((text[i:j + 1], line)); i = j + 1; continue
        if c in '<>!?=':
            if i + 1 < n and text[i + 1] == '=':
                toks.append((text[i:i + 2], line)); i += 2; continue
            toks.append((c, line)); i += 1; continue
        j = i
        while j < n and text[j] not in ' \t\r\n{}=<>!?#"':
            j += 1
        if j == i:
            i += 1; continue
        toks.append((text[i:j], line)); i = j
    return toks


OPS = {'=', '<', '>', '<=', '>=', '!=', '?=', '=='}


def parse(text):
    toks = tokenize(text)
    pos = 0

    def block():
        nonlocal pos
        out = []
        while pos < len(toks):
            t, ln = toks[pos]
            if t == '}':
                pos += 1
                return out
            if t == '{':
                pos += 1
                out.append(Node(None, None, block(), ln))
                continue
            if pos + 1 < len(toks) and toks[pos + 1][0] in OPS:
                op = toks[pos + 1][0]
                pos += 2
                if pos < len(toks) and toks[pos][0] == '{':
                    pos += 1
                    out.append(Node(t, op, block(), ln))
                elif pos < len(toks):
                    out.append(Node(t, op, toks[pos][0], ln)); pos += 1
                continue
            out.append(Node(t, None, None, ln)); pos += 1
        return out

    res = []
    while pos < len(toks):
        res.extend(block())
    return res


def read_text(path):
    with open(path, 'rb') as f:
        b = f.read()
    return b.decode('utf-8-sig', errors='replace')


class Defn:
    __slots__ = ('kind', 'name', 'file', 'line', 'body')

    def __init__(self, kind, name, file, line, body):
        self.kind, self.name, self.file, self.line, self.body = kind, name, file, line, body


def collect_files():
    files = []
    for d in LOGIC_DIRS:
        files += glob.glob(os.path.join(ROOT, 'common', d, '**', '*.txt'), recursive=True)
    files += glob.glob(os.path.join(ROOT, 'events', '**', '*.txt'), recursive=True)
    return sorted(set(os.path.relpath(f, ROOT).replace('\\', '/') for f in files))


class Graph:
    def __init__(self, overlay=None, drop_files=()):
        overlay = overlay or {}
        files = [f for f in collect_files() if f not in drop_files]
        for f in overlay:
            if f not in files:
                files.append(f)
        self.defs = {}          # (kind, name) -> [Defn]
        self.by_name = {}       # name -> set(kind)
        self.files = files
        for rel in files:
            text = overlay[rel] if rel in overlay else read_text(os.path.join(ROOT, rel))
            tree = parse(text)
            if rel.startswith('events/'):
                for nd in tree:
                    if nd.key and isinstance(nd.val, list) and EVENT_RE.match(nd.key):
                        self._add('event', nd.key, rel, nd)
                continue
            d = rel.split('/')[1]
            kind = {'scripted_effects': 'effect', 'scripted_triggers': 'trigger', 'on_action': 'on_action'}.get(d, d)
            for nd in tree:
                if nd.key and isinstance(nd.val, list):
                    self._add(kind, nd.key, rel, nd)
        self.callable_kinds = ('effect', 'trigger', 'event', 'on_action', 'story_cycles', 'situation',
                               'casus_belli_types', 'confederation_types')
        self._edges = {}

    def _add(self, kind, name, rel, nd):
        self.defs.setdefault((kind, name), []).append(Defn(kind, name, rel, nd.line, nd.val))
        self.by_name.setdefault(name, set()).add(kind)

    SPAWN_KINDS = ('story_cycles', 'situation', 'casus_belli_types', 'confederation_types')
    SPAWN_KEYS = ('cb', 'create_story', 'type', 'casus_belli')

    def resolve(self, tok, via=None):
        """Callable definitions a token may refer to. 故事/局势/宣战理由/邦联只认创建写法（cb = / create_story = / type =）。"""
        ks = self.by_name.get(tok)
        if not ks:
            return []
        return [(k, tok) for k in ks if k in self.callable_kinds
                and (k not in self.SPAWN_KINDS or via in self.SPAWN_KEYS)]

    # ---------- 三值开局日求值 ----------
    def eval_trigger_list(self, nodes, date, depth=0):
        """AND 语义。返回 False（必假）/ True（必真）/ None（不知）。"""
        res = True
        for nd in nodes:
            v = self.eval_node(nd, date, depth)
            if v is False:
                return False
            if v is None:
                res = None
        return res

    unborn = frozenset()      # 开局时尚未出生（不生成）的 history 人物 ID
    dead_vars = frozenset()   # 静态推断：在该开局日下没有任何可达设置方的旗标/变量名，读取视为假

    def eval_node(self, nd, date, depth=0):
        if depth > 20 or nd.key is None:
            return None
        k = nd.key
        if self.unborn:
            # 开局时尚未出生的 history 人物不生成：character:ID 作用域、exists、this = character:ID 都必假
            if k.startswith('character:') and k[10:] in self.unborn:
                return False
            if isinstance(nd.val, str) and nd.val.startswith('character:') and nd.val[10:] in self.unborn and (
                    k in ('exists', 'this', 'root', 'prev', 'scope:actor', 'scope:recipient') or nd.op == '?='):
                return False
        if self.dead_vars and isinstance(nd.val, str) and nd.op == '=':
            v = nd.val
            if k == 'exists' and v.startswith(('global_var:', 'var:', 'local_var:')) and '.' not in v:
                if v.split(':', 1)[1] in self.dead_vars:
                    return False
            if k in ('has_global_variable', 'has_character_flag', 'has_variable') and v in self.dead_vars:
                return False
        if k == 'game_start_date' and isinstance(nd.val, str):
            return cmp_date(date, nd.op, nd.val)
        if k in ('AND',) and isinstance(nd.val, list):
            return self.eval_trigger_list(nd.val, date, depth + 1)
        if k in ('OR',) and isinstance(nd.val, list):
            vals = [self.eval_node(c, date, depth + 1) for c in nd.val]
            if any(v is True for v in vals):
                return True
            if vals and all(v is False for v in vals):
                return False
            return None
        if k in ('NOT', 'NOR') and isinstance(nd.val, list):
            if k == 'NOT' and len(nd.val) == 1:
                v = self.eval_node(nd.val[0], date, depth + 1)
                return None if v is None else (not v)
            vals = [self.eval_node(c, date, depth + 1) for c in nd.val]
            if any(v is True for v in vals):
                return False
            if vals and all(v is False for v in vals):
                return True
            return None
        if isinstance(nd.val, list) and nd.op == '=' and (
                ':' in k or '.' in k or k.startswith('any_') or
                k in ('root', 'prev', 'this', 'liege', 'top_liege', 'holder', 'primary_title', 'capital_county',
                      'employer', 'host', 'father', 'mother', 'dynasty', 'house', 'faith', 'culture')):
            # 作用域切换 / any_ 迭代：内部条件必假则整体必假（不对 every_、count 下结论）
            if any(c.key == 'count' for c in nd.val):
                return None
            v = self.eval_trigger_list([c for c in nd.val if c.key not in ('limit',)], date, depth + 1)
            return False if v is False else None
        if nd.op == '=' and nd.val in ('yes', 'no') and ('trigger', k) in self.defs:
            ds = self.defs[('trigger', k)]
            vals = [self.eval_trigger_list(d.body, date, depth + 1) for d in ds]
            v = vals[-1]
            if v is None:
                return None
            return v if nd.val == 'yes' else (not v)
        return None

    # ---------- 引用遍历 ----------
    def walk_refs(self, nodes, date=None, path_guards=None, out=None, guards_out=None, parent=None):
        """收集 nodes 里的引用；date 给定时跳过该开局日下必假的 if/limit/trigger 分支。
        返回 [(kind, name, line)]。"""
        if out is None:
            out = []
        prev_if_false = False
        for nd in nodes:
            k = nd.key
            if isinstance(nd.val, list):
                if date is not None and k in ('if', 'else_if', 'trigger_if', 'trigger_else_if', 'while'):
                    lim = [c for c in nd.val if c.key == 'limit' and isinstance(c.val, list)]
                    if lim and self.eval_trigger_list(lim[0].val, date) is False:
                        prev_if_false = True
                        continue
                if date is not None and k in ('random_list',):
                    pass
                if date is not None and k in ('limit', 'trigger') and self.eval_trigger_list(nd.val, date) is False:
                    # 迭代器 limit 必假：该迭代器块整体不可达（由上层处理）；这里只跳过本 limit
                    continue
                if k is not None:
                    for r in self.resolve(k, '#key'):
                        out.append((r[0], r[1], nd.line))
                self.walk_refs(nd.val, date, path_guards, out, parent=k)
            else:
                if k is not None:
                    for r in self.resolve(k, '#key'):
                        out.append((r[0], r[1], nd.line))
                if isinstance(nd.val, str):
                    v = nd.val.strip('"')
                    via = k if k != 'type' or parent in ('create_story', 'start_situation', 'create_confederation') else None
                    for r in self.resolve(v, via):
                        out.append((r[0], r[1], nd.line))
        return out

    def def_blocked(self, d, date):
        """定义本身在开局日下被挡住（事件/on_action 的 trigger 必假；或迭代器 limit 必假）。"""
        if date is None:
            return False
        for c in d.body:
            if c.key == 'trigger' and isinstance(c.val, list) and d.kind in ('event', 'on_action'):
                if self.eval_trigger_list(c.val, date) is False:
                    return True
        return False

    def edges(self, key, date=None):
        ck = (key, date, self.dead_vars)
        if ck in self._edges:
            return self._edges[ck]
        res = []
        for d in self.defs.get(key, []):
            if self.def_blocked(d, date):
                continue
            body = d.body
            refs = self.walk_refs(body, date)
            for kind, name, ln in refs:
                if (kind, name) == key:
                    continue
                res.append(((kind, name), d.file, ln))
        self._edges[ck] = res
        return res

    def callers(self):
        """反向索引：(kind,name) -> set((caller kind, caller name))，不带日期。"""
        rev = {}
        for key in self.defs:
            for tgt, f, ln in self.edges(key):
                rev.setdefault(tgt, set()).add(key)
        return rev

    def reach(self, roots, date=None):
        """从 roots 出发的可达集，返回 {key: parent_key}。"""
        seen = {}
        stack = []
        for r in roots:
            if r in self.defs and r not in seen:
                if any(not self.def_blocked(d, date) for d in self.defs[r]):
                    seen[r] = None
                    stack.append(r)
        while stack:
            cur = stack.pop()
            for tgt, f, ln in self.edges(cur, date):
                if tgt in self.defs and tgt not in seen:
                    if all(self.def_blocked(d, date) for d in self.defs[tgt]):
                        continue
                    seen[tgt] = cur
                    stack.append(tgt)
        return seen


def parse_date(s):
    p = s.split('.')
    try:
        return tuple(int(x) for x in (p + ['1', '1'])[:3])
    except ValueError:
        return None


def cmp_date(date, op, val):
    a, b = parse_date(date), parse_date(val)
    if a is None or b is None:
        return None
    return {'=': a == b, '==': a == b, '!=': a != b, '<': a < b, '>': a > b, '<=': a <= b, '>=': a >= b}.get(op)


def vanilla_on_action_names(van_root=r'D:/SteamLibrary/steamapps/common/Crusader Kings III/game'):
    names = set()
    for f in glob.glob(os.path.join(van_root, 'common', 'on_action', '**', '*.txt'), recursive=True):
        for nd in parse(read_text(f)):
            if nd.key and isinstance(nd.val, list):
                names.add(nd.key)
    # 引擎直接调用、但原版脚本里不一定写块的常见 on_action：从原版说明文件补
    for f in glob.glob(os.path.join(van_root, 'common', 'on_action', '**', '*.info'), recursive=True):
        for m in re.finditer(r'^\s*([a-z_0-9]+)\s*=?\s*\{?', read_text(f), re.M):
            pass
    return names


def char_births(root=ROOT):
    """history/characters 里的人物 ID -> 出生年（取 birth 所在日期块）。"""
    res = {}
    bre = re.compile(r'(-?\d+)\.\d+\.\d+\s*=\s*\{[^{}]*?\bbirth\s*=')
    for f in glob.glob(os.path.join(root, 'history', 'characters', '**', '*.txt'), recursive=True):
        txt = re.sub(r'#[^\n]*', '', read_text(f))
        for nd_start in re.finditer(r'^([A-Za-z0-9_]+)\s*=\s*\{', txt, re.M):
            cid = nd_start.group(1)
            if cid in res:
                continue
            # 找配对右括号
            d, j = 0, nd_start.end() - 1
            n = len(txt)
            while j < n:
                c = txt[j]
                if c == '{':
                    d += 1
                elif c == '}':
                    d -= 1
                    if d == 0:
                        break
                j += 1
            m = bre.search(txt, nd_start.end(), j)
            if m:
                res[cid] = int(m.group(1))
    return res


SETTER_KEYS = {'set_global_variable', 'add_character_flag', 'set_variable', 'change_global_variable',
               'change_variable', 'add_dynasty_flag', 'add_house_flag', 'set_house_variable', 'set_dynasty_variable',
               'add_to_global_variable_list', 'add_to_variable_list'}


def setters_in(nodes, out, g=None, date=None):
    """收集一段脚本里设置的旗标/变量名（date 给定时跳过必假分支）。"""
    for nd in nodes:
        k = nd.key
        if k in SETTER_KEYS:
            if isinstance(nd.val, str):
                out.add(nd.val)
            elif isinstance(nd.val, list):
                for c in nd.val:
                    if c.key in ('name', 'flag') and isinstance(c.val, str):
                        out.add(c.val)
            continue
        if isinstance(nd.val, list):
            if g is not None and date is not None and k in ('if', 'else_if', 'trigger_if', 'while'):
                lim = [c for c in nd.val if c.key == 'limit' and isinstance(c.val, list)]
                if lim and g.eval_trigger_list(lim[0].val, date) is False:
                    continue
            setters_in(nd.val, out, g, date)
    return out


DATE_KEY = re.compile(r'^-?\d+\.\d+\.\d+$')


def history_setters(root=ROOT, date=None):
    """history/ 下脚本设的旗标/变量；date 给定时只收该日期及以前的日期块（开局时已执行的）。"""
    out = set()
    lim = parse_date(date) if date else None

    def walk(nodes, ok):
        for nd in nodes:
            if not isinstance(nd.val, list):
                continue
            o = ok
            if nd.key and DATE_KEY.match(nd.key) and lim is not None:
                o = ok and parse_date(nd.key) <= lim
            if not o:
                continue
            if nd.key in ('effect',):
                setters_in(nd.val, out)
            else:
                walk(nd.val, o)

    for f in glob.glob(os.path.join(root, 'history', '**', '*.txt'), recursive=True):
        txt = read_text(f)
        if 'effect' not in txt:
            continue
        walk(parse(txt), True)
    return out


def vanilla_setters(van_root=r'D:/SteamLibrary/steamapps/common/Crusader Kings III/game'):
    out = set()
    pat = re.compile(r'\b(?:set_global_variable|add_character_flag|set_variable|change_global_variable|change_variable|add_dynasty_flag|add_house_flag|add_to_global_variable_list|add_to_variable_list)\s*=\s*(?:\{[^}]*?\b(?:name|flag)\s*=\s*)?([A-Za-z0-9_$]+)')
    for sub in ('common', 'events', 'history'):
        for f in glob.glob(os.path.join(van_root, sub, '**', '*.txt'), recursive=True):
            for m in pat.finditer(read_text(f)):
                out.add(m.group(1))
    return out
