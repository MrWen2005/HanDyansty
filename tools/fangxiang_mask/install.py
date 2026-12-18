# 将方相氏面具、基因、理发店选项及中文名称安装到主模组，跳过已有条目。
# Usage: python -P install.py <mods_root> <scratch_work_dir>
import sys, os, shutil, re
ROOT, WORK = sys.argv[1], sys.argv[2]
C = os.path.join(ROOT, "HanDyansty")
NAME_M = "m_headgear_hd_huaxia_fangxiang_mask"
NAME_F = "f_headgear_hd_huaxia_fangxiang_mask"
TPL = "hd_huaxia_fangxiang_mask"
FLAG = "hd_fangxiangshi"
log = []

MIXED = set()
def read(p):
    b = open(p, "rb").read()
    bom = b.startswith(b"\xef\xbb\xbf")
    t = b[3:].decode("utf-8") if bom else b.decode("utf-8")
    n_crlf, n_lf = t.count("\r\n"), t.count("\n")
    if 0 < n_crlf < n_lf:
        MIXED.add(p)                       # mixed endings: never rewrite the whole file (git noise)
    crlf = n_crlf * 2 >= n_lf
    return t.replace("\r\n", "\n"), bom, crlf
def write(p, t, bom, crlf):
    if p in MIXED:
        raise SystemExit(f"{p}: mixed line endings, refusing a whole-file rewrite (use byte insertion)")
    if crlf:
        t = t.replace("\n", "\r\n")
    with open(p, "wb") as f:
        f.write((b"\xef\xbb\xbf" if bom else b"") + t.encode("utf-8"))
def insert_after_bytes(p, pattern, text):
    """Insert text after the first regex match in the raw bytes, using the line ending found at the match."""
    b = open(p, "rb").read()
    m = re.search(pattern, b, re.S)
    if not m:
        return False
    nl = b"\r\n" if m.group(0).endswith(b"\r\n") else b"\n"
    open(p, "wb").write(b[:m.end()] + text.encode("utf-8").replace(b"\n", nl) + b[m.end():])
    return True

# ------------------------------------------------------------------ art
dst = os.path.join(C, "gfx/models/portraits/m_headgear/hd_huaxia/fangxiang_mask")
os.makedirs(dst, exist_ok=True)
for sub, files in (("out_male", [NAME_M + ".mesh", NAME_M + "_bs_fat.mesh"]), ("out_female", [NAME_F + ".mesh", NAME_F + "_bs_fat.mesh"]),
                   ("texout", [NAME_M + "_diffuse.dds", NAME_M + "_normal.dds", NAME_M + "_properties.dds"])):
    for f in files:
        shutil.copy2(os.path.join(WORK, sub, f), os.path.join(dst, f))
        log.append("copied " + f)
def mesh_block(n):
    return f'''pdxmesh = {{
	name = "{n}_mesh"
	file = "{n}.mesh"

	blend_shape = {{ id = "{n}_bs_fat"	type = "{n}_bs_fat.mesh" }}

	meshsettings = {{
		name = "{n}Shape"
		index = 0
		texture_diffuse = "{NAME_M}_diffuse.dds"
		texture_normal = "{NAME_M}_normal.dds"
		texture_specular = "{NAME_M}_properties.dds"
		shader = "portrait_attachment"
		shader_file = "gfx/FX/jomini/portrait.shader"
	}}
}}

entity = {{
	name = "{n}_entity"
	pdxmesh = "{n}_mesh"

	attribute = {{ name = "bs_fat_1"	blend_shape = "{n}_bs_fat" }}
}}
'''
asset = ("# Fangxiangshi nuo mask (2026-11-25): purchased 3d66 #22201659, reshaped (no skull crown, four golden eyes).\n"
         "# Male and female meshes are fitted to their own heads and share one texture set.\n\n"
         + mesh_block(NAME_M) + "\n" + mesh_block(NAME_F))
open(os.path.join(dst, NAME_M + ".asset"), "w", encoding="utf-8", newline="\n").write(asset)
log.append("asset written")

# ------------------------------------------------------------------ accessories (HanDyansty)
p = os.path.join(C, "gfx/portraits/accessories/hd_huaxia_headgear.txt")
t, bom, crlf = read(p)
if NAME_M not in t:
    acc = "\n# 2026-11-25 方相氏面具：头饰槽，hat 压发、no_beard 去须（面具盖住下巴）\n"
    for n in (NAME_M, NAME_F):
        acc += (f"{n} = {{\n\tset_tags = \"hat,no_beard,snug_headgear\"\n"
                f"\tentity = {{ required_tags = \"hood_on\" shared_pose_entity = head }}\n"
                f"\tentity = {{ required_tags = \"\" shared_pose_entity = head entity = {n}_entity }}\n}}\n\n")
    t = t.rstrip("\n") + "\n" + acc
    write(p, t, bom, crlf); log.append("accessories appended")

# ------------------------------------------------------------------ gene template (HanDyansty)
GENE = (f"\n\t\t\t# 2026-11-25 方相氏面具（男女各一网格）\n\t\t\t{TPL} = {{\n\t\t\t\tindex = 294\n"
        f"\t\t\t\tmale = {{ 1 = {NAME_M} }}\n\t\t\t\tfemale = {{ 1 = {NAME_F} }}\n"
        "\t\t\t\tboy = male\n\t\t\t\tgirl = female\n\t\t\t}\n")
p = os.path.join(C, "common/genes/06_genes_special_accessories_headgear.txt")
t, bom, crlf = read(p)
if TPL + " = {" in t:
    log.append("HanDyansty gene already present")
else:
    if re.search(r"index = 294\b", t):
        raise SystemExit("HanDyansty: index 294 already used")
    # byte-level insertion: HanDyansty's gene file has mixed LF / CRLF lines that must stay untouched
    if not insert_after_bytes(p, rb"\t\t\thd_huaxia_zibu_guan_red = \{.*?\n\t\t\t\}\r?\n", GENE):
        raise SystemExit("HanDyansty: anchor hd_huaxia_zibu_guan_red not found")
    log.append("HanDyansty gene inserted")

# ------------------------------------------------------------------ editor entry (HanDyansty 00_hd_barbershop)
p = os.path.join(C, "gfx/portraits/portrait_modifiers/00_hd_barbershop.txt")
t, bom, crlf = read(p)
if TPL not in t:
    m = re.search(r"\tadd_accessory_modifiers = \{\n\t\tgene = headgear\n\t\ttemplate = hd_huaxia_zibu_guan_red\n\t\}\n", t)
    if not m:
        raise SystemExit("editor anchor not found")
    ins = f"\n\tadd_accessory_modifiers = {{\n\t\tgene = headgear\n\t\ttemplate = {TPL}\n\t}}\n"
    t = t[:m.end()] + ins + t[m.end():]
    write(p, t, bom, crlf); log.append("editor entry inserted")

# ------------------------------------------------------------------ flag rule (new file in HanDyansty)
p = os.path.join(C, "gfx/portraits/portrait_modifiers/07_zz_hd_fangxiangshi_mask.txt")
rule = f"""# 2026-11-25 方相氏面具：带角色旗标 {FLAG} 的角色（男女皆可）在肖像中戴方相氏面具。
# 旗标由今后的事件/决议授予（add_character_flag = {FLAG}），本文件只负责外观。
# 与孝帽一样受 portrait_wear_no_headgear_trigger 约束（16 岁以下、囚犯、no_hat、裸体等不戴）。
# priority 10：压过葬礼孝帽(9)、汉服池(3)、甲胄(4)、黄巾(7)、张角(8)；乞丐/裸体等事件服装照旧让位。
hd_fangxiangshi_mask_headgear = {{
	usage = game
	selection_behavior = max
	priority = 10

	hd_fangxiangshi_preserve_event_headgear = {{
		dna_modifiers = {{ }}
		outfit_tags = {{ beggar_rags hajj_clothes mena_stealth jester_outfit mena_stealth_hood spectacles_outfit spouse_outfit western_stealth western_stealth_hood imaginary_friend_adult imaginary_friend_child nightgown no_clothes no_headgear }}
		weight = {{ base = 0 }}
	}}
	hd_fangxiangshi_mask = {{
		dna_modifiers = {{
			accessory = {{ mode = add gene = headgear template = {TPL} range = {{ 0 1 }} }}
		}}
		weight = {{ base = 0 modifier = {{ add = 100 has_character_flag = {FLAG} portrait_wear_no_headgear_trigger = no }} }}
	}}
}}
"""
if not os.path.exists(p):
    open(p, "w", encoding="utf-8-sig", newline="\n").write(rule); log.append("flag rule written")

# ------------------------------------------------------------------ grant / remove effects; also silences "flag never set"
EFF = f"""# 2026-11-25 方相氏面具：授予 / 移除方相氏身份旗标。肖像规则在 HanDyansty 的
# gfx/portraits/portrait_modifiers/07_zz_hd_fangxiangshi_mask.txt，带此旗标的角色在肖像中戴方相氏面具。
# 供以后的大傩事件 / 决议调用（character scope）；有了这里的 add_character_flag，error.log 不再报旗标从未设置。
hd_grant_fangxiangshi_effect = {{
	add_character_flag = {FLAG}
}}

hd_remove_fangxiangshi_effect = {{
	remove_character_flag = {FLAG}
}}
"""
p = os.path.join(C, "common/scripted_effects/zz_hd_fangxiangshi_effects.txt")
if not os.path.exists(p):
    open(p, "w", encoding="utf-8-sig", newline="\n").write(EFF); log.append("HanDyansty effects written")

# ------------------------------------------------------------------ 中文理发店名称
p = os.path.join(C, "localization/simp_chinese/hd_huaxia_headgear_l_simp_chinese.yml")
t, bom, crlf = read(p)
if NAME_M not in t:
    add = "".join(f' PORTRAIT_MODIFIER_hd_barber_headwear_{n}: "方相氏面具"\n' for n in (NAME_M, NAME_F))
    t = t.rstrip("\n") + "\n" + add
    write(p, t, bom, crlf); log.append("loc HanDyansty simp_chinese")
print("\n".join(log))
print("INSTALL_DONE")
