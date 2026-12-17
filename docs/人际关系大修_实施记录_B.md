# 人际关系大修 实施记录·包 B（互动距离分档）2026-12-14，12-15 按 boki 重定改写

设计稿：`docs/人际关系大修_设计_2026-12-14.md` §3。只做了静态检查，**没有进游戏测试，也没有提交**。

## 00. 12-15 重定（以本节为准；下面第 0~10 节是 12-14 的记录，距离数值已被本节取代）

boki 原话：「独立统治者之间的外交距离为700。同级统治者外交距离为350. 头衔等级影响外交距离，贤望影响外交距离。外交距离最大值为1500. 近亲、朋友、宿敌、师生、世交、客将、盟友；或任一方名望 3 级以上都是1500.」追问后定：头衔加成只看发起者；贤望每级 +25，取双方较高者；最亲密档仍不限距离。

### 00.1 新规则

| 档 | 条件 | 距离 |
|---|---|---|
| 0 | 不变（君臣、宗藩、交战、同宫廷、客居、囚犯、对自己） | 不限 |
| 4 | 不变（挚友、结义、亲信/恩主、配偶、爱人/灵魂伴侣、死敌） | 不限，引擎也不查 |
| 3 | 原 3 档关系名单，或任一方 `prestige_level >= 3` | 1500（脚本里按 1500² = 2250000 判，因为 `diplomatic_range_mult` 会让引擎距离超过 1500） |
| 其余 | 基础距离（命中多条取最大）+ 发起者头衔加成 + 双方较高贤望等级 × 25，封顶 1500 | 算出来 |

基础距离：双方 `is_independent_ruler = yes`、同一最高领主（同朝）、同一王朝（同族）→ 700（同朝、同族由 350 升到 700 是 boki 12-15 追加定案「同朝、同族也七百」）；相识、任一方威望等级 >= 2 → 350；都不中 → 120。（同级统治者、接壤 12-16 起并入 3 档，见 00.5c。）700 的三条抽成辅助触发器 `hd_gx_range_base700_trigger`，距离计算和 `hd_gx_range_base_wide_trigger` 共用。
头衔加成（只看 ACTOR）：`tier_duchy` +50、`tier_kingdom` +100、`tier_empire` +200、`tier_hegemony` +300，县及以下 0。
贤望：`merit_level >= 1` 时才读该人的 `merit_level`（与原版 `07_appointment_values` 的写法相同，不加政体门槛），取双方较大者 × 25。

### 00.2 实现

- `common/defines/00_defines.txt`：`MAXIMUM_DIPLOMATIC_RANGE` 700 → 1500，`MAXIMUM_DIPLOMATIC_RANGE_RESTRICTED` 500 → 1070（500/700 × 1500 ≈ 1071）。只动这两行（该文件同时有 1.21.2 会话未提交的改动，没碰）。
- `hd_gx_range_triggers.txt` 重写下半部分。固定键 `hd_gx_in_range_trigger = { ACTOR RECIPIENT }` 和两个包装（`hd_gx_range_use_engine_trigger`、`hd_gx_range_valid_trigger`）名字、参数不变，互动文件不用改。
  - 判定顺序：0/4 档 → 取锚点（取不到判真）→ 距离 <= 120 早退 → 距离 > 1500 判假 → 3 档判真 → 最后才算距离上限。
  - 距离上限 L 写成 `squared_distance = { target = … value <= { 内联脚本值 } }`：内联值里 `value = 120`，按条件 `value = 350` / `value = 700`，`add` 头衔与贤望，`max = 1500`，再 `save_temporary_value_as = hd_gx_rl` 后 `multiply = scope:hd_gx_rl` 得 L²。
  - 先例：`squared_distance` 的 value 原版只有数值或具名值；同结构的「target + value 比较」触发器 `place_in_line_of_succession = { target = root value <= { value = 2 if = { … add = 1 } } }`（原版 `00_scheme_triggers.txt` 约 137 行）用了内联脚本值；脚本值里 `save_temporary_value_as` 后再读 `scope:x` 见原版 `07_appointment_values.txt` 约 351 行、`07_ep3_values.txt` 约 3162 行。`$ACTOR$.merit_level` 这种链接取值见原版 `value = house_head.merit_level`。三者组合在 `squared_distance` 里没有直接先例。
  - 新增辅助触发器：`hd_gx_range_base700_trigger`（基础距离 700 的三条）、`hd_gx_range_base_wide_trigger`（基础距离高于 120 的各条）、`hd_gx_range_anchor_trigger`（存锚点）。
- 失败提示（仍各一行，不点名关系种类）：
  - 基础 120 且无 3 档关系：「你与[recipient.GetShortUIName]素无往来、声名不显，相距太远」
  - 其余：「[recipient.GetShortUIName|U]相距太远，双方的交情、[prestige_level|E]、头衔与[merit|E]都不足以通达」
  - 英文同步。

### 00.3 自定事项（12-15）

1. **头衔层级对应**：协调方转述是「县 0、郡 +50、州 +100、王 +200、帝与霸权 +300」，五组对不上引擎的四级（duchy/kingdom/empire/hegemony）。我按层级写：郡 = duchy +50，州 = kingdom +100，empire +200，hegemony +300。本 mod 的 empire 级既有 `e_han`（汉帝）也有 `e_haidai`、`e_youyan` 等大区，脚本按层级区分不了「王」和「帝」。如果本意是 empire 也 +300，改一个数即可。
2. **独立统治者不要求有地**：照原话只判 `is_independent_ruler`，独立的冒险者（营地）也算。
3. **同级统治者要求双方都有地**：无地者的 `highest_held_title_tier` 为 0，两个白身会被误判为「同级」。
4. **贤望不加政体门槛**：照原版写法只用 `merit_level >= 1` 判；廷臣在郡国制下也有贤望，所以不按政体排除。
5. 3 档威望门槛仍是 12-14 下调后的 3 级。原话是「名望 3 级以上」，二者一致。

### 00.4 生成器 --check 报不一致的三份文件（12-15 查明并已补）

- `00_prison_interactions.txt`、`zzzz_WJ_district_acceptance_00_prison_interactions.txt`：廷尉狱会话（提交 6da0c56f「接入国事逐案表决、廷议 AI 与廷尉狱」）在 `is_valid_showing_failures_only` 块首插了自己的条件，把本包那行挤到了第二行。生成器重跑只是把本包那行挪回块首，对方的行一字不动。
- `gdp_republic_interactions.txt`：1.21.2 适配会话把它换成了新版原版（含新互动 `break_trade_monopoly_interaction`，其 `use_diplomatic_range` 是触发器形式），新互动没有距离补丁。
- 写入前确认过重跑只增加或移动带 `# hd_gx_range` 的行，不会冲掉别人的改动，于是跑了生成器；现在 `--check` 为 0 个文件变化，补丁 631 个，其中最终生效 567 个。
- 「新增原版覆盖」从 32 份变为 30 份：`00_prison_interactions.txt`、`gdp_republic_interactions.txt` 现已被别的会话改过，撤掉本包补丁后不再与原版逐字相同，生成器不再把它们算作「纯复制」。它们仍是原版覆盖，同步原版时要按普通的 mod 覆盖文件合并，不能直接删了重新复制。

### 00.5 上限升到 1500 后，没走分档、会随之放宽的地方（只报告，没改）

引擎外交距离上限从 700 升到 1500，凡直接用引擎外交距离的地方都会放宽，最远约 2.1 倍。原版的 `is_within_diplo_range` 写死了 `< 200000`（约 447 像素），不受 define 影响，不在此列。

**会让陌生人之间明显变远的**（建议后续改成调用 `hd_gx_in_range_trigger`）：
- **AI 请求归附选目标**：`zzzzzz_hd_petition_effects.txt` 用 `in_diplomatic_range = scope:hd_petition_actor` 挑候选，再 `run_interaction` 发 `hd_petition_vassalage_interaction`。候选范围放到 1500，而互动本身受本包分档限制，所以 AI 可能挑中一个发不出去的远方候选，这一年就白过了。
- **游牧南下**：`zz_hd_nomad_south_triggers.txt` 选南方目标用 `in_diplomatic_range = $NOMAD$`，目标范围约翻倍。
- **汉晋自有系统挑人**：`hd_dc_royal_offer_triggers`、`hd_dc_royal_protection_triggers`、`hd_dc_enemy_child_triggers`、`hd_dc_ordinary_triggers`（保护人、担保人、支持者都在外交距离内找）、`hd_dc_kit_cha_interactions` 约 248 行、`hd_adv_interactions` 约 55 行（远方独立王国以上）、`hd_adv_kejiang_effects` 约 269 行、`zz_hd_found_cadet_house_effects` 约 185 行（找持有本族旗帜的人）、`WJ_qingyi_triggers` 与 `WJ_qingyi_yuedan_effects`（月旦评名士与邀请的玩家）。
- **活动邀请**：宴会、狩猎、加冕、葬礼、辩论、比武、科举、封禅、阙里、元会、竞渡、傩仪、清议、党争辩论等活动类型都用 `in_diplomatic_range` 限定可邀请的宾客，宾客圈会明显变大，远方陌生人也会被邀来。
- **原版 CB 与计谋**：`07_ep3_wars`、`03_fp2_wars`、`01_fp1_wars`、`06_ce1_wars`、`hd_adv_contract_wars` 的目标范围；伪造把柄、篡位、教导官员等计谋在进行中的有效性（发起互动已受分档限制）。
- **内阁任务**：间谍总管（找秘密等）、宫廷牧师的 `in_diplomatic_range` 部分。
- **冒险者契约**：`hd_adv_contracts.txt` 有一份 `use_diplomatic_range = yes` 的契约，雇主范围随之放宽。
- **随机事件挑人**：情人、宫廷、年度、旅行、宗教传播等事件从外交距离内挑配角，范围放大，只影响风味。
- **引擎内部**：AI 联姻找对象、地图上的外交距离显示等也用这个上限（没法从脚本确认具体用处）。

**跳过的 29 个隐藏互动**（`hidden = yes`，没套分档，现在只受引擎 1500 限制）：
- 可能让陌生人之间变远的：`ask_for_conversion_interaction`（AI 劝人改宗）、`request_culture_conversion_interaction`、`petition_head_of_faith_repentance/excommunication_setup_interaction`（向教首请愿）、`pam_ai_evangelize_personal_tenet_interaction`、`convert_on_reform_interaction`、`force_vote_in_succession_election_interaction`。
- 基本都在自己国内（0 档），放宽没有实际影响的：国库转钱三项、`invite_to_council_position_interaction`、`revoke_leased_title_interaction`、封建化/部落化三项、游牧补兵、`hd_refill_title_maa_gold_interaction`、`WJ_rec_*` 两项、`wj_dd_*` 五项、`WJ_waiqi_*` 两项、城市特权两项。

### 00.5a 已修的回归：AI 请求归附选目标（12-15，协调方指示）

`common/scripted_effects/zzzzzz_hd_petition_effects.txt` 的候选筛选 limit 里，保留原来的 `in_diplomatic_range = scope:hd_petition_actor`，紧接着加了一行 `hd_gx_in_range_trigger = { ACTOR = scope:hd_petition_actor RECIPIENT = scope:hd_petition_cand }`，并加了注释说明原因（共新增 2 行）。
- 方向与后面的 `run_interaction` 一致：actor 是投靠者，recipient 是候选主君。
- `scope:hd_petition_cand` 在同一循环里、这个 `if` 之前已经用 `save_temporary_scope_as` 存好。
- 两条都留：引擎那条仍受 `diplomatic_range_mult` 和「限制外交距离」规则影响；新加的这条保证 AI 不会挑中一个互动发不出去的远方主君。
- 文件括号配平（126/126）。00.5 列的其余地方没动，等 boki 定。

### 00.5b 同一场活动内互动的豁免（12-16，玩家反馈「哪怕在同一场活动中也无法互动」）

- 原因：距离锚点对有地者取首都，而 0 档里没有「同在一场活动」，所以活动中两位首都相距较远的宾客互相够不着。
- 新增 `hd_gx_range_same_activity_trigger = { ACTOR RECIPIENT }`：发起者 `involved_activity` 存在，接收者 `exists = involved_activity` 且 `involved_activity ?= <发起者>.involved_activity`（写法同原版 `00_debug_interactions.txt` 约 4149 行）。不在活动里的人判假、不报错。
- 加进 `hd_gx_range_tier0_trigger` 的 OR：距离判定和失败提示都直接通过。
- `hd_gx_range_use_engine_trigger` 改成 NOR（4 档、同一活动）：同一活动也跳过引擎外交距离，否则首都相距超过引擎上限的仍被拦。
- 只豁免同一场活动，不扩大到同在一地等情形。固定键、包装触发器名字参数不变。括号配平 138/138；生成器 `--check` 0 个文件变化。
- 核对互动文件里另写的距离判定（只报告，没改）：常见的活动社交互动（送礼、交友、引诱、邀约等）没有另写 `in_diplomatic_range`。另写的都在与活动无关的互动里：`buy_artifact_claim`、`monastic_donation_interaction`、`lease_title_to_existing_monastic_order_interaction`、`start_dispute_border_interaction`、`start_subsume_province_interaction`、`start_teach_governor_interaction`、`steal_herd_interaction`、`gdp_pay_off_debt_for_hook_interaction`、`start_steal_trade_post_interaction`、`start_leverage_contribution_interaction` 的 `is_shown` / `is_valid` 中，以及若干互动的 `populate_recipient_list`、`ai_will_do`；`squared_distance` 也只出现在 AI 权重和候选筛选里。这些在活动中仍按引擎外交距离判。
- 未验证：`involved_activity` 是否在宾客到场前（受邀、在途）就已存在；若是，在途宾客之间也会被豁免。另外 use_diplomatic_range 触发器里 `scope:actor.involved_activity` 能否取到值没有实测。

### 00.5c 同级统治者、相邻统治者改为 1500（12-16，boki：「同级统治者、接壤基础为1500」）

- 起因：boki 截图，对人物界面上标着「相邻统治者」的汉天子宣战，被「相距太远，双方的交情……不足以通达」挡住。
- **并入 3 档（1500）**：双方都有地、且（最高头衔同级，或 `character_is_realm_neighbor`）。已从 2 档和 `hd_gx_range_base_wide_trigger` 里移走，没有重复判。现在 700 档是独立统治者、同朝、同族；350 档是相识、任一方威望等级 >= 2；陌生人 120；加成与封顶不变。
- **接壤判定换成 `character_is_realm_neighbor`**（含隔水相邻）。原版里它和陆上版并用：`00_character_interaction_modifiers` 的 offer_vassalization 以「是 realm neighbor 但不是 land realm neighbor」判「隔海相连的远方国度」，可见前者包含隔水。作用域是人物对人物（`scope:actor = { character_is_realm_neighbor = scope:recipient }`）。仍要求双方有地。
- **性能**：相邻判定放在 3 档 OR 的最后（先判威望、关系、同级）。`hd_gx_in_range_trigger` 拆出 `hd_gx_range_calc_trigger`（0/4/3 档都不中时按算出的上限判）。`hd_gx_range_valid_trigger` 改为 3 档只判一次：命中 3 档就只查 1500，否则直接调计算触发器，不再经固定键把 3 档重算一遍。
- **失败提示**：新增 `hd_gx_range_fail_far_tt`「[recipient.GetShortUIName|U]相距太远」，专给已属 3 档、但首都相距超过 1500 的情形；英文「… is too far away」。原两句不变：基础 700/350 用「交情……不足以通达」，基础 120 用「素无往来」。
- 宣战互动本身没动。固定键、两个包装触发器的名字和参数不变。
- 自查：括号配平 142/142；`check_loc_hash` 冲突 0；文本风格脚本 0 错误、0 警告；生成器 `--check` 0 个文件变化。
- 未验证：`character_is_realm_neighbor` 在封臣身上比的是哪一级疆域（推断是各自的下级疆域，同 12-14 的记录）；截图里那一对人物是否因此通过，要进游戏复测。

### 00.6 未验证（12-15 新增）

1. `squared_distance` 的 `value <=` 能否接受内联脚本值，以及内联值里 `save_temporary_value_as` + `multiply = scope:x` 是否生效：只有同结构的先例，没有直接先例。若不生效，可能整条判定恒假（远处的人全挡）或报错。进游戏后先看 error.log 有没有 `hd_gx_range` 相关报错，再拿一对相距 300~700 的独立统治者试一下。
2. 对没有贤望的人（非郡国制统治者、普通廷臣）读 `merit_level >= 1` 是否报错：原版 `07_appointment_values` 也这样写，应当安全。
3. `is_independent_ruler`、`highest_held_title_tier = $RECIPIENT$.highest_held_title_tier` 在无地者身上的取值。
4. 上限 1500 对引擎其他用途的影响（AI 联姻、活动邀请等）见 00.5，没有实测。

## 0. boki 12-14 定案（第一版提出的三件事）

1. **同朝无交情保持 350**，不改。
2. **领地接壤的统治者算 2 档（350）**：双方都有地，且 `character_is_land_realm_neighbor`（原版引擎触发器，陆上接壤）。见第 2 节。
3. **扩张互动不设豁免名单**，改为通用规则「威望即知名度」：取双方中较高的威望等级，**2 级起至少按 2 档（350），3 级起至少按 3 档（700，只受引擎上限）**。协调方给的口径是 3/4 级，我核对实际分布后下调一级，依据见第 5.1 节。
   原第一版提的后果（远方陌生统治者之间的请求归附、军阀招降、朝贡提议、集团同盟、客将请缨被收紧）现在只对双方都籍籍无名（威望 1 级及以下）的人生效。

## 1. 改动文件

| 文件 | 性质 | 内容 |
|---|---|---|
| `common/scripted_triggers/hd_gx_range_triggers.txt` | 新建 | 固定键 `hd_gx_in_range_trigger = { ACTOR RECIPIENT }`，以及各档判定、距离判定、互动专用的两个包装触发器 |
| `localization/simp_chinese/hd_gx_range_l_simp_chinese.yml` | 新建 | 2 键（失败提示） |
| `localization/english/zz_tr_hd_gx_range_l_english.yml` | 新建 | 2 键 |
| `tools/hd_gx_range/gen_hd_gx_range.py` | 新建 | 生成器（可重跑、幂等，`--check` 只查不写） |
| `tools/hd_gx_range/patched_list.txt` | 生成 | 生成器输出的完整清单：新增原版覆盖、跳过的隐藏互动、每个被改互动、问题 |
| `common/character_interactions/*.txt` | 改 106 份 mod 已有文件 + 新增 32 份原版覆盖 | 只加带行尾标记 `# hd_gx_range` 的行（见第 3 节） |

所有改动行都能用 `hd_gx_range` 搜到。没碰：`hd_qx_*`、包 C 的 `hd_gx_*`（非 range）、governments、`00_prison_effects.txt`、`zz_hd_ecp_*`。

## 2. 五档判定（`hd_gx_range_triggers.txt`）

| 档 | 判定（都只看 ACTOR 与 RECIPIENT 两人之间） | 距离 |
|---|---|---|
| 0 | 同一人；`target_is_liege_or_above` / `target_is_vassal_or_below`（双向即上下级领主链）；`is_tributary_of_suzerain_or_above`（双向）；`is_at_war_with`；`is_courtier_of`（双向）或同一 `court_owner`；`is_foreign_court_or_pool_guest_of`（双向，客居）；`is_imprisoned_by`（双向，囚犯） | 不限（引擎照旧查外交距离，维持原版） |
| 4 | `best_friend`、`blood_brother`（结义）、`hd_qx_qinxin`、`hd_qx_zhu`、`is_consort_of`（配偶含妾）、`lover`、`soulmate`、`nemesis` | 不限，引擎也不查 |
| 3 | 任一方 `prestige_level >= 3`；`is_close_family_of`、`friend`、`rival`、`mentor`/`student`、`guardian`/`ward`、`disciple`/`elder`、`intrigue_mentor`/`intrigue_student`、`hd_gx_shijiao`、`hd_adv_kejiang`/`hd_adv_zhugong`、`is_allied_to` | 700（平方 490000）：固定键 `hd_gx_in_range_trigger` 按此判；互动里的包装触发器不重复算，交给引擎外交距离（上限 define 700） |
| 2 | 任一方 `prestige_level >= 2`；同一 `top_liege`；同一 `dynasty`（王朝）；相识＝`potential_friend`、`potential_rival`、`potential_lover`、任一方对另一方握有牵制（`has_hook`，双向）；领地接壤＝双方 `is_landed = yes` 且 `character_is_land_realm_neighbor`（放在 2 档最后判，因为它是引擎判定，比关系判定贵） | 350（平方 122500） |
| 1 | 以上都不是 | 120（平方 14400） |

- 固定键 `hd_gx_in_range_trigger` 判定顺序：先判 0/4 档（全是关系，便宜），命中直接通过；再按 3 档 700、2 档 350、其余 120 算一次距离。
- 距离锚点：有地者取 `capital_province`，否则取 `location`；双方锚点用 `squared_distance` 比较。取不到锚点时判真（宁放勿挡）。全程 `?=`，不会因无首都报错。
- 互动里用的两个包装：
  - `hd_gx_range_use_engine_trigger`：= NOT 4 档（取不到接收者时为真，照原版查距离）。写进 `use_diplomatic_range`，为真才查引擎外交距离。
  - `hd_gx_range_valid_trigger`：写进 `is_valid_showing_failures_only`。0/4/3 档直接通过（3 档交给引擎，不查两遍）；其余调用固定键 `hd_gx_in_range_trigger`，2 档失败出「[recipient.GetShortUIName|U]相距太远，交情与声名都不足以通达」；1 档失败出「你与[recipient.GetShortUIName]素无往来，彼此声名不显，相距太远」。条件整个包在一个 `custom_tooltip` 里，玩家只看到这一行，看不到逐条关系判定，所以不会显示「是某人的亲信」之类。
- 秘密：所有判定只涉及发起者与接收者本人之间的关系，提示不点名关系种类。亲信关系是双方都知道的，距离放宽只对当事人生效，不向第三方透露。

## 3. 互动改法（生成器）

对每个「会查外交距离」的互动定义：

| 原写法 | 改法 |
|---|---|
| 缺省 | 在定义开头一行后插入 `use_diplomatic_range = { hd_gx_range_use_engine_trigger = { ACTOR = scope:actor RECIPIENT = scope:recipient } } # hd_gx_range` |
| `= yes` | 整行替换为上面那行，原行存在行尾 `# hd_gx_range was: use_diplomatic_range = yes`，重跑时据此还原 |
| 触发器形式（`arrange_marriage_interaction` 两份、`give_cardinal_order_interaction`） | 在原块里加一行 `hd_gx_range_use_engine_trigger = {…}`（块内隐式 AND：原条件成立且非 4 档才查引擎距离）；`is_valid_showing_failures_only` 新加的调用包成 `trigger_if = { limit = { 原条件 } … }`，原版故意不查距离的情形（未婚夫妻完婚、枢机团领袖下令）也不查新距离 |

`is_valid_showing_failures_only`：已有多行块就在块首插一行调用；一行写完的块（如 `{ WJ_dd_petition_base = yes }`）整行替换、原行存进 `was:`；没有该块就新建一行块。

不改的：
- `use_diplomatic_range = no` 的一律不动。
- `hidden = yes` 的 29 个（由脚本 `open_interaction_window` / `run_interaction` 打开，接收者由调用方定；清单见 patched_list）。
- 调试、测试文件（文件名含 debug/test：`00_test_interactions.txt`、`06_ep3_test_interactions_.txt` 等）。
- 其他包与其他会话的文件：`hd_qx_*`、`hd_gx_*`、`zz_hd_ecp_*`（`hd_qx_interactions.txt` 里「引为亲信」只对自己的廷臣、封臣，都是 0 档，不改也一样）。

同名覆盖：生成器按文件名字母序算出最终生效的定义。mod 文件里的同名定义无论是否生效都改（被遮蔽的改了也无害）；原版文件只在其中至少一个定义最终生效、且需要改时才复制。

数量：打补丁的定义 **634 个**，其中最终生效 **570 个**（原缺省 514、原显式 yes 54、原触发器形式 2）；被遮蔽但也改了的 64 个。涉及 138 个文件（mod 已有 106 份、新增原版覆盖 32 份）。

幂等：每次运行先在内存里撤掉旧改动（删掉行尾是标记的行，按 `was:` 还原替换行），再按当前内容重打。BOM 和每行的换行符原样保留。

## 4. 新增原版覆盖（32 份，原版更新后须重新同步）

这些文件原样复制自原版 1.21.1.1，只多出带 `# hd_gx_range` 的行。**同步方法**：删掉这 32 份，再跑一次 `python tools/hd_gx_range/gen_hd_gx_range.py`，生成器会从新版原版重新复制并打补丁（含下面第 6 节的牵连行）。生成器能自动认出它们（撤补丁后与原版逐字相同），清单每次都写进 patched_list。

00_accolade_interactions、00_alliance、00_artifact_interactions、00_ce1_interactions、00_choose_favorite_interaction、00_courtier_and_guest_interactions、00_demand_church_succession_interactions、00_faction_interactions、00_marriage_interactions、00_modifiy_vassal_contract、00_mongol_interactions、00_poetry_interactions、00_prison_interactions、00_religious_interactions、00_tradition_interactions、00_trait_interactions、00_tribal_interactions、00_witch_interactions、01_fp1_interactions、01_puppet_interactions、02_ep1_interactions、06_ep3_scheme_interactions、11_gdp_merchant_interactions、11_gdp_trade_scheme_interactions、clerical_chastity_interaction、demand_child_as_monk_interaction、gdp_burgher_interactions、gdp_merchant_sponsor_construction_interaction、gdp_republic_interactions、sanctify_artifact_interaction、spiritual_counsel_interaction、tgp_east_asia_interactions（均为 `.txt`）。

注意：其中 00_alliance、00_artifact_interactions、00_courtier_and_guest_interactions、00_marriage_interactions、00_tradition_interactions、00_modifiy_vassal_contract、00_tribal_interactions、06_ep3_scheme_interactions、gdp_republic_interactions 的部分互动已被 mod 的 `zzzz_WJ_*`、`zz_*` 同名定义遮蔽，那些定义改了也不生效，生效的是 mod 那份（也已改）。

原版只有隐藏互动要改的 `00_culture_interactions.txt`、`00_lease_interactions.txt` 没有复制。

## 5. 距离单位与平方值

- `squared_distance` 的单位是**地图像素的平方**：原版 `common/script_values/00_distance_values.txt` 注释 `squared_distance_small = 22500 #150 map-pixels`。
- 外交距离（`MAXIMUM_DIPLOMATIC_RANGE`）是线性值：defines 里 `NEARBY_DOMICILE_RANGE = 500` 注释说与外交距离同单位；`ADVENTURER_DISTANCE_RESTRICTION = 22500 # Squared radius distance … (rough illustrations can be found in 00_distance_values.txt)` 说明引擎的距离 define 与脚本的 squared_distance 是同一套像素单位，只差平方。`HIRE_RANGE = 500 # capital to mercenary location` 也是首都到地点的线性距离。
- 据此：120 → **14400**，350 → **122500**，700 → 490000（只在固定键里用；互动里 3 档交给引擎）。
- 没有找到原版直接写「外交距离 = 像素」的原话，所以上面是依据最强的推断。另一个旁证不支持也不反对：原版 `is_within_diplo_range` 用 `< 200000`（约 447 像素），与 1000 不对应，它只是某个事件链自定的阈值。
- 尺度参考（我用 `map_data/provinces.png` 算的）：本 mod 地图 11136×6848 像素（原版 8192 宽），男爵领面积中位约 980 像素（约 31×31），相邻省份质心距离中位约 26 像素。粗算 120 像素约两三个县外，350 约七八个县，700 约十几个县。
- 引擎外交距离并不一定是「首都到首都」（可能从疆域边缘算、并受 `diplomatic_range_mult` 修正影响）。本包的 120/350 是首都到首都，二者口径可能不同。

### 5.1 威望等级阈值的依据（12-14）

- 等级门槛：本 mod 与原版同为 `LEVELS_PRESTIGE = { 1000 2000 5000 10000 25000 }`，`PRESTIGE_ZERO_LEVEL = 1`；存档里每人的 `prestige.accumulated` 从 1000 起算（新人恰好 1000，即 1 级）。数组是「逐级增量」还是「累计门槛」我没找到原话：按增量算，2/3/4/5 级分别在累计 3000/8000/18000/43000；按门槛算，在 2000/5000/10000/25000。
- **190 开局存档**（`save games/汉，刘协_190_03_31.ck3`）：活人约 9200，几乎全部正好 1000（1 级）。累计 ≥2000 的只有 9 人（董卓 10034、袁绍 5017、袁术 5010、曹操 3004、孙策 3000、郝普 2101、孙坚 2002 等）。州（k_）20 人最高才 1082，郡（d_）167 人中位 1004。
- **286 年自动存档**（`save games/autosave.ck3`，已玩二三十年）：
  - 按增量算：郡级 182 人里 2 级 67、3 级 1；州级 12 人里 2 级 5、3 级 2；县级 1410 人里 2 级 112；无地者 2 级 61；全图 3 级共 3 人，没有 4 级。
  - 按门槛算：郡级 2 级 116、3 级 13、4 级 1；州级 3 级 3、4 级 2。
- 结论：按协调方原口径（3 级才 350、4 级才 700），开局几乎没人够格，玩二三十年也只有个位数，「郡守州牧级的知名人物」基本用不上。所以下调为 **2 级 → 350，3 级 → 700**：开局只有曹操、袁绍、董卓等少数名人；玩到中期约四成到七成的郡守、六到八成的州牧能远交；籍籍无名的县令和白身仍是 120。
- 拿不准：上面哪种算法对应引擎的等级，要进游戏对照角色界面的等级确认；若是「门槛」算法，2 级的人会多一些（286 年存档里全图约 1250 人，按增量算约 250 人）。

## 6. 包 C 牵连（00_prison_interactions.txt）

- **转入地牢**（`move_to_dungeon_interaction`）：在 `custom_tooltip = MOVE_PRISONER_TO_DUNGEON` 后加了 `hd_gx_imprison_ripple_effect = { VICTIM = scope:recipient ACTOR = scope:puppet_or_actor TYPE = dungeon } # hd_gx_range`，与原版对家人的 `family_moved_to_dungeon_opinion` 同处、同样显示在提示里。由生成器加，同步原版后重跑即恢复。
- **改为软禁**（`move_to_house_arrest_interaction`）：**没加**。原版这里给家人的是 `moved_to_house_arrest_opinion` **+15**（宽待），而包 C 现成的 `TYPE = arrest` 是对朋友 -5、至交 -10、仇敌 +5 的「被软禁」牵连，方向相反；包 C 没有「宽待」类效果。按任务规则找不到合适的现成效果就不加。
- 这个文件 mod 原先没有覆盖，是本包新增的原版覆盖之一（第 4 节）。

## 7. AI

- 只有 4 档关系（挚友、结义、亲信、配偶、爱人、死敌）才绕过引擎外交距离，这些都是人数很少的点对点关系；AI 的候选仍来自各互动的 `ai_targets` 列表（max/chance 不变），**不会**因此膨胀。
- 每个候选多跑一次 `hd_gx_range_valid_trigger`：先是十几个关系判定，必要时再算一次 squared_distance，开销小。婚姻 AI 由引擎挑人，每个候选同样多一次判定。
- **玩法后果**：12-14 加了「接壤」与「威望即知名度」两条后，120 的限制只落在双方都籍籍无名（威望 1 级及以下）、又不接壤、不同主、不同王朝、无交情的人之间。开局时几乎人人威望 1 级，所以开局阶段远方陌生统治者之间的送礼、联姻、臣属、朝贡提议、宗教请求等仍会明显减少，名人（曹操、袁绍、董卓等）不受影响；随着威望积累逐步放开。名望多一条判定，AI 候选不会因此变多（候选仍来自 ai_targets），只是更多候选能通过。

## 8. 自定事项（设计稿没写、由我定的）

1. **互动里 3 档不另算 700**：交给引擎外交距离，这样 700 的单位换算与口径差异不会把引擎认为在范围内的人挡掉。固定键 `hd_gx_in_range_trigger` 本身仍按设计判 3 档 700（供他包在互动之外调用）。
2. **0 档补了**：对自己发起、囚犯（双向）、客居者（双向）、宗藩的双向判定。
3. **4 档补了结义 `blood_brother`**（原版关系带 `relation_aliases = { friend }`，按理不应低于挚友）；配偶用 `is_consort_of`，含妾。
4. **3 档补了**：监护/受监护 `guardian`/`ward`、门下 `disciple`/`elder`、谋略师生 `intrigue_mentor`/`intrigue_student` 都算「师生」；**盟友 `is_allied_to` 算 3 档**——否则远方盟友连召唤参战都发不出（召盟、参战等互动原本就查外交距离）。
5. **「相识」的判定**：`potential_friend`、`potential_rival`、`potential_lover`、任一方对另一方握有牵制（`has_hook`）。没算：暗恋 `crush`（单向、半秘密）、旧情 `old_flame`（隐藏关系）、知道对方秘密（会把秘密带进判定）。
6. **失败提示分两句**：2 档「相距太远，交情与声名都不足以通达」、1 档「素无往来，彼此声名不显，相距太远」（12-14 改：2 档现在也可能因接壤或名望而来，所以不再写「交情尚浅」）。3 档超距由引擎自带的「不在外交范围内」提示。
7. **跳过 `hidden = yes` 的互动**（29 个）和调试/测试文件。
8. **作用域用 `scope:actor`**（傀儡行动时是幕后操纵者，不是傀儡本人）。`scope:puppet_or_actor` 在 `use_diplomatic_range` 里是否可用无法确认，`scope:actor` 一定存在。
9. 锚点取不到时判真（不挡）；取不到接收者时两个包装触发器都退回原版行为（防止在缺 recipient 的求值场合每次报错）。
10. 被遮蔽的 mod 同名定义也一并改了（无害，以防加载顺序与我的判断不同）。
11. **接壤用陆上接壤** `character_is_land_realm_neighbor`，不用含跨海的 `character_is_realm_neighbor`（「接壤」按字面）；要算隔海相望，把触发器里这一个词换掉即可。
12. **威望阈值 2/3 级**（协调方口径 3/4 级，依据第 5.1 节下调）。

## 9. 未能静态验证的点（需要进游戏看）

1. **距离单位**：外交距离与 `squared_distance` 同为地图像素是推断（第 5 节）。如果不是，120/350 会整体偏大或偏小。
2. `use_diplomatic_range` 的触发器块里 `scope:actor`、`scope:recipient` 是否都可用：原版只见过 `scope:secondary_actor`、`scope:puppet_or_actor` 的用法，按理 actor/recipient 也在。
3. 引擎是否对 0 档（封臣、廷臣、交战方）本来就不限外交距离：设计稿说「维持原版」，我没有改变引擎这一侧的行为，只是不另加限制。
4. 自定的关系判定触发器在各种人身上是否都不报错：`is_at_war_with`、`is_tributary_of_suzerain_or_above`、`target_is_liege_or_above` 用在无地者身上、`court_owner` 对统治者本人的取值（我用了「双方 court_owner 相同」，若统治者本人的 court_owner 为空，靠 `is_courtier_of` 兜住）。
5. 脚本触发器里 OR 是否短路：锚点写法是 `OR = { AND = { is_landed = yes capital_province ?= { save_temporary_scope_as … } } location ?= { save_temporary_scope_as … } }`。若不短路，有地者的锚点会被所在地覆盖——出征、旅行时距离会按所在地算。
6. 提示文本里用 `[recipient.GetShortUIName]`，只在互动里有 `recipient` 这个作用域；在互动之外用 `hd_gx_range_valid_trigger` 会显示 ERROR（目前没有这种用法）。
7. **被脚本驱动、又被本包加了限制的非隐藏互动**（`run_interaction` / `open_interaction_window` 打开）：远方的流程可能被 120/350 卡住，需要实测，尤其是：
   - 汉晋自有：`hd_fb_ally_propose/joint/merge_interaction`（家族集团同盟）、`hd_petition_vassalage_interaction`（请求归附）、`hd_warlord_offer_vassalization_interaction`、`hd_adv_request_kejiang_interaction`（客将请缨）、`wj_dd_deploy_aid_interaction`、`WJ_peer_grant/revoke_interaction`、`CeLi_taizi`/`FeiChu_taizi`、`SanGong_*`、`celestial_ask_to_switch_movements_interaction`、`send_child_to_examination_interaction`、`imprison_interaction`（WJ_tingyi）；
   - 原版：`offer_tributary_status_interaction`、`exact_tribute_interaction`、`reassert_tributary_interaction`、`mpo_offer_submission_or_ruin`、`offer_confederation_interaction`、`find_elder_interaction`、`break_with_elder`、`censor_find_secrets_interaction`、`excommunicate_interaction`、`declaration_of_repentance_interaction`、`sway_*_to_my_rite_interaction`、`pam_evangelize_personal_tenet_interaction`、`gg_*`、召盟/参战三项、教育三项、`arrange_marriage_interaction`、`ask_for_pardon_interaction`、天朝请求四项等。
   其中多数是封臣/宗藩/盟友之间（0 档、3 档，不受影响），真正可能卡住的是陌生统治者之间的那几个（请求归附、军阀招降、朝贡提议、集团同盟、客将请缨）。
8. 互动菜单里引擎外交距离提示与本包提示同时出现时的排版没看过。
9. `zz_hd_sot_compat_interactions.txt`（学派 mod 兼容，另一会话今天新建、未跟踪）里的 1 个互动也被改了；它不在禁改清单里，按规则一并改。那个会话以后若重写这份文件，要重跑一次生成器把补丁补回来（任何互动文件被别人整份改写后都一样）。

10. **接壤的层级**：原版用 `character_is_realm_neighbor` 判两类：同一领主下相邻封臣（`05_bp2_actions` 遍历 `liege.every_vassal`）和独立邻国（`00_tributarize`、`00_rules`），据此推断它比的是各自的（下级）疆域，跨国相邻的两个封臣之间也成立。陆上版没有原版用例显示层级，推断与之相同。同一领主下的相邻封臣本来就因「同一最高领主」算 2 档，这条主要覆盖不同最高领主的人：两个独立统治者，以及分属两国、边界相邻的封臣。后者是推断，未确认。
11. 威望等级的算法（增量还是门槛）未确认，见第 5.1 节。

## 10. 自查

- 138 个被改文件逐一与改前（mod 文件对照改前备份，新覆盖对照原版源文件）逐行比对：新增或替换的行全部带 `# hd_gx_range`，没有删行；BOM 状态不变；括号配平。新增 1202 行、替换 67 行。
- 撤补丁往返：对全部 mod 互动文件执行撤补丁，结果与改前备份（新覆盖则与原版）**逐字节相同**。
- 重跑生成器：`--check` 报 0 个文件会变。
- `hd_gx_range_triggers.txt` 括号配平（88/88）。
- `tools/hd_loc_hash/check_loc_hash.py` 全量 9 语言冲突 0。
- 文本风格脚本：中英两份 ERROR 0、WARN 0。
- `git diff --stat` 看不到 32 份新覆盖（未跟踪），已另外对照原版核过；`git diff` 里 mod 已有文件的改动混有别的会话未提交的内容，所以核对以改前备份为准。

## 附：被改互动清单（按文件）

完整清单（含原写法、是否生效）在 `tools/hd_gx_range/patched_list.txt`，每次跑生成器自动更新。

| 文件 | 生效/被遮蔽 | 互动（* = 原为显式 yes，† = 原为触发器形式，[遮] = 被后加载的同名定义遮蔽） |
|---|---|---|
| 00_accolade_interactions.txt | 1/0 | make_accolade_into_mercenary_decision |
| 00_adoption.txt | 2/0 | adopt_interaction*, adventurer_adopt_interaction* |
| 00_alliance.txt | 1/5 | call_ally_interaction[遮], negotiate_alliance_interaction[遮], perk_alliance_interaction[遮], join_war_interaction[遮], join_vassal_war_interaction[遮], religious_head_call_to_war_interaction |
| 00_artifact_interactions.txt | 5/3 | gift_artifact_interaction[遮], sell_artifact_interaction, demand_artifact_interaction*[遮], challenge_for_artifact_interaction*[遮], start_stealing_back_artifact, buy_artifact_claim, demand_dynasty_banner_interaction*, destroy_artifact_interaction |
| 00_blackmail_interactions.txt | 1/0 | blackmail_interaction |
| 00_ce1_interactions.txt | 1/0 | ce1_ask_to_promote_legend_interaction |
| 00_character_interactions.txt | 5/0 | offer_vassalization_interaction, offer_fealty_interaction, set_primary_spouse_interaction, grant_independence_interaction, expose_secret_interaction |
| 00_choose_favorite_interaction.txt | 2/0 | choose_favorite_interaction, remove_favorite_interaction |
| 00_court_amenities_interactions.txt | 1/0 | sumptuary_law_debate_interaction |
| 00_courtier_and_guest_interactions.txt | 2/1 | recruit_guest_interaction, kick_from_court_interaction, invite_to_court_interaction[遮] |
| 00_demand_church_succession_interactions.txt | 2/0 | demand_church_succession_interaction, demand_church_succession_religious_head_interaction |
| 00_diarch_interactions.txt | 25/1 | diarch_revoke_title_interaction, diarch_retract_vassal_interaction, diarch_imprison_interaction, diarch_subsidise_crown_authority_interaction, diarch_adjust_bureaucracy_interaction, diarch_legal_meddling_interaction, diarch_syphon_treasury_interaction, diarch_shift_privileges_interaction, diarch_request_imperial_expedition_interaction, diarch_demand_despotate_interaction, diarch_coup_liege_interaction, mulct_vizier_interaction, scapegoat_counterpart_interaction, swing_scales_currency_interaction, diarch_swing_scales_currency_interaction, diarch_entrench_regency_interaction, diarch_regent_appoints_self_co_emperor_interaction, liege_dismiss_temporary_regency_interaction, liege_dismiss_entrenched_regency_interaction, liege_dismiss_vizier_interaction, declare_me_regent_interaction[遮], appoint_vizier_interaction, appoint_junior_emperor_interaction, appoint_co_emperor_interaction, appoint_co_monarch_interaction, overthrow_regent_scheme_interaction |
| 00_dynast_interactions.txt | 6/1 | restore_inheritance_interaction, denounce_interaction, forgive_interaction, call_dynasty_member_to_war_interaction[遮], dynast_claim_title_interaction, dynast_end_dynasty_wars_interaction, dynast_legitimize_bastard_interaction |
| 00_education_interactions.txt | 1/3 | educate_child_interaction[遮], offer_ward_interaction[遮], offer_guardianship_interaction[遮], make_child_learn_language_interaction |
| 00_faction_interactions.txt | 1/0 | force_join_faction_interaction |
| 00_fp3_interactions.txt | 5/0 | fp3_demand_submission_interaction, fp3_request_turkic_invasion_interaction, fp3_change_allegiance, fp3_request_honorary_titles_interaction, fp3_request_house_unity_change_interaction |
| 00_gdp_guelph_ghibelline_interactions.txt | 10/0 | gg_compromise_interaction, gg_invite_guelph_exiles_interaction, gg_invite_ghibelline_exiles_interaction, gg_recruit_partisan_interaction, gg_banish_guelph_ghibelline_family_interaction, start_gg_switch_sides_interaction, start_gg_claim_leadership_interaction, start_gg_align_undecided_interaction, start_gg_replace_ruler_interaction, join_lombard_league_interaction |
| 00_grant_titles_interaction.txt | 2/0 | grant_titles_interaction, grant_governorship_interaction |
| 00_heir.txt | 1/0 | designate_heir_interaction |
| 00_house_head_interactions.txt | 3/1 | call_house_member_to_war_interaction[遮], legitimize_bastard_interaction, accuse_of_decandence_interaction, extoll_virtuousness_interaction |
| 00_marriage_interactions.txt | 4/2 | arrange_marriage_interaction†[遮], marry_off_interaction[遮], make_concubine_interaction, find_concubine, offer_concubine, elope_interaction |
| 00_modifiy_vassal_contract.txt | 9/3 | liege_modify_vassal_contract_interaction, vassal_modify_vassal_contract_interaction, ai_only_liege_modify_vassal_contract_interaction, ai_only_liege_modify_vassal_contract_admin_province_interaction[遮], ai_only_vassal_modify_vassal_contract_interaction, admin_liege_modify_vassal_contract_interaction[遮], admin_vassal_modify_vassal_contract_interaction[遮], nomad_liege_modify_vassal_contract_interaction, nomad_vassal_modify_vassal_contract_interaction, suzerain_modify_tributary_contract_interaction, subject_modify_tributary_contract_interaction, ai_only_hegemonic_tributary_modify_tributary_contract_interaction |
| 00_mongol_interactions.txt | 1/0 | mongol_demand_subjugation_interaction* |
| 00_perk_interactions.txt | 3/1 | fabricate_hook_interaction[遮], demand_payment_interaction*, buy_claim_interaction, challenge_to_single_combat_interaction |
| 00_poetry_interactions.txt | 1/0 | send_poem_interaction |
| 00_prison_interactions.txt | 8/2 | imprison_interaction[遮], move_to_dungeon_interaction, move_to_house_arrest_interaction, release_from_prison_interaction[遮], execute_prisoner_interaction, torture_interaction, castrate_interaction, blind_interaction, prison_break_contract_interaction, systematically_maim_character_interaction |
| 00_puppet_interactions.txt | 3/0 | make_clerical_puppet_interaction, make_external_ruler_puppet_interaction, fire_puppet_interaction |
| 00_religious_interactions.txt | 30/0 | ask_for_conversion_courtier_interaction, demand_conversion_interaction, demand_conversion_vassal_ruler_interaction, demand_conversion_player_ruler_interaction, demand_conversion_minister_rites_interaction, convert_to_religion_interaction, convert_to_religion_adventurer_interaction, convert_at_war_interaction, seek_indulgences_interaction, declaration_of_repentance_interaction, excommunicate_interaction, lift_excommunication_interaction, request_excommunication_interaction, send_to_holy_order_interaction, take_vows_interaction, temporal_condemnation_interaction, host_honored_guest_interaction, hof_ask_for_gold_interaction, hof_ask_for_claim_interaction, select_ghw_beneficiary_interaction, sun_trial_interaction, literalist_debate_interaction, attempt_conversion_of_local_ruler_interaction, revel_in_pain_interaction*, exaltation_of_pain_wound_courtier_interaction, debug_force_next_realm_priest_interaction, take_monastic_vows_interaction, monastic_donation_interaction, lease_title_to_existing_monastic_order_interaction, offer_bedside_support_interaction |
| 00_revoke_title_interaction.txt | 1/0 | revoke_title_interaction |
| 00_scheme_interactions.txt | 7/1 | start_murder_interaction, start_abduct, befriend_interaction, seduce_interaction, court_interaction, sway_interaction, learn_language_interaction, study_faith_interaction[遮] |
| 00_tradition_interactions.txt | 1/1 | spar_with_knight_interaction[遮], appoint_podesta_interaction |
| 00_trait_interactions.txt | 5/0 | abandon_hook_interaction, dismiss_strong_hook_interaction, dismiss_weak_hook_interaction, force_duel_criminals_interaction, force_duel_anyone_interaction |
| 00_tribal_interactions.txt | 1/1 | support_feudalize_tribal_holding_interaction[遮], turn_subject_into_mandala_interaction |
| 00_tributary_interactions.txt | 9/2 | become_tributary_interaction, demand_tributary_interaction, release_tributary_interaction, release_as_tributary_interaction, exact_tribute_interaction, exact_tribute_player_interaction, offer_courtier_interaction[遮], demand_courtier_interaction[遮], demand_concubine_interaction, offer_tributary_status_interaction, reassert_tributary_interaction |
| 00_vassal_interactions.txt | 10/3 | grant_vassal_interaction, retract_vassal_interaction[遮], start_independence_faction_interaction, join_independence_faction_interaction, force_onto_council, stop_attacker_vassal_war_interaction, stop_defender_vassal_war_interaction, ask_for_pardon_interaction[遮], pardon_interaction, vassal_claim_liege_title_interaction, give_vassal_directive_interaction, request_court_position[遮], grant_court_position |
| 00_war.txt | 1/0 | declare_war_interaction |
| 00_witch_interactions.txt | 2/0 | convert_to_witchcraft_interaction, reveal_as_witch_interaction |
| 01_fp1_interactions.txt | 4/0 | designate_gruesome_festivals_sacrifice_interaction, remove_designated_gruesome_festivals_sacrifice_interaction, challenge_to_trial_by_combat_interaction, designate_shieldmaiden_interaction |
| 01_puppet_interactions.txt | 2/0 | request_elevation_interaction, request_clerical_elector_title_interaction |
| 02_ep1_interactions.txt | 2/0 | fund_inspiration_interaction, indebt_guest_interaction |
| 03_fp2_interactions.txt | 2/10 | share_known_secrets_interaction[遮], propose_best_friendship_interaction[遮], reaffirm_best_friendship_interaction[遮], synergise_friendship_interaction[遮], challenge_to_2p_chess_interaction, purchase_truce_interaction[遮], incite_revolts_interaction[遮], contract_assistance_interaction[遮], request_contract_assistance_interaction[遮], enforce_truce_interaction[遮], bargain_fealty_interaction[遮], invite_foreign_ruler_to |
| 05_bp2_interactions.txt | 6/0 | offer_hostage_interaction, demand_hostage_interaction, exchange_hostage_interaction, return_hostage_interaction, recall_hostage_interaction, influence_child_personality_interaction |
| 06_ep3_interactions.txt | 22/4 | influence_candidacy_interaction, request_appointment_support[遮], demand_admin_interaction, contest_appointment_interaction, request_council_interaction[遮], transfer_county_interaction, castrate_child_interaction, offer_eunuch_interaction, cabinet_of_curiosities_interaction, acknowledge_governor_interaction, boost_efficiency_interaction, damage_efficiency_interaction, governor_removal_interaction, force_governor_removal_interaction, force_step_down_interaction, request_governorship_interaction[遮], noble_family_adoption_interaction*, request_raid_remit_interaction*, request_co_emperor_interaction, frontier_influence_war_interaction, house_head_request_interaction[遮], ep3_hof_ask_for_influence_interaction, ep3_join_faction_war_interaction, ep3_switch_faction_war_sides_interaction, ep3_governor_request_war_permission_interaction, ep3_mass_arrests_interaction |
| 06_ep3_laamp_interactions.txt | 16/0 | purchase_land_interaction, request_laamp_invasion_sponsorship_interaction*, negotiate_settlement_interaction, trade_oath_interaction, pawn_gear_interaction, contact_list_request_interaction, seize_realm_interaction, reinforce_soldiers_interaction, hire_laamp_mercenaries_interaction, refill_maa_interaction, evict_adventurer_interaction, procure_estate_interaction, request_laamp_legitimist_support*, task_contract_train_knight_interaction, laamp_war_change_sides_interaction, laamp_leave_war_interaction |
| 06_ep3_scheme_interactions.txt | 8/6 | start_slander_interaction[遮], start_promote_interaction[遮], start_generate_claim_interaction, start_challenge_status_interaction[遮], start_expand_power_base_interaction[遮], start_depose_interaction[遮], start_foster_legitimacy_interaction, start_damage_legitimacy_interaction, start_dispute_border_interaction, start_subsume_province_interaction, start_found_despotate_interaction, start_raid_estate_interaction, start_teach_governor_interaction[遮], start_ingratiate_family_interaction |
| 09_mpo_interactions.txt | 18/0 | offer_confederation_interaction, promote_divergent_or_hybrid_culture_interaction, inspire_conversion_interaction, mpo_interaction_grant_paiza, mpo_interaction_ask_for_paiza, mpo_interaction_leverage_khan_authority, interrogate_interaction, steal_herd_interaction, mpo_ask_for_herd_interaction, mpo_demand_obedience_interaction, influence_child_commander_interaction, mpo_make_blood_brother, mpo_retrieve_land_from_herder_interaction, mpo_vassal_to_tributary_interaction, mpo_gift_herd_interaction, mpo_offer_submission_or_ruin, mpo_negotiate_obedience_interaction, join_confederation_interaction |
| 10_tgp_interactions.txt | 18/10 | celestial_siphon_treasury_interaction, celestial_demand_treasury_interaction[遮], celestial_give_treasury_interaction[遮], request_mentoring_interaction[遮], change_career_path_for_family_member_interaction, send_child_to_examination_interaction[遮], celestial_ask_to_switch_movements_interaction[遮], influence_meritorious_career_interaction, celestial_request_treasury_interaction[遮], celestial_request_commander_interaction[遮], celestial_request_examination_support_interaction[遮], celestial_send_military_aid_interaction[遮], set_favored_minister_interaction, celestial_movement_power_promote_interaction, celestial_movement_power_slander_interaction, break_with_disciple, break_with_elder, find_elder_interaction, celestial_request_elders_support_interaction[遮], tgp_mandala_send_missionary_interaction, force_abdication_interaction, coup_ceremonial_liege_interaction, diarch_set_own_mandate_interaction, diarch_train_knight_interaction, landless_admin_switch_non_admin_top_liege_interaction, censor_find_secrets_interaction, celestial_extinguish_noble_family_interaction, pay_treasury_debt_interaction |
| 11_gdp_merchant_interactions.txt | 28/0 | merchant_patron_request_interaction, patron_request_interaction, merchant_purchase_land_interaction, merchant_request_land_purchase_permission_interaction, merchant_join_republic_interaction, merchant_procure_estate_interaction, demand_repayment_interaction, sell_loan_interaction, sponsor_war_interaction, request_trade_monopoly_for_character_interaction, grant_merchant_charter_interaction, request_merchant_charter_interaction, revoke_merchant_charter_interaction, put_on_notice_interaction, leverage_charter_authority_interaction, drive_them_hard_interaction, commission_trade_route_interaction, gdp_merchant_seize_realm_call_debtor_interaction, merge_company_interaction, company_commission_inspiration_interaction, start_hostile_takeover_interaction, share_market_insights_interaction, steal_market_insights_interaction, evict_merchant_interaction, request_toll_exception_interaction, revoke_toll_exception_interaction, grant_toll_exception_interaction, share_market_competitiveness_interaction |
| 11_gdp_trade_scheme_interactions.txt | 1/0 | start_gdp_disrupt_trade_routes_interaction |
| WJ_bizhao_request_interaction.txt | 1/0 | wj_request_bizhao_interaction |
| WJ_child_exam_hide_interaction.txt | 1/0 | send_child_to_examination_interaction |
| WJ_conquest_interactions.txt | 1/0 | WJ_conquest_commission_interaction |
| WJ_district_aid_interactions.txt | 3/0 | wj_dd_request_aid_interaction, wj_dd_pardon_interaction, wj_dd_request_pardon_interaction |
| WJ_district_command_interactions.txt | 4/0 | wj_dd_order_force_interaction, wj_dd_order_justice_interaction, wj_dd_order_self_interaction, wj_dd_order_execute_interaction |
| WJ_district_expansion_interactions.txt | 3/0 | wj_dd_petition_create_ai, wj_dd_petition_expand_ai, wj_dd_qinwang_interaction |
| WJ_district_interactions.txt | 3/0 | wj_dd_create_interaction, wj_dd_withdraw_interaction, wj_dd_promote_interaction |
| WJ_district_justice_interactions.txt | 1/0 | wj_dd_justice_detain_interaction |
| WJ_district_war_interactions.txt | 2/0 | wj_dd_deploy_aid_interaction, wj_dd_join_wars_01 |
| WJ_harem_interactions.txt | 5/0 | SanGong_CeliHuanghou_interaction, SanGong_divorce_character_interaction, WJ_harem_rank_interaction, QianSan_chuGong_interaction, SanGong_ShiQin |
| WJ_huangdi_zhaoshu_interactions.txt | 1/0 | wj_huangdi_zhaoshu_interaction* |
| WJ_kaoke_request_interactions.txt | 1/0 | wj_kaoke_request_interaction |
| WJ_mufu_party_interaction.txt | 1/0 | celestial_ask_to_switch_movements_interaction |
| WJ_office_roads_interactions.txt | 5/0 | wj_xiaolian_interaction, wj_request_xiaolian_interaction, wj_maocai_interaction, wj_request_maocai_interaction, wj_bizhao_interaction |
| WJ_peerage_interactions.txt | 4/0 | WJ_peer_grant_interaction, WJ_peer_revoke_interaction, WJ_royal_peer_grant_interaction, WJ_royal_peer_revoke_interaction |
| WJ_real_fief_interactions.txt | 3/0 | WJ_fief_designate_duke_heir_interaction, WJ_fief_designate_king_heir_interaction, WJ_fief_dismiss_heir_interaction |
| WJ_tenure_interactions.txt | 1/0 | WJ_tenure_revoke_interaction |
| WJ_tianjia_royal_interactions.txt | 2/0 | CeLi_taizi_interaction, FeiChu_taizi_interaction |
| WJ_tingyi_character_entry_interactions.txt | 1/0 | WJ_ty_character_memorial_interaction |
| WJ_tingyi_interactions.txt | 3/0 | WJ_ty_route_pardon_interaction, WJ_ty_route_request_pardon_interaction, imprison_interaction |
| clerical_chastity_interaction.txt | 1/0 | request_clerical_chastity_interaction* |
| demand_child_as_monk_interaction.txt | 1/0 | demand_child_as_monk_interaction* |
| gdp_burgher_interactions.txt | 1/0 | agitate_civic_unrest_interaction |
| gdp_merchant_sponsor_construction_interaction.txt | 1/0 | merchant_sponsor_construction_interaction |
| gdp_republic_interactions.txt | 29/3 | ask_for_permission_to_found_republic_interaction, grant_free_city_status_interaction, revoke_free_city_status_interaction, gdp_republic_aquire_land_interaction, invite_to_trade_league_interaction, request_trade_league_membership_interaction, remove_from_trade_league_interaction, request_league_leadership_interaction, gdp_pay_off_debt_for_hook_interaction, gdp_request_trade_support_interaction, gdp_trade_post_solicit_alliance_interaction, gdp_petition_governorate_interaction, gdp_republic_promote_for_title_interaction, gdp_incite_unrest_start_interaction, gdp_sway_to_approve_decree_interaction, secure_assembly_vote_interaction, gdp_republic_appoint_senator_interaction, gdp_republic_revoke_senator_interaction, revoke_trade_post_interaction, dismantle_trade_post_interaction[遮], oust_trade_post_interaction[遮], start_patrician_promote_interaction, start_patrician_slander_interaction, start_patrician_find_secrets_interaction, gdp_indict_before_assembly_interaction, request_trade_post_interaction[遮], request_trade_monopoly_for_republic_interaction, request_trade_monopoly_for_trade_league_interaction, rescind_trade_monopoly_interaction, expel_rival_leagues_interaction, gdp_republic_request_patrician_support_interaction, gdp_invite_to_republic_interaction |
| hd_adv_interactions.txt | 7/0 | hd_adv_offer_laamp_invasion_sponsorship_interaction*, hd_adv_challenge_for_dominance_interaction, hd_adv_offer_contract, hd_adv_cancel_contract, hd_adv_invite_adventurer, hd_adv_offer_laamp_legitimist_support*, hd_adv_offer_to_merge_camps* |
| hd_adv_kejiang_interactions.txt | 5/0 | hd_adv_take_kejiang_interaction, hd_adv_dismiss_kejiang_interaction, hd_adv_call_kejiang_to_war_interaction, hd_adv_gift_maa_interaction, hd_adv_request_kejiang_interaction* |
| hd_adv_scheme_interactions.txt | 1/0 | hd_adv_start_raid_camp_interaction* |
| hd_court_counter_interactions.txt | 1/0 | hd_court_suborn_interaction |
| hd_court_dudu_interactions.txt | 1/0 | hd_court_dudu_grant_claim_interaction |
| hd_court_privilege_interactions.txt | 6/0 | hd_court_grant_rank_interaction, hd_court_yaoling_interaction, hd_court_order_campaign_interaction, hd_court_demand_tribute_interaction, hd_court_request_campaign_interaction, hd_court_return_land_interaction |
| hd_dc_kit_cha_interactions.txt | 2/0 | hd_dc_cha_buy_claim_interaction, hd_dc_cha_request_incursion_interaction* |
| hd_dc_kit_col_interactions.txt | 2/0 | hd_dc_col_amnesty_rebels_interaction, hd_dc_col_authorize_militia_interaction |
| hd_dc_kit_exp_interactions.txt | 1/0 | hd_dc_exp_investiture_interaction |
| hd_dc_kit_independence_interactions.txt | 1/0 | hd_dc_demand_independence_interaction |
| hd_dc_kit_sta_interactions.txt | 4/0 | hd_dc_sta_cede_land_interaction, hd_dc_sta_incite_independence_interaction, hd_dc_sta_incite_defection_interaction, hd_dc_sta_incite_faction_interaction |
| hd_dc_kit_ten_interactions.txt | 2/0 | hd_dc_ten_start_impeach_interaction, hd_dc_ten_qingjunce_interaction |
| hd_dc_royal_support_interactions.txt | 1/0 | hd_dc_request_royal_support_interaction* |
| hd_fb_action_interactions.txt | 4/0 | hd_fb_act_pingji_interaction, hd_fb_act_baoju_interaction, hd_fb_act_gongbi_interaction, hd_fb_act_daya_interaction |
| hd_fb_ally_interactions.txt | 4/0 | hd_fb_ally_propose_interaction, hd_fb_ally_joint_interaction, hd_fb_ally_betray_interaction, hd_fb_ally_merge_interaction |
| hd_fb_court_interactions.txt | 1/0 | hd_fb_court_demand_loyalty_interaction |
| hd_fb_interactions.txt | 2/0 | hd_fb_declare_rival_interaction, hd_fb_make_peace_interaction |
| hd_fb_plot_interactions.txt | 2/0 | hd_fb_plot_wajiao_interaction, hd_fb_plot_lijian_interaction |
| hd_fb_ruler_interactions.txt | 3/0 | hd_fb_ruler_fuzhi_interaction, hd_fb_ruler_chajin_interaction, hd_fb_ruler_release_interaction |
| hd_refill_maa_gold_interactions.txt | 1/0 | hd_refill_maa_gold_interaction |
| hd_warlord_interactions.txt | 1/0 | hd_warlord_revoke_interaction |
| hd_yz_interactions.txt | 2/0 | hd_yz_expedition_interaction, hd_yz_request_expedition_interaction |
| kuzhu_AUH_admin_governor_interactions.txt | 1/0 | kuzhu_demand_follow_vassal_admin_interaction |
| pam_interactions.txt | 42/0 | designate_theocratic_heir_interaction, filial_piety_request_child_gold_interaction*, increase_theocratic_heir_candidacy, influence_clerical_candidacy_interaction, influence_head_of_faith_candidacy_interaction, request_realm_priest_replacement_interaction, sway_courtier_to_my_rite_interaction, sway_vassal_to_my_rite_interaction*, sway_ruler_to_my_rite_interaction*, pam_sway_schism_stance_interaction*, request_court_chaplain_cardinalate_interaction, destroy_cardinalate_interaction, give_cardinal_order_interaction†, request_legitimacy_interaction*, strengthen_claim_interaction*, sell_claim_interaction*, gift_claim_interaction*, ecclesiastic_grant_claim_interaction*, buy_ecclesiastical_title_interaction*, ecclesiastic_transfer_land_interaction*, create_new_ecclesiastical_title_interaction*, expand_ecclesiastical_title_interaction*, split_ecclesiastical_title_interaction*, merge_new_ecclesiastical_title_interaction*, replace_ecclesiastical_title_holder_interaction*, grant_ecclesiastical_title_interaction*, petition_antipope_indulgences_interaction, petition_antipope_gold_interaction, influence_papal_vote_interaction*, increase_papabile_score_interaction, pam_evangelize_personal_tenet_interaction*, pam_reaffirm_doctrine_interaction*, request_enforce_succession_interaction*, request_ecclesiastical_treasury_interaction*, pam_ask_subordinates_for_gold_interaction*, ecclesiastic_consecrate_kingdom_interaction, ecclesiastical_bestow_title_interaction, request_unformed_title_interaction*, ecclesiastical_de_jure_shifting_interaction*, ecclesiastical_de_jure_shifting_grant_interaction*, pam_give_holy_myron_interaction, pam_destroy_monastic_order_interaction |
| sanctify_artifact_interaction.txt | 2/0 | sanctify_artifact_interaction, sanctify_artifact_hof_interaction |
| situation_interaction.txt | 1/0 | demand_faction_switch* |
| spiritual_counsel_interaction.txt | 1/0 | spiritual_counsel_interaction* |
| tgp_east_asia_interactions.txt | 5/0 | start_disbelieve_mandala_interaction, start_coerce_tributary_interaction, start_coerce_contribution_interaction, start_leverage_contribution_interaction, decommission_mandala_temple_interaction |
| zz_WJ_admin_contract_interactions.txt | 3/0 | admin_liege_modify_vassal_contract_interaction, admin_vassal_modify_vassal_contract_interaction, ai_only_liege_modify_vassal_contract_admin_province_interaction |
| zz_dm_compat_ep3_political_interactions.txt | 5/0 | start_slander_interaction, start_promote_interaction, start_challenge_status_interaction, start_expand_power_base_interaction, start_depose_interaction |
| zz_dm_compat_perk_interactions.txt | 1/0 | fabricate_hook_interaction |
| zz_dm_obedience_tributary_interactions.txt | 1/0 | demand_courtier_interaction |
| zz_hd_confederation_interactions.txt | 4/0 | hd_offer_defensive_league_interaction, hd_demand_defensive_league_vote_interaction, hd_call_defensive_league_to_war_interaction, hd_join_defensive_league_interaction |
| zz_hd_dc_kit_cha_fp2_interactions.txt | 3/0 | contract_assistance_interaction, request_contract_assistance_interaction, bargain_fealty_interaction |
| zz_hd_dc_kit_sta_fp2_interactions.txt | 2/0 | incite_revolts_interaction, purchase_truce_interaction |
| zz_hd_holding_reform_interactions.txt | 1/0 | support_feudalize_tribal_holding_interaction |
| zz_hd_lz_p3_interactions.txt | 3/0 | hd_lz_p3_zhaofu_interaction, hd_lz_p3_lalong_interaction, hd_lz_p3_qiuyuan_interaction |
| zz_hd_restored_vanilla_interactions.txt | 2/0 | study_faith_interaction, purchase_sacred_land_interaction |
| zz_hd_sot_compat_interactions.txt | 1/0 | hd_sot_compat_libo_shi_interaction |
| zz_hd_wubao_interactions.txt | 2/0 | hd_wubao_raze_interaction, hd_wubao_dismantle_interaction |
| zz_hd_wubao_vanilla_tp_interactions.txt | 3/0 | dismantle_trade_post_interaction, oust_trade_post_interaction, request_trade_post_interaction |
| zz_hd_yiguan_interactions.txt | 6/0 | hd_yiguan_request_funding_interaction*, hd_yiguan_offer_funding_interaction*, hd_yiguan_request_qiaozhi_interaction, hd_yiguan_grant_qiaozhi_interaction, hd_yiguan_qiaowu_marriage_interaction*, hd_yiguan_request_office_interaction* |
| zz_sworn_brotherhood_interaction.txt | 1/0 | sworn_brotherhood_interaction |
| zzzz_WJ_district_acceptance_00_alliance.txt | 5/0 | call_ally_interaction, join_vassal_war_interaction, join_war_interaction, negotiate_alliance_interaction, perk_alliance_interaction |
| zzzz_WJ_district_acceptance_00_artifact_interactions.txt | 3/0 | challenge_for_artifact_interaction*, demand_artifact_interaction*, gift_artifact_interaction |
| zzzz_WJ_district_acceptance_00_courtier_and_guest_interactions.txt | 1/0 | invite_to_court_interaction |
| zzzz_WJ_district_acceptance_00_dynast_interactions.txt | 1/0 | call_dynasty_member_to_war_interaction |
| zzzz_WJ_district_acceptance_00_education_interactions.txt | 3/0 | educate_child_interaction, offer_guardianship_interaction, offer_ward_interaction |
| zzzz_WJ_district_acceptance_00_gift.txt | 1/0 | gift_interaction |
| zzzz_WJ_district_acceptance_00_house_head_interactions.txt | 1/0 | call_house_member_to_war_interaction |
| zzzz_WJ_district_acceptance_00_invite_to_activity.txt | 1/0 | invite_to_activity_interaction |
| zzzz_WJ_district_acceptance_00_marriage_interactions.txt | 2/0 | arrange_marriage_interaction†, marry_off_interaction |
| zzzz_WJ_district_acceptance_00_prison_interactions.txt | 1/0 | release_from_prison_interaction |
| zzzz_WJ_district_acceptance_00_tradition_interactions.txt | 1/0 | spar_with_knight_interaction |
| zzzz_WJ_district_acceptance_00_tributary_interactions.txt | 1/0 | offer_courtier_interaction |
| zzzz_WJ_district_acceptance_00_vassal_interactions.txt | 3/0 | ask_for_pardon_interaction, request_court_position, retract_vassal_interaction |
| zzzz_WJ_district_acceptance_03_fp2_interactions.txt | 5/0 | enforce_truce_interaction, propose_best_friendship_interaction, reaffirm_best_friendship_interaction, share_known_secrets_interaction, synergise_friendship_interaction |
| zzzz_WJ_district_acceptance_06_ep3_interactions.txt | 4/0 | house_head_request_interaction, request_appointment_support, request_council_interaction, request_governorship_interaction |
| zzzz_WJ_district_acceptance_06_ep3_scheme_interactions.txt | 1/0 | start_teach_governor_interaction |
| zzzz_WJ_district_acceptance_10_tgp_interactions.txt | 7/0 | celestial_demand_treasury_interaction, celestial_give_treasury_interaction, celestial_request_commander_interaction, celestial_request_elders_support_interaction, celestial_request_examination_support_interaction, celestial_request_treasury_interaction, request_mentoring_interaction |
| zzzz_WJ_district_native_aid_interactions.txt | 2/0 | celestial_request_military_aid_interaction, celestial_send_military_aid_interaction |
| zzzzz_WJ_regency_and_capital_interactions.txt | 2/0 | declare_me_regent_interaction, WJ_grant_capital_titles_interaction |
| zzzzzz_hd_petition_interactions.txt | 1/0 | hd_petition_vassalage_interaction |
| zzzzzz_hd_submission_interactions.txt | 1/0 | hd_warlord_offer_vassalization_interaction |
