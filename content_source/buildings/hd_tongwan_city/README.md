# 统万城可编辑源场景

`hd_tongwan_city.blend` 为正式可编辑交付；`TONGWAN_ASSEMBLY` 集合内每个实例可单独移动、旋转或统一缩放，`SOURCE_IMPORTS` / `PREFABS` 为隐藏只读源部件；蓝图与布局 JSON 内嵌。

- 蓝图上北下南；1 蓝图像素 = 0.04 模型单位；Blender X=(图X-202)×0.04，Y=(245-图Y)×0.04。地图定位缩放 1.1，不计入单体倍率。
- 北侧宫城 + 南城，城墙 8 像素向内加厚，墙顶 0.70；城门 4、哨所 6。
- 宫殿群 hd_handai_gongdianqun_01，宫殿01 ×3 hd_handai_gongdian_01，民居 30 座，游牧营地 mpo_herder_camp（帐篷+木栅，0.5 倍，不含地面贴花）。
- 地面：已按用户要求删除（场景、mesh 与 .asset 均不含地面，配套贴图已移除）。

脚本与验收记录：`D:\codex_checks\hd_tongwan_city`（build_library_tongwan.py → plan_tongwan_v1.py → assemble_tongwan_v1.py → export_tongwan.py → validate_tongwan_roundtrip.py；验收说明.md）。仅 LOD0；未启动 CK3 验证。
