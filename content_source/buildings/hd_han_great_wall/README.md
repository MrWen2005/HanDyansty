# 长城标准段（可编辑源）

- `hd_han_great_wall_pieces.blend`：三种标准段 `hd_han_great_wall_tower` / `_b9` / `_b45`，Blender 坐标 x 沿墙、y 墙厚、z 向上，原点在段中心。
- 来源：原版 `tgp_great_wall_05.mesh` 的 12 单位直段（部件库 `D:/codex_checks/hd_wuwei_city/source_library.blend` 的 `wall`），只裁切不拉伸；敌台在 -x 端被原版裁开的端面已补封口。
- 重新导出：`D:/codex_checks/hd_han_great_wall/bl_make_pieces.py`；摆放：`plan_placement.py` → `deploy.py`。
