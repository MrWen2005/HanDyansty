# 悬瓠城可编辑源场景（hd_xuanhu_city.blend）

- 2026-11-28 用 ck3-illustration-city 技能、按营造法式比例新做。工作目录：`D:\codex_checks\hd_xuanhu_city`，几何在 `xh_geom.py`，规划在 `20_plan_city.py`。
- 汝南古城悬瓠，南北朝的军事重镇。五边形主城；汝水自西来，在城北绕出瓠柄河湾，沿东墙外南下，东南积成湖面。
- 城内以军营为主：
  - 东营、南营、西营共 10 座 barracks，营门朝路；
  - 帅府（yamen），地上顶 0.834，不超过门楼顶 1.173；
  - 马厩 16 间、仓廪 12 间；
  - 校场：贴花画成夯土大场，配两组营帐；
  - 点将台望楼（castle_01，顶 1.55）是身份地标。
- 墙顶敌楼 22 座：castle_01，0.215 倍，落在墙顶走道上，不截墙；塔底整体藏在墙身内，塔顶 1.156。
- 城墙、城门同用 chinese_walls_04 套件，等比倍率 0.6126。
- 地表 ground_decal 是 decal_local 投影贴花，不是地面网格。
- XUANHU_ASSEMBLY 里每个实例都可以单独移动、旋转、统一缩放。PREFABS、SOURCE_IMPORTS 是隐藏的只读部件。
- 导出与回读：40_export.py → 41_validate_roundtrip.py。.asset 里三张图集的 diffuse 已改指 hd_han_textures；重导后要照 `验收说明.md` 再改一次。
