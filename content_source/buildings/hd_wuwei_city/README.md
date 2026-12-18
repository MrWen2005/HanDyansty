# 武威城可编辑源场景

`hd_wuwei_city.blend` 为正式可编辑交付；`WUWEI_ASSEMBLY` 集合内每个实例可单独移动、旋转或统一缩放，`PREFABS`、`SOURCE_IMPORTS` 为隐藏只读源部件。蓝图图片与布局 JSON（`武威布局.json`、`说明.txt`）内嵌在场景中。

- 依据：用户提供的武威（姑臧）斜视插画。经仿射矫正为俯视底图后描绘功能分区蓝图，再生成摆放蓝图，两步均经用户确认（2026-11-25）。
- 方位与比例：蓝图上北（群山在北、临河子城在南），尺寸 500×500，1 蓝图像素 = 0.04 模型单位。Blender X=(图X-245)×0.04，Y=(179-图Y)×0.04，Z 向上。地图定位缩放未定，不计入单体倍率。
- 城墙与城门：同用开源 `chinese_walls_04` 套件，统一等比倍率 0.6126，保持原截面比例。墙厚 10.5 px，墙身垛口顶 0.65，门楼顶 1.17。墙段按长度平面裁切，切口封面。凸角由一段盖住转角，T 形接处抵到对方墙面。墙外面距城界内收 2.4 px，所以连地下基座在内，完整投影都不越出城界。
- 城门共 5 座：北山关门、大城南门、子城中台门、子城南门（临河）、子城西门。门楼按墙外面对齐，不越出城界。门洞离地净宽 9.7 px，各门道路中线与门洞中线偏差 0.65 px，4 px 宽路面可以通过。
- 宫殿：`hd_handai_gongdianqun_01`，倍率 0.262，朝南。
- 县衙：两座，`chinese_castle_02`（0.335）和 `chinese_castle_01`（0.355）。地上顶高 1.153，不超过门楼顶，这是用户定的规则。
- 军营：`barracks_chinese`，倍率 0.40，开口朝东侧道路（已从四面渲染确认，入口在模型局部 -Y 面）。
- 民居：61 座，取自 `tgp_building_chinese_city_01/02`，完整包围盒长边统一为 15 px，全部正面朝路，屋檐净距不小于 3 px。
- 哨塔：7 座（`outpost_chinese`，0.22），其中山上 5 座、子城墙角内侧 2 座。
- 自然场景（只做贴城部分）：
  - 岩石 75 块：原版 `cliff_rock_01/02/03`，贴图 `mountain_01_vertical`，着色器改为 snap_to_terrain。水平等比缩放，竖向最多拉高 2 倍。
  - 树 33 棵：从原版中式城市 LOD0 拆出的树冠团块加树干。
  - 河道与池苑：2026-11-27 起画在地表底面贴花里（见下条），不再有水面网格。
  - 桥 3 座：原版 `tgp_chinese_bridge_01` LOD0。桥长取实际过水宽度加 6 px，两端落在岸上；子城南门桥与门洞同轴。
- 地表（2026-11-27 改）：路面、水面网格已删除，改为一张 decal_local 地表底面贴花 `ground_decal`（`hd_wuwei_ground_decal_*.dds`，shader_file=pdxmesh_decal.shader，subpass=LocalDecals），平面 16×16 格、高 0.25 px，覆盖蓝图 B x∈[0.4,490.4]、y∈[-51,439]。贴花画夯土底面（城内不透明度约 0.70，城外外扩约 32 px 噪点破碎渐隐）、城内路（旧路面网格同形）、校场铺地、门外梳齿车辙；河道与池苑按旧水面网格同形整条画进贴花，不随底面渐隐，只在东西两端收尾。生成脚本 `D:\codex_checks\hd_wuwei_city\decal_20261127_ground_decal_wuwei.py`。不含实心地面。
- 旧部件修正：原部件库以最低点对齐地面，会把地下基座抬出地面。castle_01 被抬高 0.375、castle_02 1.214、barracks 0.117、outpost 0.211（均为原生单位），现已按原生地面放回。

复现脚本在 `D:\codex_checks\hd_wuwei_city`，按以下顺序运行：
1. `build_library_wuwei.py`（Blender）
2. `build_kit_parts.py`（Blender）
3. `plan_wuwei_v1.py`
4. `assemble_wuwei.py`（Blender）
5. `export_wuwei.py`（Blender）
6. `validate_wuwei_roundtrip.py`（Blender）
7. `acceptance_wuwei.py`
8. `accept_blender.py`（Blender）

共用的裁切封口函数在 `wuwei_mesh_ops.py`。

正式导出只有 LOD0，尚未做 CK3 实机显示与性能验证。

## 接入（2026-11-25，HanDyansty）
- 建筑：`hd_guzang_city_01_lv1` → `hd_guzang_city_01` → `hd_guzang_city_01_lv3`，名称「姑臧城」，玩法照晋阳城三级（部落领地不可建）。三级都用 `hd_building_special_wuwei_city_mesh`。
- 1.21 特殊地区为 `WJ_121_hd_guzang_city_01_lv1_district`；省份 1564（# GUZANG）已加 `special_district_slot`。
- 定位点 special_building_locators id=1564：位置 (5236.3, 0, 4189.7)，旋转 180°（四元数 0 1 0 0，山南河北，与省内南高北低的地形一致），缩放 2.5。按完整导出几何投影：省外 0、压地图河道 0，距省界最小 0.36 px、距河道最小 0.50 px。
- 地形高差大（省内高度图 24–61 级）。岩石、宫殿、桥原为不随地形的 standard 系着色器，已改为 snap_to_terrain / snap_to_terrain_atlas，贴图槽不变。
- 本地化：简中与英文都已写，日韩未做；HanJin 副本模组未同步。
