# 160 苍天已死剧本头衔静态校验报告

由 tools/hd_160/validate_160.py 生成。未进游戏。

## 一、开局日 160.1.26

头衔有持有者 2358 个；有地县 2022 个。
- 检查 1 持有者未定义：0 处
- 检查 1 持有者开局日不在世：0 处
- 检查 2 liege 头衔不存在：0 处
- 检查 2 liege 头衔无持有者：0 处
- 检查 3 同一持有者主君不一致：15 处
  - hd_160_cishi_yuzhou: 主君 ['None', 'liu_zhi']；头衔 c_uuii_p_2330->e_han c_uuii_p_2379->e_han c_uuii_p_2383->e_han c_uuii_p_3564->e_han c_uuii_p_4354->e_han d_qiaojun->0 k_uuii_yuzhou->e_han
  - hd_160_cishi_yanzhou: 主君 ['None', 'liu_zhi']；头衔 c_uuii_p_435->e_han c_uuii_p_456->e_han c_uuii_p_460->e_han c_uuii_p_518->e_han c_uuii_p_6951->e_han d_shanyang->0 k_uuii_yanzhou->e_han
  - hd_160_cishi_qingzhou: 主君 ['None', 'liu_zhi']；头衔 c_uuii_p_131->e_han c_uuii_p_2199->e_han c_uuii_p_2221->e_han c_uuii_p_2845->e_han c_uuii_p_2978->e_han d_qiguo->0 k_uuii_qingzhou->e_han
  - hd_160_cishi_xuzhou: 主君 ['None', 'liu_zhi']；头衔 c_uuii_p_2245->e_han c_uuii_p_257->e_han c_uuii_p_258->e_han c_uuii_p_270->e_han c_uuii_p_275->e_han d_donghai->0 k_uuii_xuzhou->e_han
  - hd_160_cishi_youzhou: 主君 ['None', 'liu_zhi']；头衔 c_uuii_p_1239->e_han c_uuii_p_1241->e_han c_uuii_p_1247->e_han c_uuii_p_1248->e_han c_uuii_p_2547->e_han d_guangyang->0 k_uuii_youzhou->e_han
  - hd_160_cishi_jizhou: 主君 ['None', 'liu_zhi']；头衔 c_uuii_p_238->e_han c_uuii_p_239->e_han c_uuii_p_2942->e_han c_uuii_p_295->e_han c_uuii_p_322->e_han d_changshan->0 k_uuii_jizhou->e_han
  - hd_160_cishi_liangzhou: 主君 ['None', 'liu_zhi']；头衔 c_guandong->e_han c_uuii_p_1509->e_han c_uuii_p_1513->e_han c_uuii_p_1515->e_han c_uuii_p_1538->e_han d_long1->0 k_uuii_liangzhou->e_han
  - hd_160_cishi_yangzhou: 主君 ['None', 'liu_zhi']；头衔 c_uuii_p_1982->e_han c_uuii_p_1984->e_han c_uuii_p_1991->e_han c_uuii_p_2863->e_han c_uuii_p_308->e_han d_liyang->0 k_uuii_yangzhou->e_han
  - hd_160_cishi_jingzhou: 主君 ['None', 'liu_zhi']；头衔 c_uuii_p_5005->e_han c_uuii_p_5010->e_han c_uuii_p_5036->e_han c_uuii_p_5460->e_han c_uuii_p_5484->e_han d_wuling->0 k_uuii_jingzhou->e_han
  - hd_160_gov_jingling: 主君 ['None', 'hd_160_cishi_jingzhou']；头衔 c_uuii_p_1847->k_uuii_jingzhou c_uuii_p_1859->0 c_uuii_p_1861->k_uuii_jingzhou c_uuii_p_1862->k_uuii_jingzhou c_uuii_p_1867->k_uuii_jingzhou d_jingling->k_uuii_jingzhou
  - hd_160_gov_xinye: 主君 ['None', 'hd_160_cishi_jingzhou']；头衔 c_uuii_p_1723->0 c_uuii_p_1727->0 c_uuii_p_1740->0 c_uuii_p_1764->0 c_uuii_p_1769->0 d_xinye->k_uuii_jingzhou
  - hd_160_gov_nanjun: 主君 ['None', 'hd_160_cishi_jingzhou']；头衔 c_uuii_p_1806->0 c_uuii_p_1810->k_uuii_jingzhou c_uuii_p_1812->k_uuii_jingzhou c_uuii_p_1813->k_uuii_jingzhou c_uuii_p_1821->k_uuii_jingzhou d_nanjun->k_uuii_jingzhou
  - hd_160_cishi_yizhou: 主君 ['None', 'liu_zhi']；头衔 c_uuii_p_3282->e_han c_uuii_p_3283->e_han c_uuii_p_3302->e_han c_uuii_p_4051->e_han d_guanghan->0 k_uuii_yizhou->e_han
  - hd_160_cishi_jiaozhou: 主君 ['None', 'liu_zhi']；头衔 c_uuii_p_4756->e_han c_uuii_p_5462->e_han c_uuii_p_5634->e_han c_uuii_p_6569->e_han c_uuii_p_6774->e_han d_jiaozhi->0 k_uuii_jiaozhou->e_han
  - hd_160_cishi_bingzhou: 主君 ['None', 'liu_zhi']；头衔 c_uuii_p_1346->e_han c_uuii_p_1502->e_han c_uuii_p_2684->e_han c_uuii_p_351->e_han c_uuii_p_357->e_han d_taiyuan->0 k_uuii_bingzhou->e_han
- 检查 4 封臣头衔不低于主君头衔：0 处
- 检查 5 有地县无持有者：0 处

## 二、顶层势力连通块（飞地）

主块 = 首府县所在块（无则取最大块）。下表只列有飞地的势力；每块列出所含郡与县数。

- **liu_zhi**（h_china（），1620 县，3 块）主块 1604 县
  - 飞地 9 县：九真5、奠边4（朱靓、赢娄、苟漏、胥浦、无功、安定、嘉宁、河西、成懽）
  - 飞地 7 县：广陵7（齐宁、海陵、海安、盐渎、高邮、匡奇、射阳）
- **hd_160_chief_mahan_mahan**（d_mahan_mahan（耽罗），12 县，2 块）主块 11 县
  - 飞地 1 县：耽罗1（东耽罗）
- **hd_160_chief_baiji_mahan**（d_baiji_mahan（内卑离），9 县，2 块）主块 8 县
  - 飞地 1 县：内卑离1（万卢）
- **hd_160_chief_shanshan**（d_shanshan_jingzhou（鄯善），8 县，2 块）主块 7 县
  - 飞地 1 县：d_loulan1（蒲昌）
- **hd_160_chief_xiematai**（d_xiematai（南海道），5 县，2 块）主块 4 县
  - 飞地 1 县：南海道1（淡路）
- **hd_160_chief_zhongbu**（c_uuii_p_4402（相模），5 县，2 块）主块 3 县
  - 飞地 2 县：d_tokaido2（远江、骏河）
- **hd_160_chief_chenhan_bianchen**（d_chenhan_bianchen（辰韩），4 县，2 块）主块 3 县
  - 飞地 1 县：辰韩1（上县）
- **hd_160_cishi_jiaozhou**（k_uuii_jiaozhou（交州），4 县，2 块）主块 3 县
  - 飞地 1 县：交趾1（武安）
- **hd_jpfill_160_west_bando**（d_west_bando（），3 县，2 块）主块 2 县
  - 飞地 1 县：d_west_bando1（c_izu）
- **hd_160_cishi_yanzhou**（k_uuii_yanzhou（兖州），3 县，2 块）主块 2 县
  - 飞地 1 县：山阳1（防东）
- **hd_160_cishi_qingzhou**（k_uuii_qingzhou（青州），3 县，3 块）主块 1 县
  - 飞地 1 县：齐1（广饶）
  - 飞地 1 县：齐1（昌城）
- **hd_160_cishi_xuzhou**（k_uuii_xuzhou（徐州），2 县，2 块）主块 1 县
  - 飞地 1 县：东海1（赣榆）

有飞地的顶层势力 12 个。

## 三、其余 15 个开局与 184.1.1 重放比对（改动前 / 改动后）

- 22.11.13：0 处差异
- 89.1.30：0 处差异
- 184.1.1：0 处差异
- 190.1.1：4 处差异
  - c_hd_nf_famous_h_uuii_book_house_d8c5b5c5ec35（沛国夏侯氏） 前 ('xia_hou_shang', 'h_china', 'celestial_government') → 后 None
  - c_uuii_p_2442（索城） 前 ('wj_184_county_c_uuii_p_2442', 'h_china', 'celestial_government') → 后 ('wj_184_county_c_uuii_p_2442', 'd_rongyang', 'celestial_government')
  - c_uuii_p_757（成皋） 前 ('wj_184_county_c_uuii_p_757', 'h_china', 'celestial_government') → 后 ('wj_184_county_c_uuii_p_757', 'd_rongyang', 'celestial_government')
  - c_uuii_p_761（荥阳） 前 ('ren_jun', 'h_china', 'celestial_government') → 后 ('ren_jun', 'd_rongyang', 'celestial_government')
- 218.1.1：1 处差异
  - c_hd_nf_famous_h_uuii_book_house_d8c5b5c5ec35（沛国夏侯氏） 前 ('xia_hou_shang', 'k_uuii_jizhou', 'celestial_government') → 后 None
- 253.3.1：1 处差异
  - c_hd_nf_famous_h_uuii_book_house_d8c5b5c5ec35（沛国夏侯氏） 前 ('xia_hou_mao', 'h_china', 'celestial_government') → 后 None
- 263.9.20：1 处差异
  - c_hd_nf_famous_h_uuii_book_house_d8c5b5c5ec35（沛国夏侯氏） 前 ('xia_hou_he', 'h_china', 'celestial_government') → 后 None
- 304.11.20：0 处差异
- 346.12.10：0 处差异
- 370.2.13：0 处差异
- 404.3.24：0 处差异
- 466.1.9：0 处差异
- 528.5.18：0 处差异
- 550.2.2：0 处差异
- 580.6.23：0 处差异
- 617.6.23：0 处差异

合计 7 处。

## 五、顶层势力与县数

- liu_zhi（h_china（））：1620 县
- tan_shi_huai（e_mongolia（））：68 县
- hd_160_chief_mahan（d_mahan（马韩））：12 县
- hd_160_chief_mahan_mahan（d_mahan_mahan（耽罗））：12 县
- hd_160_chief_baiji_lelang（d_baiji_lelang（仍代奴））：10 县
- hd_160_chief_chuyun_xiematai（d_chuyun_xiematai（东山阴道））：10 县
- korean_go_goguryeo_35（k_uuii_goguryeo_region（高句丽））：10 县
- hd_160_chief_huimo（d_huimo（濊貘））：9 县
- hd_160_chief_baiji_mahan（d_baiji_mahan（内卑离））：9 县
- hd_160_chief_duima（d_duima（西山阳道））：9 县
- hd_jpfill_160_hdtb_zhangzhung（d_hdtb_zhangzhung（象雄））：9 县
- hd_jpfill_160_hdtb_jangtang（d_hdtb_jangtang（羌塘））：9 县
- hd_jpfill_160_hdtb_lhasa（d_hdtb_lhasa（拉萨））：9 县
- hd_160_chief_shanshan（d_shanshan_jingzhou（鄯善））：8 县
- hd_160_chief_baiji（d_baiji（百济））：7 县
- hd_160_chief_qiuci_tianshanbeilu（d_qiuci_tianshanbeilu（龟兹））：7 县
- hd_160_chief_woju_fuyu（d_woju_fuyu（沃沮））：6 县
- hd_160_chief_zhuzi（d_zhuzi（筑紫））：6 县
- hd_160_chief_yutian（d_yutian（于阗））：6 县
- hd_160_fu_tai（k_balhae（））：6 县
- hd_jpfill_160_hdtb_bailang（d_hdtb_bailang（白狼））：6 县
- hd_160_chief_bianhan（d_bianhan（弁韩））：5 县
- hd_160_chief_jingji（d_jingji（畿内））：5 县
- hd_160_chief_xiematai（d_xiematai（南海道））：5 县
- hd_160_chief_zhongbu（c_uuii_p_4402（相模））：5 县
- hd_jpfill_160_hitakami（d_hitakami（））：5 县
- hd_160_chief_yanqi（d_yanqi（焉耆））：5 县
- hd_160_chief_shule（d_shule（疏勒））：5 县
- hd_160_gov_xinye（d_xinye（新野））：5 县
- hd_jpfill_160_rinan（d_rinan（日南））：5 县
- hd_160_chief_SW_heicheziguo（d_SW_heicheziguo（））：5 县
- hd_160_chief_SW_dashiweiguo（d_SW_dashiweiguo（））：5 县
- hd_160_chief_em_wuguguo（d_em_wuguguo（））：5 县
- hd_160_chief_sagu（d_sagu（萨孤））：5 县
- hd_160_chief_chenhan_bianchen（d_chenhan_bianchen（辰韩））：4 县
- hd_160_chief_gounu（d_gounu（狗奴））：4 县
- hd_jpfill_160_tosando（d_tosando（））：4 县
- hd_jpfill_160_sum（d_sum（））：4 县
- hd_160_chief_yuni（d_yuni（窳匿））：4 县
- hd_160_chief_dawan（d_dawan（大宛））：4 县
- hd_160_chief_BAL_cheolli（d_BAL_cheolli（肃慎））：4 县
- hd_160_cishi_jizhou（k_uuii_jizhou（冀州））：4 县
- hd_160_chief_tuyuhun（d_tuyuhun（））：4 县
- hd_160_chief_fusi（d_fusi（伏俟））：4 县
- hd_160_dian_na（d_golong（果洛））：4 县
- hd_160_cishi_jiaozhou（k_uuii_jiaozhou（交州））：4 县
- hd_160_chief_zhuya（d_zhuya（珠崖））：4 县
- hd_160_chief_SW_qingxingan（d_SW_qingxingan（））：4 县
- hd_160_chief_kara_khoja（d_kara_khoja（））：4 县
- hd_jpfill_160_west_bando（d_west_bando（））：3 县
- hd_jpfill_160_menas（d_menas（））：3 县
- hd_160_chief_BAL_yeojintang（d_BAL_yeojintang（））：3 县
- hd_160_cishi_yanzhou（k_uuii_yanzhou（兖州））：3 县
- hd_160_cishi_qingzhou（k_uuii_qingzhou（青州））：3 县
- hd_160_chief_taibei（d_taibei（夷州））：3 县
- hd_160_cishi_jingzhou（k_uuii_jingzhou（荆州））：3 县
- hd_160_chief_cheshihouguo（d_cheshihouguo（车师后国））：3 县
- 另有 17 个 3 县以下的顶层势力
- 断言 h_china 持有者是桓帝 liu_zhi：通过
- 断言 h_china 为顶层（liege = 0）：通过
- 断言 e_han 持有者是 liu_zhi 且为顶层：通过
- 断言 k_uuii_sili 持有者是 liu_zhi：通过
- 断言 檀石槐 tan_shi_huai 持 e_mongolia、k_otuken、k_xianbei、d_xixianbei，e_mongolia 为顶层：通过
- 断言 檀石槐的所有头衔都无外主：通过
- 断言 慕容 changli_murong_murong、拓跋盖 tuoba_gai 有地且是檀石槐封臣：通过
- 断言 张角 zhang_jiao 持 d_hd_yellow_turbans，顶层，政体 landless_adventurer_government：通过
- 断言 张角只持营地一个头衔：通过
- 断言 段颎 duan_jiong_2 持 d_longxi，主君为凉州刺史头衔：通过
- 断言 居车儿 hd_160_ju_che_er 持 d_hexi，主君天子：通过
- 断言 滇那 hd_160_dian_na 持 d_golong 且为顶层：通过
- 断言 夫台 hd_160_fu_tai 持 k_balhae、d_fuyu，d_fuyu 为顶层：通过
- 断言 遂成 korean_go_goguryeo_35 持 k_uuii_goguryeo_region 且为顶层：通过
- 断言 南阳刘氏家族头衔 c_hd_nf_pengcheng_liu 由 liu_zhi 持有：通过
- 断言 十二州刺史（k_uuii_*，司隶、高句丽除外）都是天子封臣：通过

## 六、新人物生卒

史实新人物 5 人：
  - hd_160_dian_na 生(115, 1, 1) 卒(175, 1, 1)
  - hd_160_fu_tai 生(110, 1, 1) 卒(178, 1, 1)
  - hd_160_ju_che_er 生(105, 1, 1) 卒(172, 1, 1)
  - hd_160_ju_yuan 生(105, 1, 1) 卒(166, 1, 1)
  - hd_160_shusun_wuji 生(125, 1, 1) 卒(162, 1, 1)
160 虚构郡守、刺史、首领 291 人；89.1.30 或 184.1.1 在世、160.1.26 不在世或未成年的：0 人
  其中开局无地 0 人
jpfill 160 首领 14 人；89.1.30 或 184.1.1 在世、160.1.26 不在世或未成年的：0 人
  其中开局无地 0 人
county5 s160 县令 218 人；89.1.30 或 184.1.1 在世、160.1.26 不在世或未成年的：0 人
  其中开局无地 0 人
160 开局仍持有头衔的 89 虚构人物：0 人

## 七、指向未定义人物的引用

改动前 60 处，改动后 60 处，新增 0 处

