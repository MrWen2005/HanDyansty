# hd_hefei_city 可编辑源场景

- `hd_hefei_city.blend`：HEFEI_ASSEMBLY 集合内每个实例都可单独移动、旋转、等比缩放；PREFABS / SOURCE_IMPORTS 为隐藏只读部件。
- 蓝图上北；1 蓝图像素 = 0.04 模型单位；Blender X=(图X-232.0)*0.04，Y=(235.5-图Y)*0.04。
- 城墙、城门、谯楼同用 chinese_walls_04 套件，等比倍率 0.6126（墙顶 0.65）。转角按角平分面斜切对接。
- 重新生成：D:\codex_checks\hd_hefei_city 中依次运行 20_plan_city.py → 21_ground_decal.py → 30_assemble.py → 40_export.py → 41_validate_roundtrip.py → 50/51 验收。
- 依据：明万历《合肥县志》合肥城郭图，汉晋化（刺史府、县寺、教弩台、逍遥津、飞骑桥、谯楼）。
- 地表（2026-11-27 起）：路、水（金斗河、护城河、南淝河、逍遥津）、府寺铺地、门外车辙都画在一张 decal_local 底面贴花里（对象 `ground_decal`，贴图 hd_hefei_ground_decal_*），旧的路面、水面网格已删；贴花贴图由 21_ground_decal.py 自绘。
