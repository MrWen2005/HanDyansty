# hd_loulan_city 可编辑源场景

- 文件：`hd_loulan_city.blend`（Blender 4.2，贴图已打包）。
- 集合：
  - `LOULAN_ASSEMBLY`：全部实例，可单独移动、旋转、统一缩放。
  - `PREFABS`、`SOURCE_IMPORTS`：隐藏的只读部件，不要改动。
- 坐标：
  - 蓝图上北；1 蓝图像素 = 0.04 模型单位。
  - Blender X =（图X − 250）× 0.04，Y =（250 − 图Y）× 0.04。
- 城墙与门楼：
  - 同用原版 fp3 波斯城墙（walls_01 墙身 + walls_02 门廊），等比倍率 0.599，墙顶 0.80。
  - 院墙用同款墙身，倍率 0.187。
  - 不可非等比拉伸。
- 实例类别（对象属性 `category`）：
  - 建筑：house、han_house、yamen、stupa、han_tower。
  - 城防：gate、wall、court_wall。
  - 其他：tree、bridge、surface。
- 重新导出：
  1. 在 `D:\codex_checks\hd_loulan_city` 依次运行 `40_export.py`、`41_validate_roundtrip.py`（Blender 后台模式）。
  2. 再运行 `50_acceptance_2d.py`、`51_acceptance_3d.py`。
- 布局：用 `20_plan_city.py` 改，然后运行 `30_assemble.py` 重新装配。直接在本场景里手改的内容，会在重新装配时被覆盖。
