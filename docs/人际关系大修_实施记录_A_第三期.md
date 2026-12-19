# 人际关系大修 实施记录·包 A 第三期：亲信的主动结成（2026-12-19）

范围：让 AI 主动招募亲信（主求贤）、主动成为某人的亲信（士择主），并给两边各一套可读的倾向。
状态：**未进游戏测试，未提交**。只做了静态核对（括号配平、BOM/换行/缩进、本地化行格式、键引用对照、新键之间及与 hd_qx 旧键的哈希比对）。

## 0. 动手前的现状

| 途径 | 现状 | 缺口 |
|---|---|---|
| 自然养成（`hd_qx_yearly_pulse`） | 郡级以上 AI 统治者每年 20% 掷骰，按固定权重抽一名好感 60/30 的下属直接结成 | 不看恩主的性情与处境；县级统治者、冒险者没有；下属一侧没有意愿 |
| 「引为亲信」互动 | AI 只对玩家封臣发起，对 AI 下属 `factor = 0` | AI 之间不用 |
| 下属主动 | 没有 | 没有「成为某人亲信」的入口，玩家身为封臣也无从开口 |
| 第二期（`hd_qx_ai_*`） | 结成之后的行为：归主、弃官、带地归附、随主流亡、赎主、进谏 | 不涉及结成 |

## 1. 设计

两个方向共用一套关系（`hd_qx_qinxin` / `hd_qx_zhu`）和同一个结成效果 `hd_qx_form_effect`，仍是秘密关系，AI 之间结成不发任何通知。

- **主求贤**：AI 恩主按「招募倾向」掷骰，从自己的廷臣与直属封臣里挑人，经 `run_interaction` 发起现成的「引为亲信」。成否看该互动的条件与 `ai_accept`。
- **士择主**：新互动「委质效命」（`hd_qx_touxiao_interaction`），下属对自己的主君发起。恩主按「感召」掷骰，中了之后由投效意愿够高的一名 AI 下属经 `run_interaction` 发起。恩主是 AI 时由 `ai_accept` 决定，是玩家时收到来函。玩家身为封臣也可以自己点。

为什么走 `run_interaction` 而不是脚本直接结成：条件和接受度只写在互动一处，AI 与玩家守同一套规矩；玩家在互动界面能看到每一项倾向的加减；对象是玩家时自然变成一封可拒绝的来函。写法照原版 `yearly_on_actions.txt` 的加冕涂油请求（`is_character_interaction_valid` 把关 + `run_interaction = { ... send_threshold = maybe }`）。
为什么不用互动自带的 AI：廷臣不是统治者，不跑互动 AI；脉冲只在恩主一侧起头，只扫他自己的廷臣和直属封臣，与自然养成同一口径，不做全人口扫描。

### 1.1 倾向数值（`common/script_values/hd_qx_seek_values.txt`）

**招募倾向 `hd_qx_seek_zhaomu_value`（恩主，0~100，基础 20）**

| 来源 | 加减 |
|---|---|
| AI 性格数值 | 社交性 ×0.2、同情心 ×0.1、荣誉感 ×0.1 |
| 轻信 / 多疑 | +15 / -30 |
| 慷慨、公正 | +10、+5 |
| 野心勃勃（培植私人） | +10 |
| 傲慢；专断、冷酷或虐待狂 | -10；-10 |
| 无地冒险者 / 独立统治者 | +20 / +5 |
| 正在交战 | +10 |
| 有摄政或共治在位（权柄旁落） | +10 |
| 有派系针对自己 | +10 |
| 尚无一名亲信 | +10 |

年度主动招募概率 = 倾向 ×0.4（上限 40%），县级及以下统治者再减半。开战后的那一次 = 倾向 ×0.8（上限 60%）。
中性的郡守、尚无亲信：倾向 30，每年 12%。多疑者倾向大致归零，不会主动招募，只能等别人来投或走自然养成。

**想要的亲信人数 `hd_qx_seek_desired_value`（只管 AI 的意愿，关系本身仍不设上限，玩家不受限）**

县级及以下 1，郡级 2，州（王国级）3，帝国级及以上 4，冒险者 2；合群或轻信 +1，多疑或害羞 -1（最低 0）。
满了之后：AI 不再主动招募；别人来投时接受度每超一人 -25。

**感召 `hd_qx_seek_ganzhao_value`（恩主，每年有下属动念投效的概率 %，1~30，基础 6）**

威望等级 ×2；外交 16 以上 +3；慷慨、公正、合群、慈悲之一 +4；专断、冷酷、虐待狂、多疑之一 -4；冒险者 +6；交战中 +3。

**投效倾向 `hd_qx_seek_touxiao_value`（下属，0~100，基础 25）**

| 来源 | 加减 |
|---|---|
| AI 性格数值 | 荣誉感 ×0.2、胆量 ×-0.1 |
| 忠诚 | +30 |
| 谦卑或安于现状；轻信 | +10；+10 |
| 野心勃勃 / 傲慢 / 多疑 | -25 / -20 / -20 |
| 狡诈或多变 | -15 |
| 非统治者 | +10 |
| 郡级以上 / 州（王国级）以上的统治者 | -10 / -25 |
| 出身寒微 | +10 |

**情分 `hd_qx_seek_pair_value`（下属对某位恩主，下限 0）**

双向好感分档（下属对恩主 30/50/70/90 → 8/15/22/30；恩主对下属 20/40/60/80 → 6/12/18/24）；挚友 +40、朋友 +20；结义 +40；世交 +10；师生 +15；带「托孤旧臣」好感 +15；同家族 +10（否则同属一个家族同盟 +8）；同文化 +5、文化传承不同 -10；任其内阁 +10、任其骑士 +10；任一项能力或武力 16 以上 +8、22 以上 +16；对恩主的头衔握有宣称 -40。

**投效意愿** = 投效倾向 + 情分 ×0.5，达到 50 才会开口（刚受封时 40）。
忠诚的无地廷臣（65）无须情分就够；中性的无地廷臣（35）要情分 30，例如好感 50/40 再加任内阁；野心勃勃的郡守（0）要情分 100，几乎只有挚友才行。

### 1.2 互动里的倾向

「委质效命」的 `ai_accept`（恩主答不答应）：基础 -20；恩主对来人的好感 ×0.5；恩主的性情与处境 =（招募倾向 - 30），限 -30~+30；来人忠诚 +20、是朋友 +30、是挚友 +60、任内阁或骑士 +10、才具出众 +10（冠绝 +20）；来人野心勃勃、狡诈或多变 -20；来人觊觎其头衔 -50；亲信已众 -25 起。
门槛：恩主对来人好感至少 30，且来人是其朋友、内阁、骑士、封臣之一，或恩主对来人好感至少 60。被回绝：来人对恩主 -10（五年衰减）。冷却五年。

「引为亲信」的 `ai_accept` 新增四项（下属答不答应；原有的忠诚、朋友、野心/傲慢不动）：安于现状、谦卑或轻信 +15；多疑、狡诈或多变 -20；州（王国级）以上的统治者 -20；对恩主的头衔握有宣称 -50。

### 1.3 触发时机（`common/on_action/hd_qx_seek_on_actions.txt`）

都先判开局闸门 `hd_gx_live`。

| 时机 | 做什么 |
|---|---|
| `yearly_playable_pulse`（含冒险者） | 按感召掷骰 → 士择主（恩主可以是玩家）；AI 且未满所想之数时按招募概率掷骰 → 主求贤 |
| `on_war_started` | 交战双方的 AI 主帅未满所想之数：5~20 天后按战时概率再试一次主求贤；一年防重入旗标 |
| `on_title_gain`（`granted`） | AI 受封者 25% 动念，10~30 天后若意愿达 40 则向封赏者委质；护栏同包 C（受封者此时须是封赏者的封臣）；一年旗标 |

AI 不主动与父母、子女、配偶结主从（`hd_qx_seek_not_immediate_kin_trigger`），兄弟与宗亲不限；玩家用互动不受此限。

## 2. 文件

新建（UTF-8 带 BOM，LF）：

| 文件 | 内容 |
|---|---|
| `common/script_values/hd_qx_seek_values.txt` | 全部倾向数值与可调常数 |
| `common/scripted_triggers/hd_qx_seek_triggers.txt` | 恩主可参与、是否还想添人、至亲排除、AI 候选粗筛、才具、难测、宣称、开战检查 |
| `common/scripted_effects/hd_qx_seek_effects.txt` | `hd_qx_seek_zhaomu_effect`、`hd_qx_seek_touxiao_effect` |
| `common/on_action/hd_qx_seek_on_actions.txt` | 年度、开战、受封三个挂点及两个排期 on_action |
| `common/character_interactions/hd_qx_seek_interactions.txt` | 「委质效命」`hd_qx_touxiao_interaction` |
| `common/opinion_modifiers/hd_qx_seek_opinions.txt` | `hd_qx_jujue_opinion` |
| `localization/simp_chinese/hd_qx_seek_l_simp_chinese.yml` | 20 键 |
| `localization/english/zz_tr_hd_qx_seek_l_english.yml` | 同上 20 键 |

修改（两处均已由 boki 于 12-19 定案采纳）：

| 文件 | 改动 | 取舍 |
|---|---|---|
| `common/character_interactions/hd_qx_interactions.txt` | `is_shown` 的发起者由「有地」放宽到「有地或无地冒险者」；`ai_accept` 加四项下属倾向；文件头加一行说明 | 已采纳 |
| `common/on_action/hd_qx_on_actions.txt` | 自然养成的 `chance = 20` 改读 `hd_qx_seek_natural_chance_value`（AI 亲信已满所想之数后降到 5，玩家恒 20） | 已采纳 |

没碰：`hd_qx_ai_*`、`hd_gx_*`、各互动的距离行。新互动的对象只有自己的主君（0 档），文件名以 `hd_qx_` 开头，`tools/hd_gx_range` 的生成器按前缀跳过。没有新增头衔、变量；新增状态只有两个一年期人物旗标（`hd_qx_seek_war_cd`、`hd_qx_seek_grant_cd`）。

## 3. 未验证点

1. `run_interaction` 对 AI 接收方的行为按原版用法推断：会答应就当即执行，不答应无事发生，接收方是玩家则发函。发起者是廷臣（非统治者）时是否照常，未实测。
2. `run_interaction` 是否检查互动的 `is_shown` 未确认。脉冲的候选人本来就取自恩主的廷臣与封臣，只有「发起者有地」那一条可能卡住冒险者恩主（见上表第一处改动）。
3. `is_character_interaction_valid` 是否把 `cooldown_against_recipient` 算进去未确认；不算的话，被回绝的同一对人五年内可能被再次挑中而发不出去，没有副作用。
4. 排期 on_action（`hd_qx_seek_grant_check`）依赖具名作用域 `scope:hd_qx_s_zhu` 随 `trigger_event` 带入，与第一、二期同一假设。
5. `on_title_gain` 的 `granted`：郡国制的任命、任期轮换是否也标为 `granted` 未核对。若是，朝廷每次任命都会给受任者一次 25% 的动念机会；恩主一侧有「亲信已众」的递减，天子身边不会无限增多，但人数会贴着上限。嫌多可把 `hd_qx_seek_grant_chance_value` 调低或摘掉这个挂点。
6. 性能：每个可玩统治者每年两次掷骰，中了才扫自己的廷臣与直属封臣，每名候选人做一次互动有效性判断。县级统治者多，但其宫廷很小。大帝国君主一次要扫全部直属封臣与廷臣，与自然养成同量级，未实测。
7. 数量：自然养成、主求贤、士择主三条路叠加后，AI 亲信的总量未实测。预期郡级以上统治者在位数年内凑齐想要的人数，之后明显放缓。
8. `ai_accept` 里 `add = { value = scope:recipient.<script value> }` 的写法照 `hd_adv_take_kejiang_interaction`（那里读的是引擎数值而非 script value），未实测。
9. 本地化哈希只在沙盒里用 `check_loc_hash.py` 的算法比了 20 个新键之间、以及与 `hd_qx`、`hd_adv_kejiang` 两份旧文件的键，无冲突；对原版和全 mod 的比对需在本机跑：
   `python tools/hd_loc_hash/check_loc_hash.py --key hd_qx_reason_touxiao --key hd_qx_reason_touxiao_corresponding --key hd_qx_jujue_opinion --key hd_qx_touxiao_interaction --key hd_qx_touxiao_interaction_desc --key hd_qx_touxiao_proposal --key hd_qx_touxiao_has_zhu_tt --key hd_qx_touxiao_is_my_qinxin_tt --key hd_qx_touxiao_enemy_tt --key hd_qx_touxiao_bond_tt --key hd_qx_seek_disposition_reason --key hd_qx_seek_office_reason --key hd_qx_seek_talent_reason --key hd_qx_seek_untrustworthy_reason --key hd_qx_seek_claim_reason --key hd_qx_seek_full_reason --key hd_qx_ai_content_reason --key hd_qx_ai_wary_reason --key hd_qx_ai_mighty_reason --key hd_qx_ai_claim_reason`
10. 文本没有跑 `text_rewrite_check.py`（需要单元登记），也没进游戏看显示。

## 4. boki 已定案（12-19）

| 项 | 定案 |
|---|---|
| 「引为亲信」发起者 | 放宽到无地冒险者；`ai_accept` 加四项下属倾向 |
| 自然养成 | 加软上限：AI 亲信已满所想之数后年概率由 20 降到 5，玩家恒 20 |
| 玩家「委质效命」 | 允许。玩家身为封臣可对领主发起，成后享恩主关系自带的能力加成与分封偏好 |

受封挂点暂留，是否过密待进游戏后看（未验证点 5）。

## 5. 没做

- 历史人物的亲信预设（刘关张等），仍按设计稿暂不做。
- 宾客、流寓之士慕名来投并成为亲信：现在只认廷臣与封臣；宾客要先成为廷臣。
- AI 任用偏好亲信：内阁没有脚本挂点；宫廷职位可以在各职位的候选人打分里加一项，涉及文件多，未动。
- 调节频率的游戏规则：目前只有 `hd_qx_seek_values.txt` 顶部的三个常数和各数值本身可调。
