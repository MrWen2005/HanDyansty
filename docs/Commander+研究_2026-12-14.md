# Commander+ 研究（工坊 3603454649）2026-12-14

只读分析，主 mod 未改动。

## 1. 基本情况

| 项 | 值 |
|---|---|
| 名称 | Commander+ (UPDATED 1.18) |
| 适配版本 | `version="1.18*"`、`supported_version="1.18.2"`，现行原版 1.21.1.1，**落后三个大版本** |
| 规模 | 120 个文件；脚本约 1.5 万行；29 个新特质图标 + 59 张等级轨道图 |
| 内容 | 29 个新统帅特质、71 个修正、10 个原版效果整块覆盖、2 套事件（行军/战斗 19 个隐藏事件 + 学习链 126 个事件）、8 语言本地化 |
| 同路径覆盖原版文件 | 无（全部是 `cmd_*` 新文件名，靠同名键覆盖） |

## 2. 设计思路

把原版 16 个统帅特质扩成 45 个，每个特质有 0/33/66/100 四级经验轨道（满级额外 +1 军事）。新特质分三类：

1. **纯数值型**（直接写在特质里）：mapper 测绘者（敌方地形优势 -5%、移速 +5%）、respected_leader（伤亡 -5%、优势 +1）、navigator 航海家（免渡河/登陆惩罚、沿海优势 +2）、cautious_planner（防御优势 +2、韧性 +5%、移速 -5%）、zealot 狂信者（按虔诚加武力、异教好感 -20）、patriot 保家者（独立势力主防守方优势 +3）等。
2. **脚本动态型**（靠事件加减修正）：
   - seasoned_rover / resolute_localist：在敌境/本境获得正/负修正，一对互斥特质。
   - relentless_pursuer：每赢一仗叠移速与追击效率。
   - infiltration_specialist / master_ambusher / crafty_commander：按谋略或管理属性缩放（如每点管理 +4% 补给时长）。
   - focus_specialist：进入敌方首都县时加修正。
   - combined_arms：按军中兵种种类数加韧性。
   - 7 个兵种专精（弓兵/散兵/重骑/轻骑/重步/弓骑/枪兵）：数军中该类兵团数，每团加伤害/韧性等。
   - military_savior：援军加入战斗时得 10 天修正；bannerlord：主公开战时给拥有该特质的封臣 120 天修正。
   - knights_specialist：按骑士/荣誉骑士加成，胜仗后荣誉骑士得赞誉。
3. **学习链**：仿原版「名将传授」，每个新特质配 4 个事件（邀请/测试/成功/失败），并改写原版 10 个分配/传授/随机特质的效果，让新特质能出现在教育、流浪者、文化随机、传授中。

**数值强度**：轨道各级累加，满级是基础值的 4 倍。例如 cautious_planner 满级防御优势 +8、韧性 +20%；respected_leader 满级伤亡 -20%、优势 +4；patriot 满级独立主防守方优势 +12；zealot 满级对异教好感 -80。再叠上属性缩放（管理 20 时补给时长 +80% 以上），整体比原版统帅特质强一截。

## 3. 在 1.21 下的问题（按严重程度）

### 3.1 学习链和原版 1.21 结构对不上（会坏）
- 1.21 原版把每个统帅特质各一套的事件合并成 4 个通用事件（1101 邀请 / 1201 测试 / 1301 成功 / 1401 失败），靠 `var:commander_trait_being_taught = flag:X` 分支。
- 本 mod 照 1.18 的写法，在 `learn_commander_trait_offer/test/success/failure` 四个 on_action 里列了 1102–1113、1202–1213、1302–1313、1402–1413 共 44 个**1.21 已不存在的事件**。
- 同名 on_action 的列表是合并的（见原版总览笔记）：原版 `first_valid = { 1101 }` 和 mod 的 `random_events` 会**同时触发**，结果是：一次邀请变成两个事件，加上一批「事件不存在」报错；原版 1101 读到 mod 写的新特质旗标（如 `flag:mapper`）时，标题/正文的 `first_valid` 没有对应分支，会显示空白。

### 3.2 10 个原版效果用 1.18 旧拷贝整块覆盖
`assign_commander_trait_effect`、`commander_trait_leveling_leveling_effect`、`commander_trait_lvling_ai_effect`、`culture_randomize_commander_trait_effect`、`discover_new_commander_trait_to_teach`、`give_random_commander_trait_effect`、`learn_commander_trait_success_effect`、`randomize_commander_trait_to_be_taught_effect`、`select_ct_for_teacher_to_teach_student_effect`、`wanderer_give_random_commander_trait_effect`。
和 1.21 原版对比的相似度只有 0.07–0.74（`select_ct_for_teacher…` 只有 0.07），1.19–1.21 原版对这些效果的改动会全部丢失。

### 3.3 与汉晋春秋直接撞键
- `commander_trait_leveling_leveling_effect`：汉晋在 `00_war_effects.txt` 和 `zzz_embattle_00_war_effects.txt` 里各有一份（后者是只给玩家升级的包装，调用 `_base`）。Commander+ 的新特质**靠这个效果在战后涨经验**。按文件名排序后读的覆盖先读的【推断】，`zzz_embattle` 排在 `cmd_00` 之后，所以两 mod 同开时汉晋的版本生效，**29 个新特质打仗不会涨经验**，永远停在一级。
- `wanderer_give_random_commander_trait_effect`：汉晋保留的是 1.21 原版原样（相似度 1.00），Commander+ 的版本会和它互相覆盖。

### 3.4 脚本错误
- `cmd_plus_trait.0001`（seasoned_rover）：35 级分支加上 `_neg_modifier_1` 之后又把它删了，这一级永远没有负修正；而且门槛写成 35/60，特质轨道是 33/66，两者对不上。0002（resolute_localist）同样的 35/60 门槛。
- `cmd_plus_trait.0004` 和 `0007` 都在 infiltration_specialist 时触发，一个加谋略缩放的 `infiltration_specialist_scaling_new_modifier`，一个加 `intrigue_scaling_new_modifier`（本该给 master_ambusher）。
- `cmd_plus_levies_combat_start`：`on_combat_start` 的根作用域就是战斗，代码却判断 `exists = scope:combat`、再用 `scope:combat_attacker`、`scope:side_commander`，这些作用域都不存在，**这个开战效果整段不会执行**；即使能执行，防守方也会覆盖掉进攻方的 `army_leader`。
- `learn_commander_trait.1901`–`1910`：10 个「三选一选统帅特质」事件，全 mod 没有任何地方触发，是死代码。

### 3.5 性能（未实测）
`on_army_enter_province` 挂了 17 个隐藏事件，**每支军队每进一个省都会把 17 个事件的 trigger 跑一遍**。7 个兵种专精事件在有特质时还要遍历全军兵团。汉晋地图省份密、AI 军队多，这一项值得担心。

### 3.6 本地化
- `cmd_plus_l_simp_chinese.yml` 和事件中文文件内容全是英文，没有汉化。
- 中文主文件开头是**两个 BOM**（`EF BB BF EF BB BF`），文件头 `l_simp_chinese:` 可能读不出来。
- 文件里重新定义了 `trait_logistician_1` 等原版键（原版中文为「熟练的后勤官」）；如果它先于原版生效，原版统帅特质的中文等级名会变成英文【未核实，取决于本地化同名键优先级】。

### 3.7 兼容的部分
- 71 个修正、特质里用的 64 个修正键，在 1.21 原版里都能找到，没有失效键。
- 7 个兵种专精用的单位类型（archers、skirmishers、heavy_cavalry、light_cavalry、heavy_infantry、archer_cavalry、pikemen）汉晋的兵种都有对应 `type`；knights_specialist 用的是骑士，不靠兵种，也能用。

## 4. 结论

- **不能直接和汉晋同开**：学习链在 1.21 下会坏，10 个原版效果被旧版覆盖，最关键的是和汉晋撞了 `commander_trait_leveling_leveling_effect`，新特质涨不了经验。
- **值得借鉴的是特质设计本身**：29 个特质的数值思路、属性缩放修正、兵种专精「数兵团」的做法，在汉末三国题材里很好套（如「善用弓弩」「骑战」「水战/航海」「保境安民」）。

### 若移植（最少代码方案，供拍板）
1. 保留：特质定义、71 个修正、行军/战斗 on_action 钩子与 19 个隐藏事件（顺手修 3.4 的错误、门槛改回 33/66）。
2. 删掉：10 个原版效果整块覆盖、学习链 126 个事件、1901–1910。
3. 学习链改为扩展 1.21 原版结构：只在原版 1101/1201/1301/1401 的 `triggered_desc` 列表、`select_ct_for_teacher…` / `randomize_commander_trait_to_be_taught_effect` 的随机列表里**追加**新特质分支；1.21 原版已经用 `commander_trait_being_taught` 变量 + 旗标，和本 mod 的 `set_ct_flag` 是同一套机制。
4. 涨经验：在汉晋现有的 `commander_trait_leveling_leveling_effect_base`（embattle 版）里追加新特质分支，不另起覆盖。
5. 性能：17 个行军事件合成 1 个，先用一个 OR 判断「统帅有任一新特质」再分支，没有新特质的军队只跑一次判断。
6. 数值：满级 4 倍过强，建议按汉晋平衡方案压低（例如轨道每级只给基础值的一半）。
7. 本地化：中文需全部重写，按原版文本规范。
