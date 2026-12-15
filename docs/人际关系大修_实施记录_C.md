# 人际关系大修 实施记录·包 C（关系波及、世交、传承）2026-12-14

设计稿：`docs/人际关系大修_设计_2026-12-14.md` §4。只做了静态检查，没有进游戏测试，也没有提交。

## 1. 改动文件

| 文件 | 性质 | 内容 |
|---|---|---|
| `common/scripted_relations/hd_gx_relations.txt` | 新建 | 世交关系 `hd_gx_shijiao`（双向，自带好感 +10） |
| `common/opinion_modifiers/hd_gx_opinions.txt` | 新建 | 40 个好感修正（数值见第 2 节） |
| `common/scripted_effects/hd_gx_effects.txt` | 新建 | 共同关系重算、世交、行为牵连、关系传承、开局闸门、一次性补算 |
| `common/on_action/hd_gx_on_actions.txt` | 新建 | 全部用 `on_actions = { }` 追加挂接，没有覆盖任何原版或 mod 已有的 on_action |
| `common/scripted_effects/00_prison_effects.txt` | 改 mod 已有的覆盖文件 | 加了 11 行调用：5 个囚禁效果的每个 imprison 分支（9 处）、`execute_opinion_effect` 与 `family_purge_execute_opinion_effect` 的末尾（2 处）。其余内容一字没动 |
| `common/scripted_effects/00_interaction_effects.txt` | 改 mod 已有的覆盖文件 | `torture_blind_castrate_disfigure_opinion_effect` 末尾加 1 行（拷掠、刺瞎、阉割、毁容共用这个效果）。该文件里没有 obedience/忠顺 引用，包 A、包 B 都不碰它 |
| `common/scripted_effects/00_murder_effects.txt` | **新增原版覆盖** | 原版 1.21.1.1 原样复制，只在 `murder_opinion_effect`、`attempted_murder_opinion_effect` 末尾各加 1 行。原版更新后要重新同步 |
| `localization/simp_chinese/hd_gx_l_simp_chinese.yml` | 新建 | 57 键 |
| `localization/english/zz_tr_hd_gx_l_english.yml` | 新建 | 57 键 |

所有改动行都能用 `hd_gx_` 搜到。

## 2. 好感数值

### 2.1 共同关系（无期限、不衰减，按当前关系重算）

| 修正 | 名称 | 规则 |
|---|---|---|
| `hd_gx_common_friend_opinion` | 共同的朋友 | 每有一个共同朋友 +10，封顶 +30，双向 |
| `hd_gx_common_foe_opinion` | 同仇敌忾 | 每有一个共同仇敌 +10，封顶 +30，双向 |
| `hd_gx_foe_of_friend_opinion` | 与我友人为仇 | 对方是我朋友的仇敌：每人 -10，封顶 -30 |
| `hd_gx_friend_of_foe_opinion` | 与我仇人为友 | 对方是我仇敌的朋友：每人 -10，封顶 -30 |

「朋友」含挚友，「仇敌」含死敌（引擎的关系别名），各算 1 人，不分轻重。

### 2.2 行为牵连（全部 stacking = no、decaying = yes）

档位：**近亲**＝近亲与配偶；**亲友**＝朋友（非挚友）、爱人（非灵魂伴侣），不含近亲与配偶；**至交**＝挚友、灵魂伴侣；**仇敌**＝宿敌、死敌。近亲和亲友用同一个修正。

| 行为 | 受害人 → 对谁 | 近亲 | 亲友 | 至交 | 仇敌 |
|---|---|---|---|---|---|
| 宣战 | 被宣战者 → 宣战者 | -15/5年 | -15/5年 | -25/10年 | +10/5年 |
| 参战 | 敌方主帅 → 参战者 | -10/3年 | -10/3年 | -15/5年 | +5/3年 |
| 下狱 | 被囚者 → 监禁者 | 原版已给 | -15/5年 | -25/5年 | +10/5年 |
| 软禁 | 被囚者 → 监禁者 | 原版已给 | -5/3年 | -10/5年 | +5/3年 |
| 处决 | 死者 → 处决者 | 原版已给 | 原版已给 | -30/15年 | +15/10年 |
| 谋杀（为人所知或败露） | 死者 → 凶手 | 原版已给 | 原版已给 | -30/20年 | +15/10年 |
| 谋杀未遂 | 目标 → 主使 | 原版已给 | -15/10年 | -25/15年 | +5/5年 |
| 拷掠/肉刑 | 受刑者 → 施刑者 | 原版已给 | -10/5年 | -20/10年 | +10/5年 |
| 夺爵 | 失爵者 → 收回者 | -15/5年 | -15/5年 | -25/5年 | +10/5年 |
| 收回封臣 | 失去封臣者 → 收回者 | -10/5年 | -10/5年 | -15/5年 | +5/5年 |
| 封赏 | 受封者 → 封赏者 | +10/5年 | +10/5年 | +15/5年 | -10/5年 |

### 2.3 传承（10 年线性递减）

| 修正 | 名称 | 数值 | 谁对谁 |
|---|---|---|---|
| `hd_gx_inherit_friend_opinion` | 先人旧交 | +30 | 前任的朋友 ↔ 继承人（双向） |
| `hd_gx_inherit_best_friend_opinion` | 先人至交 | +45 | 前任的挚友 ↔ 继承人 |
| `hd_gx_inherit_rival_opinion` | 先人宿怨 | -30 | 前任的宿敌 ↔ 继承人 |
| `hd_gx_inherit_nemesis_opinion` | 先人死仇 | -45 | 前任的死敌 ↔ 继承人 |
| `hd_gx_tuogu_opinion` | 托孤旧臣 | +50 | 前任的亲信 → 继承人 |

世交关系本身 +10（写在关系定义里）。

## 3. 机制说明

### 3.1 共同关系
- 挂在朋友、挚友、宿敌、死敌四种关系的 set/remove/death on_action 上。
- 每次只重算受影响的那些人对：「root × target 的每个朋友/仇敌」和「target × root 的每个朋友/仇敌」；将死时是「target × 死者其余每个朋友/仇敌」。重算时先清掉这对人之间的四个修正，再按引擎里当前的关系数人头写回。
- 不存朋友名单变量。SRE 靠 `esr_friends_list` 等变量列表判断「由友转仇」，这里改为每次直接重算，所以挚友升级（原版不触发 friend 的 remove）、反目（引擎经 opposites 静默移除旧关系）都能算对。

### 3.2 世交
- 结成朋友或挚友时，双方各自的近亲（`every_close_family_member`）与对方结为世交。跳过以下几种人：已是世交的、本就是对方近亲的、已是对方朋友的、是对方宿敌的。
- 新生儿与父母双方的朋友结为世交；有地者死后，主要继承人承接其世交。跨代延续就靠这两条。
- 世交只从朋友的近亲生成，不会从世交再向外推。朋友关系解除、朋友去世，世交都保留；两人反目为宿敌或死敌时，世交解除。

### 3.3 传承（on_death，限有地者）
- 主要继承人须是前任的近亲、配偶或同家族成员，且不是前任的仇敌，才承接朋友和仇怨，与 IR「亲近才继承」的思路相同。托孤旧臣不受这条限制。
- 朋友（挚友降为朋友）：继承人年满 12 岁且 `can_set_relation_friend_trigger` 成立时结为朋友；不论结成与否，双方都得递减好感。
- 仇敌（死敌降为宿敌）：继承人宽宏（forgiving）就整段跳过。`can_set_relation_rival_trigger` 成立时结为宿敌，原版这条要求双方成年。与继承人有朋友、爱人、亲信关系的仇敌跳过。
- 前任的亲信（前任持有 `hd_qx_qinxin` 的对象）对继承人得「托孤旧臣」，不自动成为新主的亲信。亲信关系由包 A 定义，本包只引用。

### 3.4 开局闸门 `hd_gx_live`
- 行为牵连全部要先判 `has_global_variable = hd_gx_live`；共同关系和世交不受闸门限制。
- 新开局的流程：`on_game_start` 设 `hd_gx_boot_pending`；出大厅后由一名玩家（没有玩家时由一名独立统治者）在 30 天后触发 `hd_gx_boot_finish`，打开闸门。
- 打开时对全体在世人物做一次补算：已有的朋友关系补世交，已有的朋友/仇敌补共同关系。这是唯一的一次全人口遍历，之后不再扫。
- 旧存档没有经过 `on_game_start`：下一个 1 月 1 日的 `yearly_global_pulse` 发现两个变量都不存在，就直接打开并补算。
- 负责触发的人物如果在 30 天内死去，`boot_finish` 就不会跑。这时 pending 计数到第二次年度脉冲时兜底打开。
- 全局变量都不带 days。

## 4. 自定事项（设计稿没规定、由我定的）

1. **全部数值**（第 2 节），参考了 SRE 的量级。与 SRE 的差别：
   - SRE 多数修正可以叠加并设上限，这里一律不叠加，同一事由再次发生只刷新时长。
   - 共同关系四条按人数换算后封顶 ±30。
2. 共同关系里挚友与普通朋友各算 1 人，不加权。
3. 牵连分四档，只补原版没给的部分（逐个对照了原版的 `execute_opinion_effect`、`murder_opinion_effect`、`attempted_murder_opinion_effect`、囚禁的亲族好感、`torture_blind_castrate_disfigure_opinion_effect`）。
4. 下狱与软禁按囚禁当时选的牢房类型区分。
5. 封给自己近亲的头衔不牵连，视为家事。夺爵、封赏只算县级及以上的头衔。
6. 世交好感 +10。世交只取近亲，不含配偶。
7. 继承人年满 12 岁才承接朋友关系，未满 12 岁只得好感。
8. 托孤旧臣 +50，10 年递减。
9. 闸门延迟 30 天。头 30 天里玩家亲手做的囚禁、处决等也不会牵连亲友。
10. **传承的亲近门槛**（比设计稿「主要继承人承接」收窄）：继承人须是前任的近亲、配偶或同家族成员，且不是前任的仇敌，才承接朋友、仇怨和世交（仿 IR）。郡国制、任命继承下继承人若与前任无亲，只有「托孤旧臣」一项生效。
11. **夺爵/收回封臣/封赏的归属护栏**：mod 有大量 `create_title_and_vassal_change type = granted/revoked` 的脚本转移（各剧本 `*_history_effects`、`*_startup_effects`、`WJ_real_fief_effects`、`WJ_fief_power_succession_effects`、`zz_hdn_*` 史实节点等 40 余个文件），其 previous_holder/new_holder 不一定是「做这件事的人」。所以加了条件：封赏要求受封者此时的主君是封赏者；夺爵要求失爵者此时的主君是收回者；收回封臣要求收回者是原主君的主君。
12. 新增原版覆盖 `00_murder_effects.txt`。理由：原版有 128 处调用谋杀效果，只改调用点会漏；从 `on_death` 的 killer 推断谋杀又会泄露秘密谋杀（未败露的谋杀也写了 killer）。

## 5. 与 SRE / IR 的取舍差异

| 项 | SRE / IR 的做法 | 本包 |
|---|---|---|
| 共同关系 | 加减可叠加的修正，用变量列表记录谁是朋友，以判断由友转仇（影子状态） | 每次按当前关系重算，不存任何列表 |
| 世交 | 一家中至少 3 人是朋友才成立，用 `family_friend_list` 变量记录，解除时「先全删再加回」（作者自述低效） | 朋友的近亲直接成立，状态只在关系本身 |
| 社交声望特质、经验轨道 | 有 | 不取（设计定案） |
| 受侵略威胁 threat、联盟故事 | 有 | 不取（设计定案） |
| 囚禁 | 整份旧版原版 prison effects 替换 | 只在 mod 现有文件里插调用行 |
| 夺爵、收回封臣、谋杀 | 定义了修正，但 SRE 代码里没有挂接（只有本地化） | 夺爵、收回封臣、封赏挂 title on_action 的 transfer_type；谋杀挂原版效果 |
| 牵连遍历 | 嵌套遍历家族、远亲、名单 | 只遍历受害人的直接关系（近亲、配偶、朋友、爱人、仇敌各一层），不含远亲 |
| IR 传承 | 普通朋友只设「潜在朋友」，挚友有规则时才设朋友；有游戏规则开关 | 按设计：朋友、挚友都承接为朋友，宿敌、死敌都承接为宿敌；不设游戏规则 |
| IR 好感 | 双方各一个修正，朋友 ±30、挚友 ±60 | 双方同一个修正，±30 / ±45 |
| 亲信 | 无 | 托孤旧臣 |

## 6. 需要后续处理或合并的点

- **`00_prison_effects.txt` 与原版 1.21.1.1 有约 330 行差异，没有同步。** 按任务要求只插调用行。差异里多数是 mod 有意为之：
  - `hd_dc_protection` 挂钩；
  - 若干原版效果搬到了 `zz_hd_restored_vanilla_effects.txt` / `WJ_121_native_helpers.txt`，整份同步会造成重复定义；
  - `add_clan_unity_interaction_effect`；
  - 删掉了神圣罗马帝国的暴政加成。

  以下 5 处原是旧副本残留，12-14 经 boki 批准逐处对照原版 1.21.1.1 处理：
  1. **已修**：`imprison_remove_ward_guardian_effect` 的临时作用域按原版改名为 `ward_guardian_imprisoner`（两行），不再覆盖调用方的 `scope:imprisoner`。效果里没有其他地方引用旧名，本地化也不引用。
  2. **已修**：`ransom_interaction_effect` 末尾释放前按原版先判 `is_imprisoned = yes`。
  3. **已修**：`ransom_interaction_effect` 按原版恢复商人赎金调用（监禁者有 `government_is_merchant` 政体标记和 `prison_feudal_complex_perk` 技能时调用 `merchant_extracted_leverage_ransom_effect`）。核对结果：
     - 效果定义在 `common/scripted_effects/WJ_121_native_helpers.txt`；
     - 它用到的 `merchant_extracted_leverage_*_value` 在原版 `script_values/gdp_merchant_values.txt`，mod 没有覆盖这个文件；
     - 政体标记在 mod 的 `00_government_types.txt`；
     - 技能在原版 `00_intrigue_3_intimidation_tree_perks.txt`，mod 也没有覆盖。
  4. **未改**：人祭判定。原版这份文件里 8 处判 `human_sacrifice_active`，6 处写 `rite = { rite_has_parameter … }` 或 `rite_has_parameter`，只有处决虔诚那 2 处写 `faith = { has_doctrine_parameter … }`。mod 把这 2 处也改成了 rite 写法。1.21 起教义挂在礼仪上（`human_sacrifice_active` 是 tenet 参数），mod 的写法与原版同文件的多数写法一致，更像是 mod 的有意适配，而不是旧副本残留。改回原版的 faith 写法可能让人祭信仰处决时误扣虔诚（未实测），所以保留。
  5. **已修**：处决「生吞」分支按原版恢复成就检查 `ep5_12_would_you_like_fries_with_that_check_effect`。核对结果：
     - 定义在 mod 的 `00_achievement_effects.txt`；
     - 依赖的 `gdp_is_patrician_trigger` 在 `gdp_republic_triggers.txt`；
     - `add_achievement_global_variable_effect` 在 `00_achievement_effects.txt`；
     - `heritage_central_germanic` 在 mod 的 `culture/pillars/00_heritage.txt`。

  修完后与原版差 317 行（原约 330 行），剩下的都是 mod 有意的差异和包 C 的 11 行调用。括号配平。注意：这份文件行尾混用 CRLF 与 LF，编辑时保持了原样。
- **中途改变囚禁类型（下狱↔软禁）没有牵连。** 这一步在 `common/character_interactions/00_prison_interactions.txt` 的互动里直接写 `change_prison_type`，本包不能改互动文件。要补的话，由负责互动文件的一方在那里加一行 `hd_gx_imprison_ripple_effect = { VICTIM = … ACTOR = … TYPE = dungeon/arrest }`。
- 不走五个囚禁效果、直接写 `imprison = { }` 的地方都不牵连。主要有：战争理由结算（`00_peasant_war_new`、`00_religious_war`、`07_ep3_wars`、`10_tgp_faction_wars`、`zgrc_cb_types`、`zz_hd_uprising_wars`）；互动（`06_ep3_interactions`、`10_tgp_interactions`、`WJ_baiguan_card_interactions`、`WJ_huangdi_zhaoshu_interactions`、`WJ_tingyi_interactions`）；mod 系统（`WJ_ty_justice_*`、`hd_dc_kit_*`、`hd_warlord_effects`、`hd_fb_on_actions`、`zz_hd_lz_on_actions`、`zz_hd_yiguan_on_actions`、`zz_hdn_*` 史实节点）；以及傀儡行动、`tgp_actions`。要覆盖的话，在相应位置加一行 `hd_gx_imprison_ripple_effect`；或者改挂 `on_imprison`，但那样会和五个囚禁效果重复，要去重。原版没有「改变囚禁类型」的 on_action（查过 `prison_on_actions.txt`、`_on_actions.info`）。
- 战场俘虏（`prisoner_of_war_capture_effect`）有意不挂：俘虏成批产生，会刷屏式加好感。
- 夺爵时被收回头衔下的封臣会跟着转走，会同时触发「夺爵」和「收回封臣」两种牵连，两个修正并存。引擎层面区分不了，没有处理。

## 7. 未能静态验证的点（需要进游戏看）

1. 关系别名：我按 `relation_aliases` 推断 `every_relation = { type = friend }`、`has_relation_friend` 也覆盖挚友，`type = rival` 也覆盖死敌（原版 `can_set_relation_friend_trigger` 只查 `has_relation_rival` 来排除死敌，可作旁证）。如果别名不作用于这些写法，挚友和死敌就不会进入共同关系的计数。
2. on_set 时对应关系是否已经补上：我从「必定已设」的一侧计数，绕开了这个问题，但没有实测。
3. 将死时的顺序：`on_death_relation_*` 和 `on_death` 谁先跑不确定。传承时新结的朋友触发重算，可能把将死的前任算成共同朋友，多出一份 +10，直到下次这对人有关系变动才更正。
4. 剧本历史里写定的关系是否触发 `on_set_relation_*`：不确定，所以闸门打开时补算一次。两边都跑也没关系，重算是幂等的。
5. `on_vassal_change` 是否真的提供 `scope:transfer_type`：文件头注释说提供，原版没有实际用例。
6. 郡国制、任命继承下 `primary_heir` 是否存在：可能没有，那样这些政体下就不发生传承。
7. 补算的性能：闸门打开那一刻 `every_living_character` 遍历一次，每人做 关系数³ 量级的重算。人物上万时会不会卡一下，没有实测。
8. `add_opinion` 的 `opinion = scope:值` 能否用负值覆盖修正的缺省值：原版 `00_diarch_interactions` 有 `opinion = scope:opinion_gain` 的先例，但没见过负值的用例。
9. 牵连在互动提示里的显示：在囚禁、处决、拷掠互动的悬浮框里，会以「某某的所有朋友：对你的好感…」逐组列出。列表标题键是 `hd_gx_list_*`，实际排版没有看过。
10. `random_player` / `random_independent_ruler` 在 `on_game_start_after_lobby`（没有 root）里能否正常执行，以及 `trigger_event = { on_action = … days = 30 }` 能否按时触发：原版有同类写法，但没有实测。
11. 谋杀败露往往在死者死后很久。那时引擎可能已清掉死者的关系，谋杀牵连的「至交/仇敌」两档就会遍历不到人。原版自己的朋友、爱人分支也有同样问题。
12. 归属护栏里的 `liege`：失去全部头衔的失爵者此时 `liege` 是否仍指向收回者（作为廷臣），没有把握。如果不是，全失的夺爵就不会牵连。
13. 包 A 的 `hd_qx_qinxin` / `hd_qx_zhu` 已经在 `common/scripted_relations/hd_qx_relations.txt` 定义，引用应能解析。如果包 A 改了键名，本包的传承一节会报错。

## 8. 自查

- 7 个改动的脚本文件括号配平。
- `tools/hd_loc_hash/check_loc_hash.py` 全量 9 种语言，冲突 0。
- 40 个好感修正都有定义，中英文名都齐全；每个修正都被引用，没有多余定义。
- 关系原因键都配了 `_corresponding` 版本。
- 文本风格脚本：ERROR 0、WARN 0。4 条 INFO 是关系原因句末的句号，原版的关系原因也加句号，所以保留。
