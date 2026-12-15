# 人际关系大修 实施记录·包 A（2026-12-14）

范围：设计稿 `docs/人际关系大修_设计_2026-12-14.md` §2——亲信核心、关掉汉地忠顺、把忠顺引用改指亲信。
状态：**未进游戏测试，未提交**。只做了静态核对（括号配平、本地化哈希、文本排版脚本、键定义对照）。

## 1. 改动文件

### 新建（均 UTF-8 带 BOM）

| 文件 | 内容 |
|---|---|
| `common/scripted_relations/hd_qx_relations.txt` | `hd_qx_qinxin`（主持有，好感 25，`title_grant_target = yes`）、`hd_qx_zhu`（亲信持有，好感 50，带任用加成 modifier）；互为 corresponding；都挂 `secret = secret_hd_qx`；opposites = 仇敌、死敌 |
| `common/secret_types/hd_qx_secret_types.txt` | `secret_hd_qx`（类别借用原版 `civil` 图标） |
| `common/scripted_triggers/hd_qx_triggers.txt` | `hd_qx_is_qinxin_of_trigger`、`hd_qx_loyal_to_trigger`（固定键名）；秘密有效/可耻判定；候选人判定；自然养成判定；近亲判定 |
| `common/scripted_effects/hd_qx_effects.txt` | `hd_qx_form_effect`（结成 + 双方各加一份秘密）、`hd_qx_xinhan_effect`（其余亲信心寒）、`hd_qx_betrayal_effect`（决裂） |
| `common/on_action/hd_qx_on_actions.txt` | 挂 `yearly_playable_pulse`、`on_death`、`on_imprison`、`on_title_lost`（都用 `on_actions = { }` 追加；夺爵按 `scope:transfer_type = flag:revoked` 判） |
| `common/opinion_modifiers/hd_qx_opinions.txt` | 6 个好感修正 |
| `common/modifiers/hd_qx_modifiers.txt` | `hd_qx_fuchou_modifier`、`hd_qx_guiyin_modifier` |
| `common/character_interactions/hd_qx_interactions.txt` | 「引为亲信」 `hd_qx_yinwei_qinxin_interaction` |
| `events/hd_qx_events.txt` | `hd_qx.0001` 自然养成（玩家为主）、`hd_qx.0101` 主死、`hd_qx.0201` 主被囚 |
| `localization/simp_chinese/hd_qx_l_simp_chinese.yml` | 中文 |
| `localization/english/zz_tr_hd_qx_l_english.yml` | 英文（按 zz_tr_ 约定） |

### 修改

| 文件 | 改动 |
|---|---|
| `common/governments/00_government_types.txt` | 封建、共和、氏族、部落、wanua、行政、郡国（celestial）、曼陀罗、科举（meritocratic）9 个政体的 `obedience = yes` 注释掉；游牧、草原行政保留；首行说明更新 |
| `common/script_values/hd_fb_court_values.txt` | 1 处改调统一触发器 |
| `common/script_values/hd_party_values.txt` | 5 处改调统一触发器 |
| `common/scripted_triggers/hd_yz_triggers.txt` | `hd_yz_loyal_to_trigger` 内 1 处 + 注释 |
| `common/scripted_triggers/hd_collapse_crisis_triggers.txt` | 1 处 + 注释；`hd_collapse_warlord_member_trigger` 加「不是直属领主的亲信」（军阀派系不走原版 blocker） |
| `common/scripted_triggers/hd_warlord_triggers.txt` | 1 处 + 注释 |
| `common/scripted_triggers/zz_hd_han_breakup_triggers.txt` | 1 处 |
| `common/decisions/hd_warlord_decisions.txt` | 1 处 |
| `common/character_interactions/hd_dc_kit_independence_interactions.txt` | 1 处 + 2 处注释 |
| `common/character_interactions/00_character_interactions.txt` | `offer_vassalization_interaction` 的 OBEDIENCE 加分改调统一触发器，理由换 `hd_qx_loyal_interaction_reason` |
| `common/scripted_modifiers/zgrc_marriage_scripted_modifiers.txt` | `marriage_ai_accept_modifier` 的 +100 忠顺加分改调统一触发器，理由换 `hd_qx_loyal_ai_reason` |
| `common/activities/activity_types/coronation.txt` | 1 处 |
| `events/activities/coronation_activity/coronation_events_6.txt` | `coronation_events_6150_vassal_trigger` 1 处 |
| `events/scheme_events/murder_scheme/murder_scheme_maintenance_events.txt` | 1 处 |
| `common/decisions/dlc_decisions/ep_3/06_ep3_laamp_decisions.txt` | 「成为冒险者」AI 置 0 条件里加「忠于直属领主（统一触发器）」，原 `is_obedient = yes` 保留 |
| `common/scripted_modifiers/00_faction_modifiers.txt` | `common_create_faction_blockers`、`common_join_faction_blockers` 各加一条：亲信对其主 -1000 |
| `common/scripted_modifiers/hd_dc_kit_sta_scripted_modifiers.txt` | 策反成功率修正加 -1000（目标是其直属领主或最高领主的亲信）；策反 AI 意愿置 0（同条件） |
| `common/schemes/scheme_types/hd_fb_plot_schemes.txt` | 挖墙脚成功率加 -1000（目标是其集团盟主的亲信） |
| `common/character_interactions/zzzz_WJ_district_acceptance_00_alliance.txt` | 召唤盟友接受度：被召者是号召者的亲信 +1000 |
| `common/character_interactions/00_scheme_interactions.txt` | 谋杀、绑架的 `is_shown` 加：发起者不是对方的亲信 |
| `common/character_interactions/00_perk_interactions.txt` | 篡位（claim_throne）的 `is_shown` 同上 |
| `localization/simp_chinese/hd_fb_court_l_simp_chinese.yml`、`localization/english/zz_tr_hd_fb_court_l_english.yml` | `hd_fb_court_lc_obedient_desc`「盟主顺从君主」→「盟主忠于君主」（英文同改） |

没碰：`00_prison_effects.txt`、各互动的 `use_diplomatic_range`、`hd_gx_*`、`zz_hd_ecp_*`。没有新增头衔。

## 2. 忠顺引用逐处处理

判断原则（设计稿 §2）：汉晋自有系统一律改；原版通用语义的改；游牧/朝贡专属语义、引擎字段、注释不动。
「被遮蔽」= 同库后加载的文件有同名定义，前面那份不生效。

### 改为 `hd_qx_loyal_to_trigger`

| 文件 | 处数 | 说明 |
|---|---|---|
| hd_fb_court_values | 1 | 朝堂集团盟主对君主 |
| hd_party_values | 5 | 五党领袖对朝廷 |
| hd_yz_triggers | 1 | 远征将对宗主 |
| hd_collapse_crisis_triggers | 1 | 崩溃危机：不忠于上级才可能作乱 |
| hd_warlord_triggers | 1 | 强力封臣支持自请军阀者 |
| zz_hd_han_breakup_triggers | 1 | 汉分裂：挡独立 |
| hd_warlord_decisions | 1 | AI 自请军阀置 0 |
| hd_dc_kit_independence_interactions | 1 | AI 要求独立置 0 |
| 00_character_interactions（offer_vassalization） | 1 | 通用：下属接受臣属 |
| zgrc_marriage_scripted_modifiers | 1 | 通用：联姻接受度 +100 |
| coronation.txt | 1 | 通用：宾客与主人关系好 |
| coronation_events_6 | 1 | 通用：挑「不忠的封臣」 |
| murder_scheme_maintenance_events | 1 | 通用：同谋权重 |
| 06_ep3_laamp_decisions | 1（加） | 通用：忠于领主者不弃地当冒险者 |

### 不改

| 文件 | 处数 | 理由 |
|---|---|---|
| `00_marriage_scripted_modifiers.txt` | 6 | 被 `zgrc_marriage_scripted_modifiers.txt` 同名 `marriage_ai_accept_modifier` 遮蔽；生效的一份已改 |
| `zgrc_marriage_scripted_modifiers.txt` 其余 5 处 | 5 | `AI_FILTHY_HORSE_LORD_REASON` 两条，主语是游牧君主，游牧语义 |
| `00_faction_modifiers.txt`、`WJ_mufu_faction_modifiers.txt` | 各 7 | `MPO_OBEDIENT_NOMAD` / `MPO_NON_OBEDIENT_NOMAD`，限定派系目标为游牧；且 `common_faction_modifiers` 生效的是 WJ_mufu 那份 |
| `zzzz_WJ_district_acceptance_00_alliance.txt` | 7 | 宗主/朝贡国的忠顺与契约旗标，游牧朝贡语义 |
| `zzzz_WJ_district_acceptance_00_tributary_interactions.txt` | 2 | 朝贡国对宗主忠顺 |
| `00_tributary_interactions.txt` | 24 | 朝贡互动的忠顺（游牧宗主语义），部分已被 zzzz_WJ / zz_dm 同名互动遮蔽。见 §5 拿不准第 1 条 |
| `zz_dm_obedience_tributary_interactions.txt`、`zz_dm_obedience_semantic_triggers.txt`、`zz_dm_obedience_mpo_wars.txt`、`dm_obedience_values.txt` | 5/4/3/21 | 大明春秋移植的「忠顺普及」配套，本身已用显式游牧政体门槛，按任务书不动 |
| `09_mpo_*`、`mpo_*`、`mpo_on_actions_2`、`09_dlc_mpo_scripted_effects`、`09_mpo_greatest_of_khans_triggers`、`events/dlc/mpo/*` | 多处 | 纯游牧 |
| `zz_hd_obedience_values.txt` | 123 | 引擎读的 `obedience_value`，游牧仍用 |
| `00_tributarize.txt` | 1 | 朝贡国反宗主：忠顺于宗主者不能开战，游牧语义 |
| `tgp_tribute_mission_events.txt` | 2 | 朝贡使团，朝贡国对宗主 |
| `feast_tsagaan_sar_events.txt` | 1 | 白月节，游牧 |
| `hunt.txt`、`zz_hd_hanfl_yuanhui.txt` | 2/1 | `impose_obedience_intent` 意图键；原版该意图 `is_shown` 限游牧，汉地自然不出现 |
| `00_mandates.txt` | 2 | 摄政任务 `promote_obedience`，可选性由引擎/摄政类型决定，不属于判定引用 |
| `00_legitimacy.txt` | 6 | 正统性档位的 `*_obedience_acceptance` 引擎旗标 |
| `00_succession_triggers.txt` | 1 | `NOT = { government_allows = obedience }`（挡汗国用科举摄政继承）；且被 zz_dm 同名触发器遮蔽。关掉汉地忠顺后此条恢复原版本意 |
| `00_traits.txt`、`00_rules.txt` | 1/2 | 游牧旗标、注释 |
| `00_prison_effects.txt` | 5 | 按规矩不碰；内容是游牧「送首级」分支 |
| `pam_interactions.txt` | 1 | 对立教宗的「服从」，与忠顺无关 |
| `zz_hd_c2_kanghun_*`、`hd_peace_special_objective_effects`、`zz_hd_historical_revolt_effects`、`culture_tradition_events`、`hd_yz_values` | 注释/命名 | 只是英文单词或注释 |
| `00_government_types.txt` | — | 本包改动对象 |
| gui（GUI_portraits、lists、interaction_templates、window_my_realm、hd_fb_blocs_tab） | 多处 | 都以 `Character.UsesObedience` 或排序方式为门槛，汉地政体关掉后自然不显示；`hd_fb_blocs_tab` 只是借用图标。未改 |

## 3. 设计细节与自定事项

1. **统一触发器** `hd_qx_loyal_to_trigger = { TARGET }`：`has_relation_hd_qx_zhu = TARGET`，或 `government_allows = obedience` 且 `is_obedient_to = TARGET`。不在内部判 `exists`，调用方保证 TARGET 存在（已有调用点原本就如此写）。
2. **秘密**：两条关系都挂 `secret_hd_qx`，结成时双方各加一份（照原版 debug 互动的 lover_secret 写法，先判是否已有）。只有当亲信现任直属领主不是其主时，该领主视之为可耻（可借以取牵制），不算罪行。秘密被公开时，该领主对亲信 -20（10 年衰减）。
3. **任用加成**：不写任职检测脚本，改为 `hd_qx_zhu` 关系自带亲信五项能力各 +1、武力 +2（一人只认一个主，不叠加），亲信任内阁/将领/官属时主自然受益。AI 分封偏好亲信交给关系的 `title_grant_target = yes`。**AI 任命内阁偏好亲信没有做**（内阁 AI 挑人在引擎里，无脚本挂点）。
4. **自然养成**：`yearly_playable_pulse`，玩家或郡级（duchy）以上统治者；每年先掷 20% 再扫名单。候选人须是 AI、成年、未被囚、尚无主、非仇敌/死敌、无「不忠」特质，对主好感至少 60、主对其至少 30，并且任内阁、任骑士、是其封臣/官属或已是朋友之一。命中权重：忠诚 +2、诚实/公正 +1、朋友 +2、挚友 +4，野心/欺诈 ×0.5。原版没有「在朝年限」可读，年限靠低命中率体现（满足条件后期望约 5 年），没有建入朝日期变量。玩家不会作为候选人被自动选中；AI 主改用「引为亲信」互动向玩家封臣提出，由玩家决定接受与否。
5. **「引为亲信」**：仅对自己的廷臣或封臣；对方好感至少 50，且（朋友/挚友/内阁/骑士/好感至少 80/主握有牵制）之一；用牵制则必须接受。AI 接受度：基础 -25，好感 ×0.5，忠诚 +30，朋友 +30，挚友 +60，野心/傲慢 -30。冷却 5 年。AI 只对玩家封臣发起（每 60 个月评估，对 AI 下属置 0）；AI 之间走自然养成。
6. **绝不反叛**：派系建立/加入 -1000（原版与 tgp 派系都走这两个 blocker）；汉晋独立互动、汉分裂独立、自请军阀、崩溃危机作乱都已因引用替换而挡住；策反三计谋与挖墙脚成功率 -1000（被各计谋的 `minimum_success = 5` 截在 5%），AI 不对亲信发起策反；亲信不能对主发起谋杀、绑架、篡位（`is_shown` 隐藏）；召唤盟友 +1000。
7. **秘密不说破**：策反、挖墙脚的成功率说明一律写「对方心志坚定」，不点明亲信。召盟和联姻、臣属的接受度理由只有发起者（即主）看得到，直接写「是你的亲信 / 忠于」。
8. **主死**（`on_death`）：主生前的首要继承人存为 `scope:hd_qx_heir`。每名在世亲信 3~7 天后出 `hd_qx.0101`。有凶手时，亲信对凶手 -80（50 年，20 年后开始衰减）并结为仇敌。选项：誓报此仇（有在世凶手；十年修正：军事 +2、武力 +4、敌对计谋阶段 -10 天）、殉节（自尽，家族威望 +150；AI 只在忠诚/狂信/诚实且无地时以极小权重选，玩家可选）、归隐（无地者；离开宫廷进人才池，十年修正：学识 +2、压力消减 +20%）、转事少主（继承人在世；对其 +30，十年衰减）、节哀（保底）。
9. **主被囚**（`on_imprison`，监禁者非亲信本人）：亲信对监禁者 -40（十年），事件 `hd_qx.0201` 可选结为仇敌或隐忍。
10. **破裂**：主监禁亲信（`on_imprison`）、主收回亲信的郡县以上头衔（`on_title_lost`，引擎给的 `scope:transfer_type = flag:revoked`）、主杀亲信的近亲（父母子女兄弟姐妹配偶，`on_death` 的 `scope:killer`）→ 解除关系（秘密随之失效）、亲信 -60（30 年，10 年后开始衰减）并结为仇敌、其余亲信各 -25（10 年衰减，可叠加，下限 -75）、双方收到消息。主亲手处死亲信时只给其余亲信心寒。
11. 关系显示名：主看亲信为「亲信」，亲信看主为「恩主」（不用「主公」，避免与客将系统 `hd_adv_zhugong` 同名）。
12. 亲信「绝不背叛」只对 AI 生效；玩家亲信只被挡住谋杀、绑架、篡位三个互动，派系与其他敌对行为不硬挡。

## 4. 数值汇总

| 项 | 值 |
|---|---|
| 关系好感 | 亲信→主 +50，主→亲信 +25 |
| 任用加成（亲信身上） | 五项能力各 +1，武力 +2 |
| 自然养成 | 每年 20%；好感门槛 60/30 |
| 互动门槛 | 好感 50；或 80 |
| 背弃 | -60（30 年）+ 仇敌；心寒 -25（10 年，叠加至 -75） |
| 杀主 / 囚主 | -80（50 年）+ 仇敌 / -40（10 年） |
| 派系、策反、挖墙脚、召盟 | -1000 / -1000 / -1000 / +1000 |

## 5. 拿不准与未验证

1. **朝贡体系里靠忠顺约束汉地朝贡国的几道门会一起打开**（按设计属游牧语义，均未改，需 boki 定）：
   - 停止纳贡：`00_tributary_interactions.txt` 约 1466 行 `is_obedient = no` 是硬性门槛，汉地朝贡国以后恒通过，会更容易脱离，并与 12-08「不接壤朝贡国脱离 ×2」叠加；
   - `00_tributarize.txt` 反宗主 CB 的 `NOT = { obedience_target ?= suzerain }` 对汉地朝贡国不再拦；
   - 召唤盟友里「忠顺者不打宗主」的 -1000 拒绝对汉地朝贡国失效。
2. `is_obedient_to` 在汉地政体下「恒假且不报错」是按原版在冒险者/商人主君、普通封臣身上直接调用推断的，未进游戏确认。统一触发器另加了 `government_allows = obedience` 门槛。
3. 关掉忠顺后，原依赖「忠顺普及」的大明春秋移植内容（dm_ 系列、改过的 09_mpo 互动）在汉地是否全都按游牧门槛自然隐藏，只抽查了 `mpo_negotiate_obedience_interaction`（`is_shown` 有 `government_allows = obedience`，已隐藏）。
4. **夺爵判定**：用 `on_title_lost` 的 `scope:transfer_type = flag:revoked`（原版 title_on_actions.txt 文件头写明该文件的 on_action 都提供此作用域；mod 整份覆盖了该文件，但作用域由引擎给，按理不受影响）。任期轮换、交还等不算。是否所有收回途径（含郡国制下的收回官职）都标为 revoked 未实测。
5. 秘密是否需要手动 `add_secret`：原版 feast 事件在设情人后手动加秘密，也有只设关系不加的写法；这里手动加且先判重。若引擎会自动生成，可能出现一方两份——已判重，问题应不大，需进游戏看。
6. `on_death` 触发时死者 `is_alive` 是否仍为真未确认；心寒效果已排除 root，不对死者加好感。
7. `trigger_event` 从 on_action 的 effect 里发出，具名作用域（hd_qx_zhu、hd_qx_killer、hd_qx_heir、hd_qx_jailer）按原版惯例会带进事件，未实测。
8. 关系 `modifier` 会显示在亲信的修正列表里，外人查看亲信时可能由此猜到「有主」（是否显示关系来源未确认）。
9. 「另有所属」的失败提示会让发起者得知对方已是别人的亲信（只说「另有所属」，不说是谁）。
10. **站队只做到替换引用为止**：廷议（WJ_tingyi）与立储（hd_lc）原本没有忠顺引用，替换带不进去。廷议态度有分项明细，加亲信分项会把秘密显示给玩家，且不属于本包文件，没有加；立储拥立者权重同样没加。需要的话后续单独定。
11. 原版 06_ep3 的诽谤、废黜、破坏正统等敌对计谋互动未被本 mod 覆盖，没有对亲信加挡（只挡了 mod 已覆盖的谋杀、绑架、篡位）。fabricate_hook 不算敌对，未挡。
12. 自然养成扫描面：郡级以上统治者每年 20% 机会遍历其全部廷臣与直属封臣，大帝国一次遍历较多，未测性能。
13. **原来「赋予忠顺」的好感修正失去忠顺作用**：`loyal_servant`（00_vassal_interactions、监禁互动、00_event_war）、加冕事件 6150 选项 a 的 `obedience_opinion` 带 `obedient = yes`，汉地政体下只剩好感数值，不再让人忠顺，也不会转成亲信。朝堂「责其效忠」互动（hd_fb_court_demand_loyalty_interaction）查过，不依赖这类修正。未改。
14. **与包 C 重叠**：`hd_qx.0101` 选项 d「先主遗志」对继承人 +30（十年），包 C 计划给前任亲信对继承人「托孤旧臣」高好感，两者会叠加。
15. 离间（hd_fb_plot_lijian）的对象是别家集团盟主本人、破坏其集团凝聚力，与「对主忠诚」无关，未加挡。游牧派系（00_nomadic_faction）不走原版 blocker，也未加挡（游牧语义）。
16. 文本只跑了排版脚本（0 告警），未进游戏看显示；关系理由键 `*_corresponding` 是否被引擎读取按客将系统先例推断。

---

# 第二期：亲信 AI 行为（设计稿 §4.5，2026-12-14）

状态：**未进游戏测试，未提交**。静态核对：新增/改动文件括号配平；check_loc_hash 冲突 0；文本排版脚本 0 告警；键齐全；`tools/hd_gx_range/gen_hd_gx_range.py --check` 结果 `files_changed=0 problems=0`（生成器状态一致）。

## 二.1 改动文件

| 文件 | 内容 |
|---|---|
| 新 `common/scripted_triggers/hd_qx_ai_triggers.txt` | 总闸 `hd_qx_ai_live_trigger`（= 包 C 的 `hd_gx_live`）、亲信可行动、恩主有宫廷/营地、三种情形判定、「心有所属」 |
| 新 `common/scripted_effects/hd_qx_ai_effects.txt` | 恩主侧总检查 `hd_qx_ai_zhu_check_effect`、亲信侧分流 `hd_qx_ai_act_effect`、归主/弃官/带地归附三效果、来投通知、开战出任骑士 |
| 新 `common/on_action/hd_qx_ai_on_actions.txt` | 挂 `on_title_gain`、`on_title_lost`、`on_vassal_change`、`on_war_started`、`yearly_playable_pulse` |
| `common/on_action/hd_qx_on_actions.txt` | 第一期「夺爵破裂」补两道护栏：`hd_gx_live` 已开、失爵者此时主君就是收回者（同包 C；剧本回放大量用 `type = revoked`） |
| `common/opinion_modifiers/hd_qx_opinions.txt` | 加 `hd_qx_qiliege_opinion`（弃我而去 -30，10 年衰减）、`hd_qx_shuzhu_opinion`（赎命之恩 +40，20 年衰减） |
| `events/hd_qx_events.txt` | 0201 加选项 c「倾家赎主」；新 0301 密告、0302 规劝、0401 投奔恩主 |
| `common/character_interactions/zzzz_WJ_district_acceptance_00_courtier_and_guest_interactions.txt` | `invite_to_court_interaction`（生效的那份）接受度：心有所属 -1000；恩主相召 +1000。只加了自己的行，没动带 `# hd_gx_range` 的行 |
| `common/scripted_modifiers/zgrc_marriage_scripted_modifiers.txt` | 联姻接受度：亲信对恩主所在国以外之人 -100（心有所属） |
| 两份 hd_qx 本地化 | 新增约 30 键（中英） |

## 二.2 八条行为的实现

**1. 无地自动归主**（情形一）
- 条件：亲信为 AI、成年、未被囚、非人质、非统治者（不含自己开营的冒险者）、不在恩主宫廷、不是在任统治者的配偶；并且流落在外——不是廷臣（在人物池、客居他处），或所在宫廷与恩主不属同一最高领主。恩主在世未被囚，且有地或是冒险者（有营地）。与恩主同在一国朝中的（含郡国制任满待任者）不动，免得把人从本国待任人选里拿走。
- 动作：`恩主 add_courtier 亲信`（冒险者恩主即进其营地）。原雇主是玩家时收到「辞别而去」通知。

**2. 有官有地、不同最高领主，按身份分流**
- 县级及以下有地封臣（情形二）：调用本 mod 现成辞官效果 `WJ_yinshi_resign_effect`（离开幕府、卸下内阁与统兵、实封先交继承人、其余头衔连同附庸 `type = returned` 交还直属领主），然后与非统治者的配偶、未成年子女一同进恩主宫廷。实封王公、佣兵团不走这条。原领主对其 -30，玩家原领主收到「挂印而去」。
- 郡级及以上有地封臣（情形三）：恩主有地、爵位更高、双方都不是不能当封臣/领主的政体，并且（亲信的领地与恩主本人或其附庸接壤）或（恩主正与亲信的直属领主或最高领主交战）→ 照本 mod 策反投靠的写法 `create_title_and_vassal_change = { type = swear_fealty }` + `change_liege`，头衔不动。原直属领主和最高领主各 -30，玩家收到「携地他投」（写明投向谁，不写为何）。不满足就留任。
- 独立统治者亲信：都不动（设计稿写的是「其领主」）。

**3. 触发时机**（全部事件驱动 + 年度低频，只遍历持有 `hd_qx_qinxin` 的恩主的亲信）
- 恩主得到或失去头衔（含立国、得第一块封地、流亡）：次日检查，恩主侧 30 天防重入旗标。
- `on_vassal_change`：恩主换领主则查其亲信；亲信自己的领主变了（含领主死后换继承人）则查其恩主那一组。
- `on_war_started`：交战双方若是恩主，宫廷亲信当即出任骑士；倒戈/来投的检查排到次日（不受 30 天旗标限制），不在开战那一刻改动交战方。
- 年度：恩主每年 15% 例行检查。
- 亲信侧：行动后带 180 天旗标；玩家亲信拒绝后 365 天内不再问。

**4. 随主流亡**
- 恩主成了冒险者：无地亲信按第 1 条进其营地；县级亲信与冒险者恩主不属同一最高领主，按第 2 条弃官相随。
- 恩主无地且不是冒险者（AI），并且流落在外（在人物池/客居，或所在宫廷与该亲信不属同一最高领主）：随机一名有地 AI 亲信（郡级以上权重高）`add_courtier` 收留恩主。恩主在本国朝中待任不算流亡。
- 设计稿里「有地亲信弃官相随」只在恩主成了冒险者时经第 2 条实现（县级）；郡级以上有地亲信不会为流亡的恩主弃地。

**5. 战时效命**
- 开战时，恩主宫廷里能当骑士的 AI 亲信 `set_knight_status = force`（用原版 `can_be_knight_trigger` 判资格）。
- 与恩主之敌同属一国的有地亲信：郡级以上带地倒戈，县级弃官来投（第 2 条的交战条件）。
- 恩主被俘：0201 加「倾家赎主」——监禁者是 AI、监禁者与恩主不在交战中、亲信金钱至少为恩主的 `ransom_cost_value` 时，付赎金、恩主出狱、恩主对亲信 +40。AI 权重 50（与其他选项相当）。战俘仍按原版拿战分、要赎金。

**6. 拒受他人招揽**
- 邀请入宫（`invite_to_court_interaction`）：受邀者是别人的亲信 -1000；恩主相召 +1000。
- 联姻：做主一方是亲信、提亲者不在恩主所在国（不同最高领主）且不是恩主本人 -100。
- 被迫事他人时关系保留不变，下一次触发点按第 1、2 条归队。
- 第一期已做的：策反三计谋与挖墙脚 -1000、AI 不策反亲信。

**7. 进谏与护主**（年度，恩主侧）
- 密告：有人对恩主施敌对阴谋且未败露，恩主有谋略至少 10 的亲信在世未被囚，五成机会揭穿（`expose_scheme`）。玩家恩主出 0301。刺杀属于敌对阴谋，一并覆盖。
- 规劝：恩主压力等级至少 2，三成机会。AI 直接减压 40；玩家出 0302（听劝减 40、不听也减 10）。

**8. 玩家**
- 玩家是亲信：情形二、三出 0401，可选弃官投奔/带地归附/留下。
- 玩家是恩主：亲信来投收到「故人来投」。
- 玩家是被离开的领主：收到「辞别而去」「挂印而去」「携地他投」，都不点破亲信关系。

## 二.3 自定事项

1. 年度例行检查 15%；密告 50%（谋略门槛 10）；规劝 30%（压力等级 2，减压 40/10）；被弃领主 -30；赎主 +40。
2. 联姻笼络只扣 -100，不是 -1000：-1000 会让独立统治者亲信与外国一切联姻断绝。同国之人不扣。
3. 「接壤」按亲信辖下任一县与恩主本人或其附庸的县相邻判定。
4. 弃官的「家眷同行」只带非统治者的配偶与未成年子女。
5. 开战出任骑士用 `force`（之后不撤回）；AI 统兵将领由引擎挑，没有脚本挂点，没做。
6. 恩主侧防重入 30 天、亲信侧 180 天的带期限旗标；没有其他新增状态。
7. 「流落在外」的口径（第 1、4 条）：本国朝中不算。设计稿「客居他人宫廷」我理解为客居别国宫廷；同一国内别家宫廷里的亲信不会被自动拉走。
8. 本 mod 的 `term_end` 只出现在原版 title_on_actions 的任期结束处理里，郡国制任满后人落在哪里没逐行核对，所以用上面的口径一并避开。

## 二.4 没做的分支与理由

1. **自己开营的冒险者亲信**不并入恩主营地：冒险者是统治者，`add_courtier` 对统治者无效，要解散营地头衔，属于销毁头衔，按规矩不做。
2. **独立统治者亲信起兵响应恩主的战争**：脚本拉人参战（add_attacker/add_defender）的合法性与盟约、停战冲突没把握，未做；结盟的亲信已有召盟 +1000。
3. **派系威胁的进谏**：原版派系对 AI 已被第一期的 blocker 挡掉亲信，另做警示事件价值不大，未做。
4. **他人「授官封爵」的拒绝**：本 mod 授官走廷议、实封等多套系统，逐个加接受度改动面太大；无地亲信会按第 1 条回到恩主宫廷，实际效果近似。未做。
5. **恩主无地且流落他处时，无地亲信随之客居恩主所在的宫廷**：会塞人进第三方（可能是玩家）宫廷，未做。
6. 宫廷亲信「优先任将领」只做到骑士，见自定第 5 条。

## 二.5 未验证点

1. （已查）原版冒险者收人用 `add_courtier`（`ep3_laamp_decision_events.txt` 的 `1033_add_courtier_with_opinion_effect`），所以对冒险者恩主就是进营。
2. `WJ_yinshi_resign_effect` 用在非隐士身上：它会卸幕府、内阁、统兵、丞相并交还头衔，是否有隐士专属的副作用未逐行查；辞官后亲信先落到谁的宫廷再被 `add_courtier` 拉走，未实测。郡国制下县令辞官后由上级重新任命，应与隐士辞官一致。
3. 带地归附时若亲信正参与原领主的战争，`change_liege` 后战争参与方如何变化未实测；跨政体（郡国制官员投向封建主等）由引擎处理，未实测。
4. `on_title_lost` 在继承时 root 已死，触发器先判 `is_alive` 才加旗标；`on_vassal_change` 开局和大规模换领主时会频繁触发，触发器只做便宜判断（闸门、是否有亲信关系）。
5. 「倾家赎主」直接 `release_from_prison`，监禁者不出事件、不能拒绝（只限 AI 监禁者）。
6. 0301 揭穿阴谋后原版的败露后续是否正常走完未实测。
7. 随主流亡「收留」把 AI 恩主拉进亲信宫廷，不问恩主原所在宫廷。
