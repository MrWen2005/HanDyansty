# -*- coding: utf-8 -*-
"""更多自然灾害（hd_nd）本地化生成器：输出简中 hd_nd_l_simp_chinese.yml 与英文 zz_tr_hd_nd_l_english.yml。
文本写在本文件里；键名照原版 1.21.1.1 的地震键逐个映射。改文本后重跑：python tools/hd_nd/gen_hd_nd_loc.py
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
T = ['bushfire', 'landslide', 'snowstorm', 'sandstorm', 'avalanche', 'coastal_earthquake', 'volcanic_eruption']
EPI = "[Situation.MakeScope.Var('epicenter_county').Title.GetNameNoTierNoTooltip]"
GPEPI = "[great_project.MakeScope.Var('situation').Situation.MakeScope.Var('epicenter_county').Title.GetNameNoTierNoTooltip]"
MEMEPI = "[ROOT.Var('epicenter_county').Title.GetBaseNameNoTier]"
LOC = "[ROOT.Var('location').Province.GetBaronyNameExplicitly]"
REL = "[ROOT.Char.Custom2('RelationToMe', SCOPE.sC('at_risk_character'))][at_risk_character.GetTitledFirstNameNoTooltip]"
N = '\\n'  # yml 里的换行

# 每项：类型 -> (简中, 英文)
NAME = {
    'bushfire': ('野火', 'Wildfire'), 'landslide': ('山崩', 'Landslide'), 'snowstorm': ('雪灾', 'Blizzard'),
    'sandstorm': ('沙暴', 'Sandstorm'), 'avalanche': ('雪崩', 'Avalanche'), 'coastal_earthquake': ('海啸', 'Tsunami'),
    'volcanic_eruption': ('火山喷发', 'Volcanic Eruption')}

TYPE_DESC = {
    'bushfire': ('野火是[natural_disaster|E]的一种，会在干燥的季节沿林地与草原迅速蔓延，焚毁田舍与牧场。' + N + N + '野火只发生在林地、草原、旱地等易燃地带。',
                 'A wildfire is a [natural_disaster|E] that races through woods and grasslands in the dry season, burning homes, fields and pastures.' + N + N + 'Wildfires only occur in forests, grasslands, drylands and other flammable terrain.'),
    'landslide': ('山崩是[natural_disaster|E]的一种，雨季山体松动，土石倾泻而下，掩埋道路与村落。' + N + N + '山崩只发生在山地与丘陵。',
                  'A landslide is a [natural_disaster|E] in which rain-soaked slopes give way, burying roads and villages under earth and rock.' + N + N + 'Landslides only occur in mountains and hills.'),
    'snowstorm': ('雪灾是[natural_disaster|E]的一种，大雪连日、严寒不退，冻毙牲畜，阻断交通。' + N + N + '雪灾只发生在冬季严寒的北方与高原，草原上尤甚。',
                  'A blizzard is a [natural_disaster|E] of relentless snow and bitter cold that kills livestock and cuts off travel.' + N + N + 'Blizzards only occur in the harsh winters of the north and the highlands, and are worst on the steppe.'),
    'sandstorm': ('沙暴是[natural_disaster|E]的一种，狂风卷起沙尘，遮天蔽日，掩埋田地与水源。' + N + N + '沙暴只发生在荒漠及其周边。',
                  'A sandstorm is a [natural_disaster|E] in which violent winds raise walls of sand that blot out the sun and bury fields and wells.' + N + N + 'Sandstorms only occur in and around deserts.'),
    'avalanche': ('雪崩是[natural_disaster|E]的一种，高山积雪骤然崩塌，吞没山口与谷地。' + N + N + '雪崩只发生在终年积雪的高山。',
                  'An avalanche is a [natural_disaster|E] in which mountain snow suddenly collapses, swallowing passes and valleys.' + N + N + 'Avalanches only occur among snow-capped peaks.'),
    'coastal_earthquake': ('海啸是[natural_disaster|E]的一种，海底地震掀起巨浪，冲毁沿岸的城邑与渔村。' + N + N + '海啸只发生在临海的[counties|E]。',
                           'A tsunami is a [natural_disaster|E] in which an undersea earthquake raises great waves that smash coastal towns and fishing villages.' + N + N + 'Tsunamis only occur in coastal [counties|E].'),
    'volcanic_eruption': ('火山喷发是[natural_disaster|E]的一种，地火冲出山口，熔岩与火山灰覆盖四周。' + N + N + '火山喷发只发生在少数几座火山附近。',
                          'A volcanic eruption is a [natural_disaster|E] in which fire bursts from the mountain, covering the land around it in lava and ash.' + N + N + 'Eruptions only occur near a handful of volcanoes.')}

WARNING_DESC = {
    'bushfire': ('久旱无雨，草木枯焦。只需一点火星，便足以引燃整片山林。', 'No rain has fallen for months and the grass is tinder. A single spark could set the whole forest ablaze.'),
    'landslide': ('连日大雨浸透了山体，坡上不时有碎石滚落。松动的山岩随时可能整片崩塌。', 'Days of rain have soaked the hillsides and stones keep tumbling down. The loosened slopes could give way at any moment.'),
    'snowstorm': ('寒潮南下，大雪一场接着一场。草场被深雪覆盖，牲畜渐渐寻不到草料。', 'A cold wave sweeps south, bringing snowfall after snowfall. The pastures lie buried and the herds can no longer find fodder.'),
    'sandstorm': ('荒漠上空泛起昏黄，风势一日强过一日。牧人赶着牲畜四处寻找避风之地。', 'A yellow haze hangs over the desert and the wind grows stronger by the day. Herders drive their animals in search of shelter.'),
    'avalanche': ('高山积雪越堆越厚，山谷中不时传来闷响。悬在头顶的雪檐随时可能坠落。', 'The snow piles ever higher on the peaks and dull rumbles echo through the valleys. The overhanging cornices could fall at any moment.'),
    'coastal_earthquake': ('沿海地面微微震动，海鸟成群飞离海岸。渔人说，海水退得比往常更远。', 'The ground along the coast trembles and seabirds abandon the shore in flocks. Fishermen say the sea has drawn back farther than ever.'),
    'volcanic_eruption': ('山腹深处传来轰鸣，山顶升起白烟，附近的泉水变得滚烫。', 'A roar rises from deep within the mountain, white smoke climbs from its peak, and the nearby springs run scalding hot.')}

IMPACT_DESC = {
    'bushfire': ('火借风势，席卷林地与田舍。浓烟蔽日，来不及逃走的人与牲畜葬身火海。', 'Driven by the wind, the fire sweeps through woods and farmsteads. Smoke blots out the sun, and those who cannot flee perish in the flames.'),
    'landslide': ('山体轰然倒塌，土石洪流冲下山谷，道路断绝，村落被整片掩埋。', 'The mountainside collapses and a torrent of earth and rock pours into the valley, cutting the roads and burying whole villages.'),
    'snowstorm': ('大雪封路，严寒刺骨。牲畜成群冻毙，困在雪中的人家断了柴粮。', 'Snow closes the roads and the cold cuts to the bone. Herds freeze to death and snowbound households run out of food and firewood.'),
    'sandstorm': ('狂风卷沙，白昼如夜。沙尘掩埋了田地与水井，行旅迷失在风沙之中。', 'Wind-whipped sand turns day into night. Fields and wells are buried and travelers vanish into the storm.'),
    'avalanche': ('积雪如白色怒涛般倾泻而下，吞没了山口与谷中的村落。', 'The snow thunders down like a white flood, swallowing the passes and the villages in the valleys below.'),
    'coastal_earthquake': ('大地剧震之后，海水先退后涌，巨浪扑上海岸，冲毁城邑与渔村。', 'After a violent quake the sea pulls back, then returns as a great wave that crashes ashore, smashing towns and fishing villages.'),
    'volcanic_eruption': ('火山猛烈喷发，熔岩顺坡流下，火山灰如雪般落满四野。', 'The volcano erupts with terrible force. Lava pours down its slopes and ash falls over the land like snow.')}

CLEANUP = {
    'bushfire': ('扑灭余火', 'Extinguish the Embers'), 'landslide': ('清理土石', 'Clear the Rubble'), 'snowstorm': ('清除积雪', 'Clear the Snow'),
    'sandstorm': ('清除积沙', 'Clear the Sand'), 'avalanche': ('打通山道', 'Reopen the Passes'), 'coastal_earthquake': ('清理废墟', 'Clear the Wreckage'),
    'volcanic_eruption': ('清除火山灰', 'Clear the Ash')}

MOD = {  # 轻、中、重
    'bushfire': (('野火', '野火延烧', '野火燎原'), ('Wildfire', 'Spreading Wildfire', 'Raging Wildfire')),
    'landslide': (('山崩', '严重山崩', '山崩地陷'), ('Landslide', 'Severe Landslide', 'Catastrophic Landslide')),
    'snowstorm': (('雪灾', '严重雪灾', '白灾肆虐'), ('Blizzard', 'Severe Blizzard', 'Killing Winter')),
    'sandstorm': (('沙暴', '严重沙暴', '黑风蔽日'), ('Sandstorm', 'Severe Sandstorm', 'Black Storm')),
    'avalanche': (('雪崩', '严重雪崩', '雪崩封山'), ('Avalanche', 'Severe Avalanche', 'Buried Passes')),
    'coastal_earthquake': (('海啸', '严重海啸', '巨浪吞岸'), ('Tsunami', 'Severe Tsunami', 'Devouring Waves')),
    'volcanic_eruption': (('火山喷发', '严重火山喷发', '火山大喷发'), ('Volcanic Eruption', 'Severe Eruption', 'Cataclysmic Eruption'))}

MOD_DESC = {  # 该县遭遇了……
    'bushfire': (('轻度野火', '蔓延的野火，大片林地与田舍化为焦土', '燎原大火，几近焦土'),
                 ('a minor wildfire', 'a spreading wildfire that turned woods and farms to ash', 'a raging wildfire and is all but scorched to the ground')),
    'landslide': (('轻度山崩', '严重的山崩，道路断绝、村落被埋', '毁灭性的山崩，山川为之改观'),
                  ('a minor landslide', 'a severe landslide that cut the roads and buried villages', 'a catastrophic landslide that reshaped the land itself')),
    'snowstorm': (('轻度雪灾', '严重的雪灾，牲畜大批冻毙', '酷烈的白灾，人畜冻馁殆尽'),
                  ('a minor blizzard', 'a severe blizzard that killed much of the livestock', 'a killing winter that left people and herds frozen and starving')),
    'sandstorm': (('轻度沙暴', '严重的沙暴，田地与水井被沙掩埋', '遮天蔽日的黑风暴，几成沙海'),
                  ('a minor sandstorm', 'a severe sandstorm that buried fields and wells', 'a black storm that has all but turned it into a sea of sand')),
    'avalanche': (('轻度雪崩', '严重的雪崩，山道被埋', '巨大的雪崩，与外界断绝'),
                  ('a minor avalanche', 'a severe avalanche that buried the mountain roads', 'a massive avalanche that has cut it off from the world')),
    'coastal_earthquake': (('轻度海啸', '严重的海啸，沿岸城邑被巨浪冲毁', '吞没海岸的巨浪，沿海一带几成泽国'),
                           ('a minor tsunami', 'a severe tsunami that smashed its coastal towns', 'devouring waves that have left the coast a drowned waste')),
    'volcanic_eruption': (('轻度火山喷发', '严重的火山喷发，熔岩与火山灰覆盖四野', '毁天灭地的火山大喷发，濒临毁灭'),
                          ('a minor volcanic eruption', 'a severe eruption that buried the land in lava and ash', 'a cataclysmic eruption and stands on the brink of destruction'))}

DEATH = {
    'bushfire': ('葬身野火', 'perished in a wildfire'), 'landslide': ('被崩落的山石掩埋', 'was buried by a landslide'),
    'snowstorm': ('冻毙于风雪之中', 'froze to death in a blizzard'), 'sandstorm': ('被风沙吞没', 'was swallowed by a sandstorm'),
    'avalanche': ('被雪崩吞没', 'was buried by an avalanche'), 'coastal_earthquake': ('被海啸卷走', 'was swept away by a tsunami'),
    'volcanic_eruption': ('葬身于火山喷发', 'perished in a volcanic eruption')}

WARN_TT = {  # [县]即将遭遇……
    'bushfire': ('野火', 'a wildfire'), 'landslide': ('山崩', 'a landslide'), 'snowstorm': ('雪灾', 'a blizzard'),
    'sandstorm': ('沙暴', 'a sandstorm'), 'avalanche': ('雪崩', 'an avalanche'), 'coastal_earthquake': ('海啸', 'a tsunami'),
    'volcanic_eruption': ('火山喷发', 'a volcanic eruption')}

T8001 = {
    'bushfire': ('火情', 'Fire Warnings'), 'landslide': ('山体松动', 'Shifting Slopes'), 'snowstorm': ('寒潮', 'Cold Wave'),
    'sandstorm': ('风起', 'Rising Winds'), 'avalanche': ('积雪', 'Heavy Snows'), 'coastal_earthquake': ('海兆', 'Signs from the Sea'),
    'volcanic_eruption': ('地鸣', 'Rumbling Earth')}

EV = {
    # 5101 生死关头开场
    '5101': {
        'bushfire': ('浓烟灌进屋内，呛得人睁不开眼。梁上的椽子噼啪作响，火舌已经舔上了门框。', 'Smoke pours into the room, stinging my eyes. The rafters crackle overhead and the flames are already licking at the door frame.'),
        'landslide': ('山上传来一声闷雷般的巨响，泥石如洪水般冲下坡来。屋墙在重压之下开始弯折。', 'A sound like thunder rolls down from the mountain and a flood of mud and stone surges down the slope. The walls begin to buckle under the weight.'),
        'snowstorm': ('屋顶的积雪压断了梁木，寒风夹着雪片灌进屋内。炉火已熄，再待下去便要冻死在这里。', 'The weight of snow has snapped the roof beams and the freezing wind drives snow inside. The hearth is dead. If I stay, I will freeze here.'),
        'sandstorm': ('风沙拍打着门窗，天色暗如黄昏。沙子从每一道缝隙涌入，连呼吸都变得艰难。', 'Sand hammers at the doors and shutters and the sky is dark as dusk. It pours through every crack until it is hard even to breathe.'),
        'avalanche': ('山顶传来一声沉闷的断裂声，紧接着是越来越近的轰鸣。白茫茫的雪浪正朝这里扑来。', 'A muffled crack sounds from the peak, followed by a roar that grows ever closer. A white wave of snow is bearing down on us.'),
        'coastal_earthquake': ('地面剧烈摇晃之后，海水退得无影无踪。远处的海面上，一道水墙正越来越高。', 'After the ground stops heaving, the sea vanishes from the shore. Far out on the water, a wall of water is rising higher and higher.'),
        'volcanic_eruption': ('山那边传来震耳欲聋的爆响，滚烫的灰烬如雨般落下。空气灼热，令人窒息。', 'A deafening blast sounds from beyond the hills and scalding ash rains down. The air is hot enough to choke on.')},
    # 5102 本地伤亡（接在“我的宫廷”等之后）
    '5102': {
        'bushfire': ('被大火吞没。' + N + N + '我冲出火海，回头望去，只见满地焦黑，许多熟悉的面孔再也寻不见了。', 'was engulfed by the fire.' + N + N + 'I escaped the flames, and when I looked back I saw only blackened ground. Many familiar faces were gone.'),
        'landslide': ('被崩落的山石掩埋。' + N + N + '我从泥石中挣扎着爬出，四下一片死寂，只有断木与乱石。', 'was buried beneath the falling earth.' + N + N + 'I clawed my way out of the mud and stone into a deathly silence of broken timber and rubble.'),
        'snowstorm': ('困在了风雪之中。' + N + N + '风停雪住之后，我在雪地里找到了一具具冻僵的尸体。', 'was trapped in the blizzard.' + N + N + 'When the wind finally died, I found the frozen bodies lying in the snow.'),
        'sandstorm': ('被风沙吞没。' + N + N + '风沙过后，我拨开半人高的积沙，许多人已被永远埋在了下面。', 'was swallowed by the sandstorm.' + N + N + 'When the wind fell, I dug through drifts of sand as high as my waist. Many lay buried beneath it forever.'),
        'avalanche': ('被雪崩吞没。' + N + N + '我被人从雪中刨了出来，得以幸免，可更多的人没能等到这一刻。', 'was buried by the avalanche.' + N + N + 'I was dug out of the snow alive, but many others did not live to see rescue.'),
        'coastal_earthquake': ('被巨浪卷走。' + N + N + '海水退去之后，我站在一片狼藉的滩涂上，四处都是遇难者的尸身。', 'was swept away by the great wave.' + N + N + 'When the water drew back, I stood on a ruined shore strewn with the dead.'),
        'volcanic_eruption': ('被火山灰与熔岩吞没。' + N + N + '我逃到了安全之处，回望那座仍在喷吐烈焰的大山，心中一阵剧痛。', 'was engulfed by ash and lava.' + N + N + 'I reached safety and looked back at the mountain still spewing fire, my heart wrenched with grief.')},
    # 5111 军队受损
    '5111': {
        'bushfire': ('大火顺风扑向营地，帐篷与辎重转眼化为灰烬。战马受惊狂奔，冲散了队列。' + N + N + '[knight.GetName]拼命扑打身上的火苗，好不容易才逃了出来，许多战友却没有这样的运气。',
                     'The fire raced downwind into the camp and the tents and supplies were ash in moments. Panicked horses bolted and broke the ranks.' + N + N + '[knight.GetName] beat out the flames on [knight.GetHerHis] clothes and barely escaped, but many comrades were not so lucky.'),
        'landslide': ('行军途中，山坡突然崩塌，土石冲进了队伍。整队人马被埋在了乱石之下。' + N + N + '[knight.GetName]被同袍从泥石中拖了出来，侥幸生还。',
                      'As we marched, the hillside suddenly gave way and earth and stone poured over the column, burying entire companies.' + N + N + '[knight.GetName] was dragged from the mud by [knight.GetHerHis] comrades and survived by sheer luck.'),
        'snowstorm': ('风雪连日不停，冻伤与饥饿在营中蔓延。每天清晨都有士兵再也醒不过来。' + N + N + '[knight.GetName]的手脚冻得发黑，仍咬牙坚守在营中。',
                      'The snow did not stop for days, and frostbite and hunger spread through the camp. Each morning more soldiers did not wake.' + N + N + '[knight.GetName] holds on in the camp, [knight.GetHerHis] fingers black with frostbite.'),
        'sandstorm': ('沙暴来临时，大军迷失了方向。一些队伍在风沙中走散，再也没有回来。' + N + N + '[knight.GetName]带着几名士兵摸索回营，满身都是黄沙。',
                      'When the sandstorm struck, the army lost its way. Some companies wandered off into the sand and never returned.' + N + N + '[knight.GetName] groped [knight.GetHerHis] way back to camp with a handful of soldiers, caked in sand.'),
        'avalanche': ('大军翻越山口时，头顶的积雪轰然崩落，将队伍拦腰截断。' + N + N + '[knight.GetName]走在队首，侥幸躲过一劫，身后的战友却被白雪吞没。',
                      'As the army crossed the pass, the snow above came crashing down and cut the column in two.' + N + N + '[knight.GetName] was at the front and escaped, but the comrades behind [knight.GetHerHim] were swallowed by the snow.'),
        'coastal_earthquake': ('驻扎在海边的营地被巨浪一扫而空，战船也被抛上了岸。' + N + N + '[knight.GetName]抱住一根桅杆才没被卷走，同营的许多人却下落不明。',
                               'The great wave swept the seaside camp clean away and tossed our ships onto the shore.' + N + N + '[knight.GetName] clung to a mast and was not carried off, but many of [knight.GetHerHis] comrades are missing.'),
        'volcanic_eruption': ('火山灰遮天蔽日，滚烫的碎石砸进营中，士兵们捂着口鼻四散奔逃。' + N + N + '[knight.GetName]的战马被落石砸死，[knight.GetSheHe]本人虽然逃了出来，战友却死伤惨重。',
                              'Ash blotted out the sky and scalding stones fell on the camp as soldiers fled with their faces covered.' + N + N + 'A falling rock killed the horse of [knight.GetName]. [knight.GetSheHe|U] escaped, but [knight.GetHerHis] comrades suffered terribly.')},
    # 6901 灾后
    '6901': {
        'bushfire': ('大火终于熄灭，[epicenter_county.GetNameNoTier]只余一片焦土。昔日的林木与田舍，如今只剩黑炭与灰烬。', 'The fire has finally burned out, leaving [epicenter_county.GetNameNoTier] a scorched waste. Where woods and farmsteads stood, only charcoal and ash remain.'),
        'landslide': ('山体不再滑动，[epicenter_county.GetNameNoTier]的山谷却已面目全非。崩落的土石填平了河道，掩埋了村落。', 'The slopes have stopped moving, but the valleys of [epicenter_county.GetNameNoTier] are unrecognizable. Fallen earth has filled the riverbeds and buried the villages.'),
        'snowstorm': ('风雪终于停歇，[epicenter_county.GetNameNoTier]的冰雪开始消融。融雪之下，到处是冻死的牲畜。', 'The storms have finally ended and the snow of [epicenter_county.GetNameNoTier] begins to melt. Beneath it lie the frozen carcasses of countless herds.'),
        'sandstorm': ('风沙终于止息，[epicenter_county.GetNameNoTier]却已半埋沙中。田地与水井需要一锹一锹地重新挖开。', 'The wind has died at last, but [epicenter_county.GetNameNoTier] lies half buried in sand. Every field and well must be dug out again, spade by spade.'),
        'avalanche': ('山间重归寂静，[epicenter_county.GetNameNoTier]的山道仍被积雪封死。被埋的村落要等到开春才能寻到。', 'Silence returns to the mountains, but the roads of [epicenter_county.GetNameNoTier] are still sealed by snow. The buried villages will not be found until spring.'),
        'coastal_earthquake': ('海水终于退去，[epicenter_county.GetNameNoTier]的海岸却一片狼藉。咸水浸透了田地，渔船残骸散落在岸上。', 'The sea has withdrawn at last, but the coast of [epicenter_county.GetNameNoTier] lies in ruins. Salt water has soaked the fields and wrecked boats litter the shore.'),
        'volcanic_eruption': ('火山渐渐平息，[epicenter_county.GetNameNoTier]却被厚厚的火山灰覆盖。冷却的熔岩横亘在原野之上。', 'The volcano has quieted, but [epicenter_county.GetNameNoTier] lies under a thick blanket of ash, and cooled lava stretches across the fields.')},
    # 8001 加入预兆阶段
    '8001': {
        'bushfire': ('我收到消息，[epicenter_county.GetName]久旱无雨，山林中已有零星火头。' + N + N + '一旦起风，大火便会连成一片。我必须尽早准备，减轻即将到来的损失。', 'I have received word that [epicenter_county.GetName] has gone months without rain and small fires are already flaring in the hills.' + N + N + 'Once the wind rises, they will become a single blaze. I must prepare now to lessen the coming losses.'),
        'landslide': ('我收到消息，[epicenter_county.GetName]连日大雨，山坡上裂缝丛生，碎石不断滚落。' + N + N + '当地百姓惴惴不安。我必须趁山体崩塌之前，尽力转移人口。', 'I have received word that endless rain has cracked the slopes of [epicenter_county.GetName] and stones keep tumbling down.' + N + N + 'The people there are uneasy. I must move as many as I can before the mountain gives way.'),
        'snowstorm': ('我收到消息，寒潮已抵[epicenter_county.GetName]，大雪一场接着一场。' + N + N + '牧人正为牲畜的草料发愁。我必须在严冬真正到来之前，备好粮草与柴薪。', 'I have received word that a cold wave has reached [epicenter_county.GetName], bringing snowfall after snowfall.' + N + N + 'The herders fear for their fodder. I must lay in grain and firewood before the true winter arrives.'),
        'sandstorm': ('我收到消息，[epicenter_county.GetName]风势日强，天边已泛起昏黄的沙幕。' + N + N + '沙暴转眼即至。我必须让百姓提早护住水井与牲畜。', 'I have received word that the winds grow stronger in [epicenter_county.GetName] and a yellow curtain of sand looms on the horizon.' + N + N + 'The storm will soon be upon them. The people must protect their wells and herds while they can.'),
        'avalanche': ('我收到消息，[epicenter_county.GetName]的高山积雪已厚得异乎寻常，山谷中时有闷响。' + N + N + '山下的村落随时可能被埋。我必须尽快让他们撤离。', 'I have received word that the snow on the peaks of [epicenter_county.GetName] lies unusually deep, and dull rumbles echo through the valleys.' + N + N + 'The villages below could be buried at any moment. They must be evacuated quickly.'),
        'coastal_earthquake': ('我收到消息，[epicenter_county.GetName]沿岸地动不止，海水退得异乎寻常。' + N + N + '老渔人说，这是巨浪将至的征兆。我必须让沿海百姓尽快迁往高处。', 'I have received word that the ground shakes without end along the coast of [epicenter_county.GetName] and the sea has drawn strangely far back.' + N + N + 'Old fishermen say this heralds a great wave. The coastal folk must move to high ground at once.'),
        'volcanic_eruption': ('我收到消息，[epicenter_county.GetName]的火山山腹轰鸣，山顶浓烟滚滚。' + N + N + '大祸恐怕就在眼前。我必须尽快疏散山下的百姓。', 'I have received word that the volcano of [epicenter_county.GetName] roars from within and thick smoke billows from its peak.' + N + N + 'Disaster is surely at hand. The people below the mountain must be evacuated without delay.')},
    # 8002 加入冲击阶段（原版此段末尾带两个换行，后接通用段）
    '8002': {
        'bushfire': ('[epicenter_county.GetName]正被野火吞噬，林地与田舍一片片化为焦土，百姓扶老携幼四散逃难。' + N + N, '[epicenter_county.GetName] is being consumed by wildfire. Woods and farms burn one after another as families flee in every direction.' + N + N),
        'landslide': ('[epicenter_county.GetName]的山体接连崩塌，道路断绝，许多村落已被土石掩埋。' + N + N, 'The slopes of [epicenter_county.GetName] collapse one after another. The roads are cut and many villages already lie buried.' + N + N),
        'snowstorm': ('[epicenter_county.GetName]风雪不止，牲畜成群冻毙，被困的人家断了柴粮。' + N + N, 'The blizzard rages on in [epicenter_county.GetName]. Herds freeze to death and trapped households have run out of food and fuel.' + N + N),
        'sandstorm': ('[epicenter_county.GetName]黄沙蔽日，田地与水井被一一掩埋，行旅断绝。' + N + N, 'Sand blots out the sun over [epicenter_county.GetName]. Fields and wells are buried one by one and all travel has ceased.' + N + N),
        'avalanche': ('[epicenter_county.GetName]的山口被雪崩封死，谷中的村落与外界断了音讯。' + N + N, 'Avalanches have sealed the passes of [epicenter_county.GetName] and the valley villages are cut off from the world.' + N + N),
        'coastal_earthquake': ('[epicenter_county.GetName]的海岸被巨浪冲毁，城邑与渔村泡在咸水之中。' + N + N, 'Great waves have smashed the coast of [epicenter_county.GetName], leaving its towns and fishing villages standing in salt water.' + N + N),
        'volcanic_eruption': ('[epicenter_county.GetName]的火山仍在喷发，熔岩与火山灰吞没了山下的一切。' + N + N, 'The volcano of [epicenter_county.GetName] is still erupting, and lava and ash have swallowed everything below it.' + N + N)},
    # 8003 加入恢复阶段
    '8003': {
        'bushfire': ('烧毁的屋舍、焦黑的田野、无家可归的灾民……' + N + N + '这就是[epicenter_county.GetNameNoTier]在野火过后的模样。', 'Burned homes, blackened fields, families with nowhere to go...' + N + N + 'This is [epicenter_county.GetNameNoTier] after the wildfire.'),
        'landslide': ('被掩埋的村落、断绝的道路、在泥石中翻找亲人的幸存者……' + N + N + '这就是[epicenter_county.GetNameNoTier]在山崩过后的模样。', 'Buried villages, broken roads, survivors digging through the mud for their kin...' + N + N + 'This is [epicenter_county.GetNameNoTier] after the landslide.'),
        'snowstorm': ('倒毙的牲畜、压塌的屋顶、饥寒交迫的牧人……' + N + N + '这就是[epicenter_county.GetNameNoTier]在雪灾过后的模样。', 'Dead herds, collapsed roofs, herders starving in the cold...' + N + N + 'This is [epicenter_county.GetNameNoTier] after the blizzard.'),
        'sandstorm': ('半埋的屋舍、填平的水井、被风沙毁掉的庄稼……' + N + N + '这就是[epicenter_county.GetNameNoTier]在沙暴过后的模样。', 'Half-buried homes, choked wells, crops ruined by the sand...' + N + N + 'This is [epicenter_county.GetNameNoTier] after the sandstorm.'),
        'avalanche': ('封死的山道、埋在雪下的村落、迟迟等不到的援手……' + N + N + '这就是[epicenter_county.GetNameNoTier]在雪崩过后的模样。', 'Sealed passes, villages under the snow, help that never seems to come...' + N + N + 'This is [epicenter_county.GetNameNoTier] after the avalanche.'),
        'coastal_earthquake': ('冲毁的码头、浸透咸水的田地、海滩上的累累尸骨……' + N + N + '这就是[epicenter_county.GetNameNoTier]在海啸过后的模样。', 'Shattered docks, fields soaked in brine, bodies strewn along the beach...' + N + N + 'This is [epicenter_county.GetNameNoTier] after the tsunami.'),
        'volcanic_eruption': ('覆满火山灰的原野、凝固的熔岩、无处可归的灾民……' + N + N + '这就是[epicenter_county.GetNameNoTier]在火山喷发过后的模样。', 'Fields buried in ash, rivers of cooled lava, refugees with nowhere to go...' + N + N + 'This is [epicenter_county.GetNameNoTier] after the eruption.')},
}

# 预兆事件：(编号, 标题简中, 标题英文, 正文简中, 正文英文, 第三选项简中, 第三选项英文)
WARN_EVENTS = [
    ('7101', '天干物燥', 'Tinder-Dry',
     '[epicenter_county.GetNameNoTier]已经数月没有下雨。我路过时，见路旁的草木枯黄焦脆，一脚踩下去便碎成齑粉。' + N + N + '乡民们说，山里已经冒过几回烟，都被及时扑灭了。可这样的天气，谁也说不准下一次会怎样。',
     'It has not rained in [epicenter_county.GetNameNoTier] for months. The grass by the road is so dry it crumbles to dust underfoot.' + N + N + 'The villagers say smoke has risen from the hills several times already, and each time it was put out in time. In weather like this, no one can say what will happen next.',
     '火势一起，便不可收拾。', 'Once it catches, nothing will stop it.'),
    ('7102', '鸟兽奔逃', 'The Animals Flee',
     '猎户们说，[epicenter_county.GetNameNoTier]山里的野兽成群往外跑，鹿和狐狸竟从村口跑过，全然不怕人。' + N + N + '远处的山脊上隐隐泛着红光，风里带着一股焦糊味。',
     'Hunters say the beasts in the hills of [epicenter_county.GetNameNoTier] are fleeing in droves. Deer and foxes run straight past the villages, heedless of people.' + N + N + 'A red glow flickers along the distant ridges and the wind smells of burning.',
     '禽兽尚知避祸，何况人乎？', 'If beasts know to flee, so should we.'),
    ('7111', '山鸣石落', 'Groaning Mountains',
     '[epicenter_county.GetNameNoTier]的雨已经下了半个多月。山坡上的泥土被泡得松软，不时有石块滚下来，砸在路上。' + N + N + '昨夜，山里传来一阵沉闷的响声，像是有什么东西在地底下翻身。',
     'The rain in [epicenter_county.GetNameNoTier] has fallen for more than half a month. The slopes have turned to soft mud and stones keep rolling onto the roads.' + N + N + 'Last night a dull groan sounded from the mountain, as if something were turning over beneath the earth.',
     '山将崩矣，速徙其民。', 'The mountain will fall. Move the people.'),
    ('7121', '猎户空归', 'Empty-Handed Hunters',
     '[epicenter_county.GetNameNoTier]的猎户们一连几日空手而归。他们说，林中的雪已经没过膝盖，野兽都不知躲到哪里去了。' + N + N + '老人们看着阴沉的天色直摇头：今年的冬天，怕是要比往年难熬得多。',
     'For days the hunters of [epicenter_county.GetNameNoTier] have come home empty-handed. The snow in the woods is knee-deep, they say, and the game has vanished.' + N + N + 'The elders look at the leaden sky and shake their heads. This winter will be far harder than most.',
     '严冬将至，宜早备之。', 'A hard winter comes. Prepare early.'),
    ('7122', '柴薪告罄', 'Running Out of Firewood',
     '寒风已经刮了许多天，[epicenter_county.GetNameNoTier]家家户户的柴堆一天比一天矮。有人开始拆下篱笆和旧家什烧火取暖。' + N + N + '可天上的雪仍在下，看不出有停的意思。',
     'The cold wind has blown for many days and the woodpiles of [epicenter_county.GetNameNoTier] shrink by the day. Some have begun burning fences and old furniture for warmth.' + N + N + 'Yet the snow keeps falling, with no sign of stopping.',
     '冻馁之患，近在眼前。', 'Cold and hunger are at the door.'),
    ('7131', '黄风蔽日', 'Yellow Wind',
     '[epicenter_county.GetNameNoTier]的天色一连几天都是昏黄的。正午时分，太阳也只剩下一个模糊的白点。' + N + N + '商队纷纷停下脚步，等着风势过去。可驼夫们说，真正的大风还在后头。',
     'For days the sky over [epicenter_county.GetNameNoTier] has been a dull yellow. Even at noon the sun is only a pale smudge.' + N + N + 'The caravans have halted to wait out the wind, but the camel drivers say the real storm is still to come.',
     '黄沙将至，宜闭户以待。', 'The sands come. Bar the doors.'),
    ('7141', '积雪压山', 'Snow-Laden Peaks',
     '今年[epicenter_county.GetNameNoTier]的雪格外大。山顶的积雪堆成了厚厚的雪檐，悬在山谷之上。' + N + N + '山里的人说，这几天常能听见雪层断裂的闷响。没有人敢再走那条山道了。',
     'The snow in [epicenter_county.GetNameNoTier] has been unusually heavy this year. Thick cornices hang from the peaks above the valleys.' + N + N + 'The mountain folk say they often hear the dull crack of shifting snow. No one dares take the mountain road anymore.',
     '雪崩一至，谷中无遗。', 'When it falls, the valley is lost.'),
    ('7151', '海鸟离岸', 'Seabirds Leave the Shore',
     '[epicenter_county.GetNameNoTier]沿岸的海鸟成群飞向内陆，渔人的船也打不到鱼了。' + N + N + '昨日地面微微摇晃了几下，海水随即退得老远，露出了从未见过的礁石。老渔人见了，脸色煞白。',
     'The seabirds of [epicenter_county.GetNameNoTier] are flying inland in great flocks and the fishermen catch nothing.' + N + N + 'Yesterday the ground shook a little, and then the sea drew back farther than anyone had ever seen, baring rocks no one knew were there. The old fishermen went pale.',
     '海兆如此，大浪必至。', 'Such signs mean a great wave.'),
    ('7161', '山腹轰鸣', 'The Mountain Roars',
     '[epicenter_county.GetNameNoTier]的那座大山近来很不安宁。山腹里时常传出雷鸣般的轰响，山顶日夜冒着白烟。' + N + N + '山脚下的泉水变得滚烫，带着一股硫磺的气味。乡民们焚香祷告，求山神息怒。',
     'The great mountain of [epicenter_county.GetNameNoTier] has grown restless. Thunder rumbles from within it and white smoke rises from its peak day and night.' + N + N + 'The springs at its foot run scalding hot and stink of sulfur. The villagers burn incense and beg the mountain spirit to be appeased.',
     '地火将发，不可久留。', 'The earth-fire stirs. We cannot stay.'),
]

GENERAL = {
    'zh': [
        ('hd_nd_recovery_situation_phase_desc', '灾难过后，全面的损失才逐渐显现。财产与生计毁于一旦，臣民满怀怨愤；废墟阻碍了重建，人口与劳力的伤亡拖慢了恢复。'),
        ('hd_nd_5101_desc_end', '我的' + REL + '落后了一步，眼中满是惊恐。在一切吞没我们之前，只来得及救出一人。'),
        ('hd_nd_5102_desc_remote', '领地里充斥着关于[situation.GetNameNoTooltip]的可怕传言。灾区死伤枕藉，连贵族和廷臣也未能幸免。我虽远离最惨烈的地方，损失仍然触目惊心。'),
        ('hd_nd_5901_t', '[situation.GetNameNoTooltip]：天灾降临'),
        ('hd_nd_8002_a_tt', '[situation.GetNameNoTooltip]仍在持续。'),
        ('hd_nd_8003_a_tt', '[situation.GetNameNoTooltip]已经平息。'),
        ('rule_hd_nd_more_disasters', '@disaster!其他天灾'),
        ('rule_hd_nd_more_disasters_desc', '野火、山崩、雪灾、沙暴、雪崩、海啸、火山喷发七种[natural_disasters|E]的发生概率。原版的地震与洪水另有规则。'),
        ('setting_hd_nd_more_disasters_regular', '默认'),
        ('setting_hd_nd_more_disasters_regular_desc', '七种天灾会以正常概率发生。'),
        ('setting_hd_nd_more_disasters_few', '罕见'),
        ('setting_hd_nd_more_disasters_few_desc', '七种天灾发生概率减半。'),
        ('setting_hd_nd_more_disasters_disabled', '禁用'),
        ('setting_hd_nd_more_disasters_disabled_desc', '不会发生这七种天灾。'),
    ],
    'en': [
        ('hd_nd_recovery_situation_phase_desc', 'Once the disaster has passed, its full toll comes to light. With property and livelihoods ruined, subjects grow bitter; the wreckage hampers rebuilding, and the loss of people and labor delays recovery.'),
        ('hd_nd_5101_desc_end', 'My ' + REL + ' is a step behind, eyes wide with terror. There is only time to save one of us before it all comes down.'),
        ('hd_nd_5102_desc_remote', 'The realm is full of dreadful rumors about the [situation.GetNameNoTooltip]. The dead lie thick in the stricken lands, and not even nobles and courtiers were spared. Though I am far from the worst of it, the losses are staggering.'),
        ('hd_nd_5901_t', '[situation.GetNameNoTooltip]: Disaster Strikes'),
        ('hd_nd_8002_a_tt', 'The [situation.GetNameNoTooltip] continues.'),
        ('hd_nd_8003_a_tt', 'The [situation.GetNameNoTooltip] has passed.'),
        ('rule_hd_nd_more_disasters', '@disaster!Other Disasters'),
        ('rule_hd_nd_more_disasters_desc', 'How often seven kinds of [natural_disasters|E] occur: wildfires, landslides, blizzards, sandstorms, avalanches, tsunamis and volcanic eruptions. Vanilla earthquakes and floods have their own rules.'),
        ('setting_hd_nd_more_disasters_regular', 'Default'),
        ('setting_hd_nd_more_disasters_regular_desc', 'The seven disasters occur at normal rates.'),
        ('setting_hd_nd_more_disasters_few', 'Rare'),
        ('setting_hd_nd_more_disasters_few_desc', 'The seven disasters occur half as often.'),
        ('setting_hd_nd_more_disasters_disabled', 'Disabled'),
        ('setting_hd_nd_more_disasters_disabled_desc', 'The seven disasters never occur.'),
    ],
}


def rows(lang):
    i = 0 if lang == 'zh' else 1
    out = []
    a = out.append
    for t in T:
        n = NAME[t][i]
        a('')
        a('# %s %s' % (t, NAME[t][0]))
        a('situation_type_natural_disaster_%s: "$natural_disaster_%s_situation$"' % (t, t))
        a('situation_natural_disaster_%s: "$natural_disaster_%s_situation$"' % (t, t))
        a('situation_type_natural_disaster_%s_desc: "%s"' % (t, TYPE_DESC[t][i]))
        a('situation_natural_disaster_%s_desc: "$situation_type_natural_disaster_%s_desc$"' % (t, t))
        a('natural_disaster_%s_situation: "%s%s"' % (t, EPI, n if i == 0 else ' ' + n))
        a('natural_disaster_%s_situation_desc: "$situation_type_natural_disaster_%s_desc$"' % (t, t))
        a('natural_disaster_%s_warning_situation_phase: "%s"' % (t, '先兆' if i == 0 else 'Warning Signs'))
        a('natural_disaster_%s_warning_situation_phase_desc: "%s"' % (t, WARNING_DESC[t][i]))
        a('natural_disaster_%s_impact_situation_phase: "%s"' % (t, '影响' if i == 0 else 'Impact'))
        a('natural_disaster_%s_impact_situation_phase_desc: "%s"' % (t, IMPACT_DESC[t][i]))
        a('natural_disaster_%s_recovery_situation_phase: "%s"' % (t, '恢复' if i == 0 else 'Recovery'))
        a('natural_disaster_%s_recovery_situation_phase_desc: "$hd_nd_recovery_situation_phase_desc$"' % t)
        a('natural_disaster_%s_affected_ruler: "%s#weak %s#!"' % (t, '灾难：' if i == 0 else 'Disaster: ', n))
        a('natural_disaster_%s_affected_vassal: "$natural_disaster_%s_affected_ruler$"' % (t, t))
        a('natural_disaster_%s_severity_type: "%s"' % (t, (n + '严重程度：') if i == 0 else (n + ' Severity:')))
        a('natural_disaster_%s_sub_region_disaster_area: "$natural_disaster_earthquake_sub_region_disaster_area$"' % t)
        a('natural_disaster_%s_sub_region_disaster_area_desc: "$natural_disaster_earthquake_sub_region_disaster_area_desc$"' % t)
        a('natural_disaster_%s_sub_region_disaster_neighbours: "$natural_disaster_earthquake_sub_region_disaster_neighbours$"' % t)
        for g in ('affected_ruler', 'affected_vassal'):
            a('natural_disaster_%s_participant_group_%s: "$natural_disaster_earthquake_participant_group_%s$"' % (t, g, g))
            a('natural_disaster_%s_participant_group_%s_desc: "$natural_disaster_earthquake_participant_group_%s_desc$"' % (t, g, g))
        # 大工程
        gp = 'great_project_type_great_project_%s' % t
        a('%s: "%s%s"' % (gp, GPEPI, (n + '救援') if i == 0 else ' ' + n + ' Relief'))
        if i == 0:
            a('%s_desc: "必须采取措施减轻%s的影响。为了保护国家与人民，统治者必须资助[great_project_contributions|E]，并号召其他[situation_participant_groups|E]参与赈灾。"' % (gp, n))
        else:
            a('%s_desc: "Measures must be taken to lessen the effects of the %s. To protect realm and people, rulers must fund [great_project_contributions|E] and call on other [situation_participant_groups|E] to join the relief."' % (gp, n.lower()))
        for c in ('recovery', 'reconstruction', 'resettlement', 'aid', 'minister_sends_aid', 'memorial'):
            a('%s_contribution_%s: "$great_project_type_great_project_earthquake_contribution_%s$"' % (gp, c, c))
        a('%s_contribution_cleanup: "%s"' % (gp, CLEANUP[t][i]))
        # 县修正
        for k in range(3):
            a('hd_nd_%s_%d_county_modifier: "%s"' % (t, k + 1, MOD[t][i][k]))
            d = ('该县遭遇了%s。' % MOD_DESC[t][0][k]) if i == 0 else ('This county has suffered %s.' % MOD_DESC[t][1][k])
            a('hd_nd_%s_%d_county_modifier_desc: "%s%s$tgp_natural_disaster_cleanup_tt$"' % (t, k + 1, d, N))
        # 死因
        a('hd_nd_death_%s: "%s"' % (t, DEATH[t][i]))
        # 幸存记忆
        if i == 0:
            a('hd_nd_survived_disaster_memory_desc_%s: "我在%s经历了%s%s并幸存下来"' % (t, LOC, MEMEPI, n))
            a('hd_nd_survived_disaster_memory_desc_%s_second_perspective: "你在%s经历了%s%s并幸存下来"' % (t, LOC, MEMEPI, n))
            a('hd_nd_survived_disaster_memory_desc_%s_third_perspective: "[owner.GetTitledFirstName]在%s经历了%s%s并幸存下来"' % (t, LOC, MEMEPI, n))
            a('hd_nd_warning_tt_%s: "[epicenter_county.GetNameNoTier]即将遭遇%s"' % (t, WARN_TT[t][0]))
            a('hd_nd_8001_t_%s: "[epicenter_county.GetNameNoTierNoTooltip]：%s"' % (t, T8001[t][0]))
        else:
            a('hd_nd_survived_disaster_memory_desc_%s: "I survived the %s %s while in %s"' % (t, MEMEPI, n, LOC))
            a('hd_nd_survived_disaster_memory_desc_%s_second_perspective: "You survived the %s %s while in %s"' % (t, MEMEPI, n, LOC))
            a('hd_nd_survived_disaster_memory_desc_%s_third_perspective: "[owner.GetTitledFirstName] survived the %s %s while in %s"' % (t, MEMEPI, n, LOC))
            a('hd_nd_warning_tt_%s: "[epicenter_county.GetNameNoTier] will soon be struck by %s"' % (t, WARN_TT[t][1]))
            a('hd_nd_8001_t_%s: "[epicenter_county.GetNameNoTierNoTooltip]: %s"' % (t, T8001[t][1]))
        for k in ('5101', '5102', '5111', '6901', '8001', '8002', '8003'):
            a('hd_nd_%s_desc_%s: "%s"' % (k, t, EV[k][t][i]))
    a('')
    a('# 通用')
    for k, v in GENERAL[lang]:
        a('%s: "%s"' % (k, v))
    a('')
    a('# 预兆事件 7101–7161')
    for ev, tz, te, dz, de, cz, ce in WARN_EVENTS:
        a('hd_nd_%s_t: "[epicenter_county.GetNameNoTierNoTooltip]%s"' % (ev, ('：' + tz) if i == 0 else (': ' + te)))
        a('hd_nd_%s_desc: "%s"' % (ev, dz if i == 0 else de))
        a('hd_nd_%s_c: "%s"' % (ev, cz if i == 0 else ce))
    return out


def write(path, header, lines):
    with open(path, 'w', encoding='utf-8-sig', newline='\n') as f:
        f.write(header + '\n')
        f.write(' # 本文件由 tools/hd_nd/gen_hd_nd_loc.py 生成；改文本请改生成器后重跑。\n')
        for l in lines:
            f.write((' ' + l if l else '') + '\n')


write(os.path.join(ROOT, 'localization', 'simp_chinese', 'hd_nd_l_simp_chinese.yml'), 'l_simp_chinese:', rows('zh'))
write(os.path.join(ROOT, 'localization', 'english', 'zz_tr_hd_nd_l_english.yml'), 'l_english:', rows('en'))
print('ok')
