# hd_chaisang_city 可编辑源场景

- `hd_chaisang_city.blend`：CHAISANG_ASSEMBLY 集合内每个实例都可单独移动、旋转、等比缩放；PREFABS / SOURCE_IMPORTS 为隐藏只读部件。
- 蓝图上北（按原画，水在南）；1 蓝图像素 = 0.04 模型单位；Blender X=(图X-243.5)*0.04，Y=(163.0-图Y)*0.04。
- 城墙、城门、墩台同用 chinese_walls_04 套件，等比倍率 0.6126（墙顶 0.65）。转角按角平分面斜切，T 形接抵到宿主墙面为止。
- 重新生成：在 D:\codex_checks\hd_chaisang_city 中依次运行 20_plan_city.py → 30_assemble.py → 40_export.py → 41_validate_roundtrip.py → 50 与 51 验收（51 先在 Blender 里跑，再用系统 Python 跑）。
