# -*- coding: utf-8 -*-
"""西北底图方案：县 → 改后首府省文化的分段（日期, 文化）。对照表、写入、验收都用这一份。"""
B=(0,0,0); D160=(160,1,26); D190=(190,1,1); D253=(253,3,1); D304=(304,11,20); D439=(439,1,1); D460=(460,1,1)
LZ='liangzhou'
# 组名, 理由, {县: [(起始, 文化)...]}
PLAN=[
('一、姑臧与武兴侨郡','张轨立前凉，姑臧为都；又分武威置武兴郡安置中州流民（《晋书·张轨传》），在姑臧西北，取显美代表。439 年北凉亡、徙民平城后回到原值。',{
 'c_uuii_p_1564':[(B,'hd_xibei'),(D304,LZ),(D439,'lushuihu')],
 'c_uuii_p_1575':[(B,'xiutu'),(D304,LZ),(D439,'lushuihu')],
}),
('二、敦煌、酒泉、玉门','敦煌自汉为郡治，大姓索、宋、氾、阴、令狐累代居此；原有的 253 年胡化取消，一直为河西。沙头 304 年起改河西（避地流民）。',{
 'c_uuii_p_5007':[(B,LZ)],
 'c_uuii_p_6287':[(B,LZ)],
 'c_uuii_p_5805':[(B,LZ)],
 'c_uuii_p_6724':[(B,'lushuihu'),(D160,'xianbei'),(D253,'jieren'),(D304,LZ)],
}),
('三、张掖','觻得为张掖郡治；日勒、屋兰原值在 253 年前就是河西。其余四县留卢水胡。',{
 'c_uuii_p_6303':[(B,LZ)],
 'c_uuii_p_4983':[(B,LZ)],
 'c_uuii_p_6861':[(B,LZ)],
}),
('四、青海十三县','党项之名南北朝末才见于史。河曲、大小榆谷与赐支一带给烧当，青海湖周边与柴达木给先零。304 年起吐谷浑不动。',{
 **{c:[(B,'shaodang'),(D304,'tuyuhun')] for c in('c_baitu','c_dahua','c_wanxiucheng','c_huang','c_nanmut','c_gande','c_bailan')},
 **{c:[(B,'xianling'),(D304,'tuyuhun')] for c in('c_tuyuhun','c_tiekui','c_haix','c_tuosu','c_dafei','c_tianjun')},
}),
('五、凉州 22、89 年的鲜卑县','鲜卑西迁到河西在桓帝时檀石槐之后，160 年起恢复原值。',{
 'c_uuii_p_3088':[(B,'xiutu'),(D160,'xianbei'),(D304,'hd_qifu')],
 'c_shandan':[(B,'lushuihu'),(D160,'xianbei'),(D304,'lushuihu')],
 'c_uuii_p_5497':[(B,'xiongnu'),(D160,'xianbei')],
 'c_uuii_p_6029':[(B,'xiongnu'),(D160,'xianbei')],
 'c_uuii_p_6289':[(B,'ruoqiang'),(D160,'xianbei')],
 'c_uuii_p_1571':[(B,'xianling'),(D160,'xianbei'),(D304,'hd_qifu')],
 'c_uuii_p_3080':[(B,'xiutu'),(D160,'xianbei'),(D304,'hd_qifu')],
 'c_uuii_p_3047':[(B,'zhongqiang'),(D160,'xianbei'),(D304,'hd_qifu')],
}),
('六、凉州 22、89（连同 160）年的羯县','羯之名见于魏晋以后，160 年也不该有。190 年起照原值，只有灌東一直用钟羌到 303 年（253 年原值就是钟羌）。',{
 'c_uuii_p_6855':[(B,LZ)],
 'c_uuii_p_6757':[(B,'lushuihu'),(D190,LZ)],
 'c_uuii_p_6800':[(B,'lushuihu'),(D190,LZ)],
 'c_uuii_p_6374':[(B,'ruoqiang'),(D190,LZ)],
 'c_uuii_p_5862':[(B,'xiongnu'),(D190,'jieren')],
 'c_uuii_p_5503':[(B,'xiongnu'),(D190,'jieren')],
 'c_guandong':[(B,'zhongqiang'),(D304,'diren')],
}),
('七、高昌四县','460 年以前用车师；阚伯周 460 年称高昌王起用河西。',{
 c:[(B,'cheshi'),(D460,LZ)] for c in('c_barkul','c_beshbalik','c_jimsar','c_balgun')}),
]
NEW={c:s for _,_,m in PLAN for c,s in m.items()}
# 礼制：属河西文化的年代用经学，其余年代照原值（boki 2026-12-15 定）
JX='jingxue'
RITE={
 **{c:[(B,'xirongfangling'),(D304,JX),(D439,'xirongfangling')] for c in('c_uuii_p_1564','c_uuii_p_1575')},
 **{c:[(B,JX)] for c in('c_uuii_p_5007','c_uuii_p_6287','c_uuii_p_5805','c_uuii_p_6303','c_uuii_p_4983','c_uuii_p_6861','c_uuii_p_6855')},
 'c_uuii_p_6724':[(B,JX),(D160,'xianbei_polytheism'),(D304,JX)],
 'c_uuii_p_6757':[(B,'tengri_pagan'),(D190,JX)],
 **{c:[(B,'tengri_pagan'),(D460,JX)] for c in('c_barkul','c_beshbalik','c_jimsar','c_balgun')},
}
# 换人：头衔或县所属郡在该剧本日期的持有人
SWAP=[
 ((466,1,9),'hd_466_gov_dunhuang_hexi','xifang_yuchi_007','尉多侯，库注“敦煌镇将（465）”，408–477，拓跋文化'),
 ((528,5,18),'hd_528_gov_dunhuang_hexi','1404149','令狐虬，《周书》“仕历瓜州司马、炖煌郡守、郢州刺史”，481–543，未写年份'),
 ((550,2,2),'hd_528_gov_dunhuang_hexi','dunhuang_xue_001','薛宁，库注据薛使君墓志曾任“炖煌太守”，497–552，未写年份'),
]
# 改文化的人物
CHARS={
 LZ:['hd_304_gov_dunhuang_hexi','hd_nbc346_gov_dunhuang_hexi','hd_370_gov_dunhuang_hexi','hd_466_gov_dunhuang_hexi','hd_528_gov_dunhuang_hexi','hd_580_gov_dunhuang_hexi','hd_617_gov_dunhuang_hexi',
     'hd_304_gov_dunhuang','hd_nbc346_gov_dunhuang','hd_nbc404_gov_dunhuang','hd_466_gov_dunhuang','hd_617_gov_dunhuang',
     'hd_fill_c5_s304_c_uuii_p_5097','hd_fill_c5_s346_c_uuii_p_5097','hd_fill_c5_s370_c_uuii_p_5097','hd_fill_c5_s466_c_uuii_p_5097','hd_fill_c5_s528_c_uuii_p_5097','hd_fill_c5_s550_c_uuii_p_5007','hd_fill_c5_s580_c_uuii_p_5097','hd_fill_c5_s617_c_uuii_p_5097',
     'hd_304_gov_jiuquan','hd_nbc346_gov_jiuquan','hd_nbc404_gov_jiuquan','hd_304_gov_zhangye','hd_nbc346_gov_zhangye','hd_370_gov_zhangye',
     'hd_fill_c5_s304_c_uuii_p_6724','hd_fill_c5_s346_c_uuii_p_6724','hd_fill_c5_s370_c_uuii_p_6724','hd_fill_c5_s404_c_uuii_p_6724','hd_fill_c5_s304_c_uuii_p_5744','hd_fill_c5_s346_c_uuii_p_5744','hd_fill_c5_s370_c_uuii_p_5744',
     'hd_nbc346_gov_kara_khoja','hd_370_gov_kara_khoja','hd_nbc404_gov_kara_khoja'],
 'cheshi':['hd_22_chief_kara_khoja','hd184_independent_d_kara_khoja','hd_304_gov_kara_khoja'],
 'xianling':['hd184_independent_d_tuyuhun'],
 'shaodang':['hd_22_chief_golong','hd184_independent_d_golong','hd_304_chief_golong','hd_nbc346_gov_golong','hd_370_chief_golong','hd_nbc404_gov_golong'],
}
