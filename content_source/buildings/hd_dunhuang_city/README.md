# 敦煌城可编辑源场景（2026-11-28）

- 文件：`hd_dunhuang_city.blend`（Blender 4.2，io_pdx_mesh 0.91）。集合 `DUNHUANG_ASSEMBLY` 是全部实例；`PREFABS`、`SOURCE_IMPORTS` 是隐藏的只读部件。
- 坐标：蓝图上北，1 蓝图像素 = 0.04 模型单位；Blender X=(图X-300)×0.04，Y=(320-图Y)×0.04。场景内文本「说明.txt」「敦煌布局.json」记录了全部布局参数。
- 参考：敦煌博物馆沙盘照片（斜拍远景一张、近景一张），透视矫正后按营造法式比例重排。
- 部件（只读原版，不含营造法式的模型和贴图）：
  - 城墙、城门、角台：fp3 波斯城墙 walls_01 墙身、walls_02 门廊与圆塔，同一等比倍率 0.5993（墙顶 0.80）；
  - 子城墙同款，倍率 0.4493（顶 0.60）；院墙同款，倍率 0.1872（顶 0.25）；
  - 子城门、鼓楼：chinese_walls_04 门楼单立，在 x=-0.979/+0.899 处裁切封口；
  - 民居：波斯/中东平顶房（大街两侧、南关、城郊）+ 中式坡顶房（巷内院落、子城）；县衙 castle_02、城隍庙与佛寺 monastery、守备署 barracks。
- 地表：`ground_decal` 是 decal_local 底面贴花（路、院落铺地、门外车辙、城外水渠与田块），贴图自绘，不是地面网格。
- 导出：`D:\codex_checks\hd_dunhuang_city` 里依次运行 40_export.py、41_validate_roundtrip.py、42_han_textures.py（中式部件改指 hd_han_textures 汉代配色）。
