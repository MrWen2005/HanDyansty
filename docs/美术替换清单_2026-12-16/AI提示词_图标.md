# AI 提示词：图标

每个代码块是一条完整的提示词，整段复制即可，不用再拼接。画风依据和后期处理见 `画风分析与使用说明.md`，排除词也在那里。编号与 `美术替换清单.md` 对应，字母后缀是同一条里拆出的各张图。

**特质类（K7、K9）只让 AI 画器物**，底布用原版空白底图，由 `tools/hd_trait_art/compose_trait_icon.py` 合成，用法见 `画风分析与使用说明.md`。

文件名分两种：清单里注明“覆盖同名文件”的（活动、阶段、书签按钮、列阵特质、幕府职事、灾害图标）沿用现名；其余是建议的新名，放进去后还要改脚本里的引用。

## 目录

| 编号段 | 内容 | 张数 | 成品尺寸 | 放置目录 |
|---|---|---|---|---|
| S3～S8 | 故事图标 | 6 | 128×128 | `icons/story_cycles/` |
| L7～L7 | 凉州局势类型图标 | 1 | 240×240 | `icons/situation_types/` |
| L8a～L8f | 凉州阶段图标 | 6 | 140×140 | `icons/situations/hd_lz/` |
| L9a～L9f | 凉州参与者分组图标 | 6 | 60×60 | `icons/situations/hd_lz/` |
| L10a～L10g | 凉州阶段效果小图标 | 7 | 100×100 | `icons/situations/hd_lz/` |
| L11a～L11h | 凉州窗口装饰 | 8 | 见各条 | `window_hd_lz/` |
| Y4a～Y4d | 衣冠南渡阶段图标 | 4 | 140×140 | `icons/situation_types/` |
| Y5a～Y5e | 衣冠南渡政权分组图标 | 5 | 60×60 | `icons/flat_icons/` |
| N2a～N2b | 饥荒、黄河图标 | 2 | 240×240 | `icons/situation_types/` |
| H1～H5 | 活动图标 | 5 | 80×80 | `icons/activities/` |
| H1h～H6h | 活动标题图标 | 6 | 164×164 | `icons/activities/` |
| H7a～H7B | 活动阶段图标 | 28 | 140×140 | `icons/activity_phases/` |
| H8～H8 | 竞渡选项分类图标 | 1 | 96×120 | `icons/activity_option_categories/` |
| K1a～K1m | 剧本按钮 | 13 | 580×160 | `icons/bookmark_buttons/` |
| K2a～K2l | 战争借口图标 | 12 | 60×60 | `icons/casus_bellis/` |
| K3a～K3M | 人物互动图标 | 39 | 120×120 | `icons/character_interactions/` |
| K4a～K4i | 礼仪（信仰）图标 | 9 | 100×100 | `icons/faith/` |
| K5a～K5k | 建筑图标 | 11 | 128×128 | `icons/building_types/special_buildings/` |
| K6a～K6c | 庄园建筑外观 | 3 | 813×511 | `window_domiciles/` |
| K7a～K7r | 列阵将领特质 | 18 | 120×120 | `icons/traits/` |
| K7at～K7rt | 列阵熟练度小图标 | 18 | 60×60 | `icons/trait_level_tracks/` |
| K8a～K8e | 幕府职事图标 | 5 | 60×60 | `icons/character_interactions/` |
| K9a～K9g | 人物特质图标 | 7 | 120×120 | `icons/traits/` |
| K10a～K10b | 派系战争借口 | 2 | 60×60 | `icons/casus_bellis/` |
| B12a～B12l | 学派革新图标 | 12 | 180×120 | `icons/culture_innovations/` |
| B13a～B13g | 灾害图标 | 7 | 240×240 | `icons/situation_types/` |
| B14a～B14g | 灾后重建工程图标 | 7 | 120×120 | `icons/great_projects/` |

## 故事图标

成品 128×128，生成 1024×1024，放 `icons/story_cycles/`。

**S3　武略传记**　`story_icon_hd_jiangshuai.dds`

```text
Game UI icon of an ancient Chinese bronze tiger tally, a crouching tiger split lengthwise into two matching halves, lying over a sheathed ring-pommel dao in a plain, straight, narrow black lacquer scabbard of even width, no tassels. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. The dao is a Han dynasty ring-pommel dao: perfectly straight, narrow, single-edged, of even width from hilt to tip, short angled tip, plain ring pommel, no crossguard. Not curved, not a sabre, not a broad-bladed dao. No text, no lettering, no border, no watermark.
```

**S4　朝堂传记、帝国的危机**　`story_icon_hd_miaotang.dds`

```text
Game UI icon of a black gauze Han official's jinxian cap with its sloping ridged crown, resting on a pale ivory court tablet tied with a dark red cord. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**S5　隐居**　`story_icon_hd_yinshi.dds`

```text
Game UI icon of a half-unrolled bundle of bamboo slips lying against a simple black lacquered seven-string guqin, with one small pine sprig. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**S6　求仙**　`story_icon_hd_qiuxian.dds`

```text
Game UI icon of a Han gilt-bronze boshan incense burner, its lid shaped as layered mountain peaks, one thin curl of pale smoke rising. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**S7　立储纷争**　`story_icon_hd_lichu.dds`

```text
Game UI icon of one gold turtle-knob seal with a vermilion silk ribbon, the ribbon pulled taut in two opposite directions and starting to fray. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**S8　权臣**　`story_icon_hd_quanchen.dds`

```text
Game UI icon of a ceremonial bronze yue battle-axe standing upright behind a pair of black silk court shoes and a sheathed jade-fitted jian sword. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

## 凉州局势类型图标

成品 240×240，生成 1024×1024，放 `icons/situation_types/`。

**L7　凉州胡汉之争；“边衅将开”阶段共用**　`hd_lz_liangzhou.dds`

```text
Game UI icon of a Han imperial envoy's staff with three tiers of shaggy red yak-hair tassels crossed with a steppe bone-tipped horn bow, bound together by one knotted leather thong. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

## 凉州阶段图标

成品 140×140，生成 1024×1024，放 `icons/situations/hd_lz/`。

**L8a　羌胡杂处**　`hd_lz_zachu.dds`

```text
Game UI icon of a small black felt nomad tent standing side by side with a small grey-tiled Han farmhouse of rammed earth, placed in front of an irregular torn patch of dull, faded brown-ochre coarse wool that peeks out behind it, low saturation, no printed pattern. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Centred, objects overlapping the cloth edges, filling about 85 percent of a square frame. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**L8b　吏民侵渔**　`hd_lz_qinyu.dds`

```text
Game UI icon of a clerk's hand in a wide dark sleeve gripping the rope halter of a brown ox, with a wooden tax tally hanging from the rope, placed in front of an irregular torn patch of dull, faded brown-ochre coarse wool that peeks out behind it, low saturation, no printed pattern. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Centred, objects overlapping the cloth edges, filling about 85 percent of a square frame. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**L8c　胡汉相攻**　`hd_lz_xianggong.dds`

```text
Game UI icon of a Han iron ji halberd and a nomad lance with a horsehair tuft clashing, crossing only once near the blades with a small spark, not tied, no rope or binding, placed in front of an irregular torn patch of dull, faded brown-ochre coarse wool that peeks out behind it, low saturation, no printed pattern. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Centred, objects overlapping the cloth edges, filling about 85 percent of a square frame. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. Each ji halberd has a straight vertical spike and one straight, narrow side blade at a right angle, not curved, not a sickle, not an axe. No text, no lettering, no border, no watermark.
```

**L8d　汉人占优**　`hd_lz_han_advantage.dds`

```text
Game UI icon of an upright red Han war banner with a plain swallow-tailed edge on a bronze-tipped pole, planted over a fallen wolf-tail standard, placed in front of an irregular torn patch of dull, faded brown-ochre coarse wool that peeks out behind it, low saturation, no printed pattern. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Centred, objects overlapping the cloth edges, filling about 85 percent of a square frame. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**L8e　胡人占优**　`hd_lz_hu_advantage.dds`

```text
Game UI icon of an upright nomad standard topped by a bronze wolf head and hanging wolf tails, planted over a torn red Han banner, placed in front of an irregular torn patch of dull, faded brown-ochre coarse wool that peeks out behind it, low saturation, no printed pattern. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Centred, objects overlapping the cloth edges, filling about 85 percent of a square frame. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**L8f　羁縻相安**　`hd_lz_xiangan.dds`

```text
Game UI icon of a folded bolt of pale patterned silk laid across the saddle of a small sturdy bay horse, calm and balanced composition, placed in front of an irregular torn patch of dull, faded brown-ochre coarse wool that peeks out behind it, low saturation, no printed pattern. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Centred, objects overlapping the cloth edges, filling about 85 percent of a square frame. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

## 凉州参与者分组图标

成品 60×60，生成 1024×1024，放 `icons/situations/hd_lz/`。

**L9a　汉人领袖**　`hd_lz_han_leader_group.dds`

```text
Round black badge icon: a solid black circle filling the frame, with a flat mid-grey stencil pictogram of a square seal with a turtle-shaped knob and two ribbon tails, under a small canopy centred inside it. Two flat tones only, bold simplified shapes, even-width gaps, no shading, no gradients. Pure white background outside the circle. Readable at 40 pixels. No text.
```

**L9b　胡人领袖**　`hd_lz_hu_leader_group.dds`

```text
Round black badge icon: a solid black circle filling the frame, with a flat mid-grey stencil pictogram of a wolf head in profile under a row of three upright feathers centred inside it. Two flat tones only, bold simplified shapes, even-width gaps, no shading, no gradients. Pure white background outside the circle. Readable at 40 pixels. No text.
```

**L9c　朝廷力量**　`hd_lz_court_group.dds`

```text
Round black badge icon: a solid black circle filling the frame, with a flat mid-grey stencil pictogram of a Han palace que gate tower with two stacked tiled roofs centred inside it. Two flat tones only, bold simplified shapes, even-width gaps, no shading, no gradients. Pure white background outside the circle. Readable at 40 pixels. No text.
```

**L9d　内附胡人**　`hd_lz_neifu_group.dds`

```text
Round black badge icon: a solid black circle filling the frame, with a flat mid-grey stencil pictogram of a round felt tent beneath a tasselled envoy's staff centred inside it. Two flat tones only, bold simplified shapes, even-width gaps, no shading, no gradients. Pure white background outside the circle. Readable at 40 pixels. No text.
```

**L9e　汉人军阀**　`hd_lz_han_warlord_group.dds`

```text
Round black badge icon: a solid black circle filling the frame, with a flat mid-grey stencil pictogram of a square seal with a turtle-shaped knob, simplified, without canopy or ribbons centred inside it. Two flat tones only, bold simplified shapes, even-width gaps, no shading, no gradients. Pure white background outside the circle. Readable at 40 pixels. No text.
```

**L9f　胡人军阀**　`hd_lz_hu_warlord_group.dds`

```text
Round black badge icon: a solid black circle filling the frame, with a flat mid-grey stencil pictogram of a wolf head in profile, simplified, without feathers centred inside it. Two flat tones only, bold simplified shapes, even-width gaps, no shading, no gradients. Pure white background outside the circle. Readable at 40 pixels. No text.
```

## 凉州阶段效果小图标

成品 100×100，生成 1024×1024，放 `icons/situations/hd_lz/`。

**L10a　羌胡杂处**　`situation_modifier_hd_lz_zachu.dds`

```text
Round cloth badge icon: a solid disc of dusty steel-blue woven linen with a slightly darker rim, and a flat dark charcoal stencil silhouette of a nomad tent beside a tiled farmhouse printed in its centre. Subtle fabric weave texture, no other colours, no lighting effects. Bold simplified shape filling about 70 percent of the disc. Plain white background outside the disc. No text.
```

**L10b　吏民侵渔、边衅将开**　`situation_modifier_hd_lz_qinyu.dds`

```text
Round cloth badge icon: a solid disc of dusty steel-blue woven linen with a slightly darker rim, and a flat dark charcoal stencil silhouette of an ox head with a rope halter printed in its centre. Subtle fabric weave texture, no other colours, no lighting effects. Bold simplified shape filling about 70 percent of the disc. Plain white background outside the disc. No text.
```

**L10c　胡汉相攻**　`situation_modifier_hd_lz_xianggong.dds`

```text
Round cloth badge icon: a solid disc of dusty steel-blue woven linen with a slightly darker rim, and a flat dark charcoal stencil silhouette of a crossed ji halberd and tufted lance printed in its centre. Subtle fabric weave texture, no other colours, no lighting effects. Bold simplified shape filling about 70 percent of the disc. Plain white background outside the disc. Each ji halberd has a straight vertical spike and one straight, narrow side blade at a right angle, not curved, not a sickle, not an axe. No text.
```

**L10d　汉人占优**　`situation_modifier_hd_lz_han.dds`

```text
Round cloth badge icon: a solid disc of dusty steel-blue woven linen with a slightly darker rim, and a flat dark charcoal stencil silhouette of an upright swallow-tailed war banner printed in its centre. Subtle fabric weave texture, no other colours, no lighting effects. Bold simplified shape filling about 70 percent of the disc. Plain white background outside the disc. No text.
```

**L10e　胡人占优**　`situation_modifier_hd_lz_hu.dds`

```text
Round cloth badge icon: a solid disc of dusty steel-blue woven linen with a slightly darker rim, and a flat dark charcoal stencil silhouette of an upright wolf-tail standard printed in its centre. Subtle fabric weave texture, no other colours, no lighting effects. Bold simplified shape filling about 70 percent of the disc. Plain white background outside the disc. No text.
```

**L10f　羁縻相安**　`situation_modifier_hd_lz_xiangan.dds`

```text
Round cloth badge icon: a solid disc of dusty steel-blue woven linen with a slightly darker rim, and a flat dark charcoal stencil silhouette of a saddled horse standing calmly printed in its centre. Subtle fabric weave texture, no other colours, no lighting effects. Bold simplified shape filling about 70 percent of the disc. Plain white background outside the disc. No text.
```

**L10g　军事类通用（凉州、衣冠南渡共用）**　`situation_modifier_hd_military.dds`

```text
Round cloth badge icon: a solid disc of dusty steel-blue woven linen with a slightly darker rim, and a flat dark charcoal stencil silhouette of two Han soldiers' heads in profile wearing lamellar iron helmets with neck guards printed in its centre. Subtle fabric weave texture, no other colours, no lighting effects. Bold simplified shape filling about 70 percent of the disc. Plain white background outside the disc. No text.
```

## 凉州窗口装饰

成品 见各条，生成 1024×1024（横幅按比例），放 `window_hd_lz/`。

**L11a　汉方徽标**　`hd_lz_han_icon.dds`　240×240

```text
Game UI icon of a round dark red lacquer disc with black cloud-scroll painting, a gold turtle-knob seal set in the centre. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**L11b　胡方徽标**　`hd_lz_hu_icon.dds`　240×240

```text
Game UI icon of a round nomad bronze-gold plaque with a tiger biting a mountain goat in openwork animal style, set on dark blue felt. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**L11c　汉方底纹**　`hd_lz_han_pattern.dds`　512×512

```text
Seamless tileable textile pattern of Han dynasty swirling cloud-scroll motifs with small paired birds, as on lacquerware. Flat pure white motifs on pure black, one large motif in the centre and quarter motifs at the four corners, bold simplified shapes, no shading, no grey, square tile. No text.
```

**L11d　胡方底纹**　`hd_lz_hu_pattern.dds`　512×512

```text
Seamless tileable textile pattern of steppe animal-style motifs of curled wolves and leaping deer, as on Xiongnu bronze plaques. Flat pure white motifs on pure black, one large motif in the centre and quarter motifs at the four corners, bold simplified shapes, no shading, no grey, square tile. No text.
```

**L11e　汉方城墙条**　`hd_lz_han_wall.dds`　276×45

```text
Very long thin horizontal decorative strip, aspect ratio 6:1, showing the top of a rammed-earth Han city wall with plain square battlements and one tiny watchtower. Flat dark violet-grey painted silhouette with faint worn stone texture, low contrast, straight bottom edge, repeatable from left to right. Plain white background above it. No text.
```

**L11f　胡方营垒条**　`hd_lz_hu_wall.dds`　276×45

```text
Very long thin horizontal decorative strip, aspect ratio 6:1, showing a low nomad camp fence of wooden stakes and wagon wheels with felt tent tops. Flat dark violet-grey painted silhouette with faint worn stone texture, low contrast, straight bottom edge, repeatable from left to right. Plain white background above it. No text.
```

**L11g　分组旗**　`group_banner.dds`　280×300

```text
Game UI panel element: a hanging vertical cloth banner with a straight bottom edge and two short tails, narrow plain border, completely blank centre. Neutral mid-grey worn fabric texture only, so it can be tinted later, slightly lighter edge trim, small nicks along the edges, soft darkening at the top, perfectly frontal view. Plain white background. No symbols, no text.
```

**L11h　阶段横幅**　`phase_banner.dds`　600×120

```text
Game UI panel element: a long horizontal blank strip shaped like joined bamboo slips tied by two cords, an arrow-shaped notch dividing left and right halves. Neutral mid-grey worn fabric texture only, so it can be tinted later, slightly lighter edge trim, small nicks along the edges, soft darkening at the top, perfectly frontal view. Plain white background. No symbols, no text.
```

## 衣冠南渡阶段图标

成品 140×140，生成 1024×1024，放 `icons/situation_types/`。

**Y4a　逃亡**　`hd_yiguan_taowang.dds`

```text
Game UI icon of a two-wheeled ox cart loaded with bundles and scroll cases beside the bow of a small river boat with a woven mat awning. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**Y4b　冲突**　`hd_yiguan_chongtu.dds`

```text
Game UI icon of a broken iron ji halberd and a ring-pommel dao sword crossed over a dented lamellar iron helmet with a neck guard. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. The dao is a Han dynasty ring-pommel dao: perfectly straight, narrow, single-edged, of even width from hilt to tip, short angled tip, plain ring pommel, no crossguard. Not curved, not a sabre, not a broad-bladed dao. Each ji halberd has a straight vertical spike and one straight, narrow side blade at a right angle, not curved, not a sickle, not an axe. No text, no lettering, no border, no watermark.
```

**Y4c　停滞**　`hd_yiguan_tingzhi.dds`

```text
Game UI icon of two small timber watchtowers facing each other across a band of calm blue-grey river. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**Y4d　通用图标**　`hd_yiguan_nandu.dds`

```text
Game UI icon of a neatly folded dark blue scholar's robe with a black jinxian cap on top, tied into a travelling bundle. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

## 衣冠南渡政权分组图标

成品 60×60，生成 1024×1024，放 `icons/flat_icons/`。

**Y5a　汉化政权**　`hd_yiguan_grp_sinicized.dds`

```text
Solid black stencil pictogram of an imperial mianguan crown with hanging bead strings set above a round felt tent. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. The mianguan is a thin flat board over a low round cap pinned by one horizontal jade hairpin, with only a few short, thick bead strings hanging from its front and back edges; no belt, no buckle, not a top hat. No text.
```

**Y5b　胡人政权**　`hd_yiguan_grp_hu.dds`

```text
Solid black stencil pictogram of a round felt nomad tent with a wolf-tail standard beside it. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**Y5c　南方政权**　`hd_yiguan_grp_south.dds`

```text
Solid black stencil pictogram of a Chinese palace hall with a hipped tiled roof above two water waves. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**Y5d　北方汉人**　`hd_yiguan_grp_north_han.dds`

```text
Solid black stencil pictogram of a fortified wubao manor with high walls and two corner watchtowers. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**Y5e　沦陷区汉人**　`hd_yiguan_grp_occupied.dds`

```text
Solid black stencil pictogram of a walking refugee in a belted robe carrying a bundle on a shoulder pole. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

## 饥荒、黄河图标

成品 240×240，生成 1024×1024，放 `icons/situation_types/`。

**N2a　饥荒**　`natural_disaster_hd_famine.dds`

```text
Game UI icon of an empty overturned bronze fu cooking pot on cracked dry earth with three withered millet ears. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**N2b　黄河局势（主图标与兜底图标）**　`hd_huanghe.dds`

```text
Game UI icon of a broken earthen dyke with bamboo stone-filled gabions, muddy yellow river water surging through the gap in one curling wave. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

## 活动图标

成品 80×80，生成 1024×1024，放 `icons/activities/`。

**H1　封禅大典**　`activity_hd_hanfl_fengshan.dds`

```text
Game UI icon of a set of inscribed jade tablets bound with gold cords, lying on a square three-tiered earthen altar, no legible writing. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**H2　幸阙里**　`activity_hd_hanfl_queli.dds`

```text
Game UI icon of a bronze footed dou ritual vessel and a lacquered zu offering stand under a branch of apricot blossom. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**H3　元会**　`activity_hd_hanfl_yuanhui.dds`

```text
Game UI icon of a black and red lacquer winged-ear cup in front of a tall bronze hu wine vessel with ring handles. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**H4　大傩**　`activity_hd_nuo_imperial.dds`

```text
Game UI icon of the fearsome bronze exorcist mask of Fangxiangshi with four golden eyes, framed by shaggy bearskin. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**H5　傩仪**　`activity_hd_nuo_local.dds`

```text
Game UI icon of a carved and painted wooden nuo mask with bulging eyes and bared teeth, red and black, with a small hand drum behind it. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

## 活动标题图标

成品 164×164，生成 1024×1024，放 `icons/activities/`。

**H1h　封禅大典**　`activity_hd_hanfl_fengshan_header.dds`

```text
Monochrome emblem icon of a set of jade tablets bound with cords on a square three-tiered altar. Painted only in pale parchment and old-gold tones with soft tonal shading, surrounded by one thick uniform near-black outline, with thinner near-black contour lines inside. Simple heraldic clarity, centred, filling about 80 percent of a square frame. Chinese Han dynasty design. Plain flat light grey background, no cast shadow. No text.
```

**H2h　幸阙里**　`activity_hd_hanfl_queli_header.dds`

```text
Monochrome emblem icon of a bronze footed dou ritual vessel under a branch of apricot blossom. Painted only in pale parchment and old-gold tones with soft tonal shading, surrounded by one thick uniform near-black outline, with thinner near-black contour lines inside. Simple heraldic clarity, centred, filling about 80 percent of a square frame. Chinese Han dynasty design. Plain flat light grey background, no cast shadow. No text.
```

**H3h　元会**　`activity_hd_hanfl_yuanhui_header.dds`

```text
Monochrome emblem icon of a winged-ear cup in front of a bronze hu wine vessel with ring handles. Painted only in pale parchment and old-gold tones with soft tonal shading, surrounded by one thick uniform near-black outline, with thinner near-black contour lines inside. Simple heraldic clarity, centred, filling about 80 percent of a square frame. Chinese Han dynasty design. Plain flat light grey background, no cast shadow. No text.
```

**H4h　大傩**　`activity_hd_nuo_imperial_header.dds`

```text
Monochrome emblem icon of a four-eyed exorcist mask framed by shaggy bearskin. Painted only in pale parchment and old-gold tones with soft tonal shading, surrounded by one thick uniform near-black outline, with thinner near-black contour lines inside. Simple heraldic clarity, centred, filling about 80 percent of a square frame. Chinese Han dynasty design. Plain flat light grey background, no cast shadow. No text.
```

**H5h　傩仪**　`activity_hd_nuo_local_header.dds`

```text
Monochrome emblem icon of a carved wooden nuo mask with bulging eyes and bared teeth. Painted only in pale parchment and old-gold tones with soft tonal shading, surrounded by one thick uniform near-black outline, with thinner near-black contour lines inside. Simple heraldic clarity, centred, filling about 80 percent of a square frame. Chinese Han dynasty design. Plain flat light grey background, no cast shadow. No text.
```

**H6h　竞渡**　`activity_hd_nanfeng_jingdu_header.dds`

```text
Monochrome emblem icon of a slender dragon boat seen from the side with a carved dragon prow and a row of paddles. Painted only in pale parchment and old-gold tones with soft tonal shading, surrounded by one thick uniform near-black outline, with thinner near-black contour lines inside. Simple heraldic clarity, centred, filling about 80 percent of a square frame. Chinese Han dynasty design. Plain flat light grey background, no cast shadow. No text.
```

## 活动阶段图标

成品 140×140，生成 1024×1024，放 `icons/activity_phases/`。

**H7a　封禅·斋戒**　`hd_hanfl_fengshan_phase_zhai.dds`

```text
Solid black stencil pictogram of a kneeling figure in a wide-sleeved robe and flat mianguan crown with hands joined, head bowed. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. The mianguan is a thin flat board over a low round cap pinned by one horizontal jade hairpin, with only a few short, thick bead strings hanging from its front and back edges; no belt, no buckle, not a top hat. No text.
```

**H7b　封禅·登封**　`hd_hanfl_fengshan_phase_feng.dds`

```text
Solid black stencil pictogram of a steep mountain peak with a winding stair leading to a square altar on the summit. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7c　封禅·禅梁父**　`hd_hanfl_fengshan_phase_shan.dds`

```text
Solid black stencil pictogram of a low rounded hill with a wide flat square altar and a rising plume of smoke. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7d　幸阙里·谒祠**　`hd_hanfl_queli_phase_ye.dds`

```text
Solid black stencil pictogram of a small ancestral temple hall with a tiled hipped roof and two steps, seen from the front. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7e　幸阙里·大会孔氏**　`hd_hanfl_queli_phase_hui.dds`

```text
Solid black stencil pictogram of three seated scholars in wide robes and caps side by side behind one low table. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7f　幸阙里·请讲经**　`hd_hanfl_queli_phase_jiang.dds`

```text
Solid black stencil pictogram of an opened bundle of bamboo slips with two binding cords. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7g　元会·朝贺**　`hd_hanfl_yuanhui_phase_he.dds`

```text
Solid black stencil pictogram of an official in robe and jinxian cap bowing deeply while holding a court tablet. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7h　元会·上计**　`hd_hanfl_yuanhui_phase_ji.dds`

```text
Solid black stencil pictogram of counting rods laid in a tidy grid beside a tied wooden account tablet. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7i　元会·九宾散乐**　`hd_hanfl_yuanhui_phase_yue.dds`

```text
Solid black stencil pictogram of a large standing jiangu drum on a pole with a feathered canopy and two drumsticks. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7j　大傩·准备**　`hd_nuo_imperial_prepare.dds`

```text
Solid black stencil pictogram of a four-eyed exorcist mask lying beside a folded bearskin. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7k　大傩·诵辞**　`hd_nuo_imperial_chant.dds`

```text
Solid black stencil pictogram of a robed herald with open mouth holding up a written wooden tablet. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7l　大傩·起舞**　`hd_nuo_imperial_dance.dds`

```text
Solid black stencil pictogram of a masked dancer in bearskin raising a dagger-axe in one hand and a shield in the other, one leg lifted. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7m　大傩·送疫**　`hd_nuo_imperial_expel.dds`

```text
Solid black stencil pictogram of a flaming torch beside an open palace gate. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7n　大傩·辟邪**　`hd_nuo_imperial_gifts.dds`

```text
Solid black stencil pictogram of a peachwood charm tablet hanging from a rope of twisted reeds. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7o　傩仪·准备**　`hd_nuo_local_prepare.dds`

```text
Solid black stencil pictogram of a single wooden nuo mask with horns. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7p　傩仪·诵辞**　`hd_nuo_local_chant.dds`

```text
Solid black stencil pictogram of a village shaman with a tied headscarf shaking a hand drum with two beads. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7q　傩仪·起舞**　`hd_nuo_local_dance.dds`

```text
Solid black stencil pictogram of two masked dancers facing each other with raised short staffs. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7r　傩仪·送疫**　`hd_nuo_local_expel.dds`

```text
Solid black stencil pictogram of a small straw boat carrying a straw figure, floating on two waves. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7s　践祚·议礼备仪**　`WJ_cr_phase_preparation.dds`

```text
Solid black stencil pictogram of a folded ceremonial robe with a jade pendant set on a low table. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7t　践祚·告庙临朝**　`WJ_cr_phase_investiture.dds`

```text
Solid black stencil pictogram of two sleeved hands raising an imperial mianguan crown with hanging bead strings. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. The mianguan is a thin flat board over a low round cap pinned by one horizontal jade hairpin, with only a few short, thick bead strings hanging from its front and back edges; no belt, no buckle, not a top hat. No text.
```

**H7u　践祚·燕飨告成**　`WJ_cr_phase_banquet.dds`

```text
Solid black stencil pictogram of a bronze three-legged jue wine vessel with two capped posts. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7v　清议·论时事**　`qingyi_phase_lunshi.dds`

```text
Solid black stencil pictogram of two seated scholars in wide robes debating face to face across a low table. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7w　清议·品人物**　`qingyi_phase_pinren.dds`

```text
Solid black stencil pictogram of a scholar's head in profile wearing a cloth headscarf, inside a round bronze mirror. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7x　清议·定评**　`qingyi_phase_dingping.dds`

```text
Solid black stencil pictogram of a brush writing on a single upright wooden tablet. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7y　清议·品题散席**　`qingyi_phase_conclusion.dds`

```text
Solid black stencil pictogram of an empty woven seating mat with a winged-ear cup and a deer-tail fan left on it. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7z　盟内论辩·准备**　`hd_debate_phase_prep.dds`

```text
Solid black stencil pictogram of a tied roll of bamboo slips and a brush. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7A　盟内论辩·辩论初期**　`hd_debate_phase_early.dds`

```text
Solid black stencil pictogram of one standing orator in a wide-sleeved robe raising a deer-tail whisk. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

**H7B　盟内论辩·辩论后期**　`hd_debate_phase_late.dds`

```text
Solid black stencil pictogram of two standing orators in wide-sleeved robes pointing at each other. Single flat pure black shape on a pure white background, interior details cut out as a few even-width white gaps, bold simplified forms, rounded corners, no shading, no grey, no outline. Centred, filling about 70 percent of a square frame, readable at 40 pixels. Chinese Han dynasty shapes. No text.
```

## 竞渡选项分类图标

成品 96×120，生成 1024×1280，放 `icons/activity_option_categories/`。

**H8　竞渡·所祀之神**　`hd_nanfeng_jingdu_option_god.dds`

```text
Vertical 4:5 game option card: a dark navy-blue worn leather panel with a thin embossed rectangular frame and faint scratches, and in its centre a flat light cyan-blue stencil pictogram of a river deity's spirit tablet under a small canopy rising from two curling waves. Two blue tones only, vignette toward the edges, no other colours. No text.
```

## 剧本按钮

成品 580×160，生成 1536×640 左右，放 `icons/bookmark_buttons/`。

**K1a　22 年**　`bm_hd_22.dds`

```text
Very wide horizontal panel, aspect ratio 29:8, designed as dark leaded stained glass: peasant rebels with red-painted eyebrows below the towers of a besieged walled city, a falling star above; dominant deep red and ochre. Scene simplified into flat irregular glass pieces separated by thick dark lead lines, low contrast, dim muted colours as if lit weakly from behind, grain and dirt on the glass. Main subject placed left of centre, quiet empty area on the right for a title. Chinese Han to Jin dynasty setting. No text, no border.
```

**K1b　89 年**　`bm_hd_89.dds`

```text
Very wide horizontal panel, aspect ratio 29:8, designed as dark leaded stained glass: a tall stone stele on a bare steppe mountain ridge with Han cavalry banners beside it; dominant steel blue and grey. Scene simplified into flat irregular glass pieces separated by thick dark lead lines, low contrast, dim muted colours as if lit weakly from behind, grain and dirt on the glass. Main subject placed left of centre, quiet empty area on the right for a title. Chinese Han to Jin dynasty setting. No text, no border.
```

**K1c　汉末分组**　`uuii_bm_group_180.dds`

```text
Very wide horizontal panel, aspect ratio 29:8, designed as dark leaded stained glass: a Han palace gate with twin que towers under heavy clouds, yellow cloth banners rising at both sides; dominant amber and dark teal. Scene simplified into flat irregular glass pieces separated by thick dark lead lines, low contrast, dim muted colours as if lit weakly from behind, grain and dirt on the glass. Main subject placed left of centre, quiet empty area on the right for a title. Chinese Han to Jin dynasty setting. No text, no border.
```

**K1d　184 年（已弃用，可不做）**　`bm_uuii_184.dds`

```text
Very wide horizontal panel, aspect ratio 29:8, designed as dark leaded stained glass: a nine-jointed staff ringed by yellow headscarves under a thundercloud; dominant mustard yellow and dark brown. Scene simplified into flat irregular glass pieces separated by thick dark lead lines, low contrast, dim muted colours as if lit weakly from behind, grain and dirt on the glass. Main subject placed left of centre, quiet empty area on the right for a title. Chinese Han to Jin dynasty setting. No text, no border.
```

**K1e　190 年**　`bm_hd_190.dds`

```text
Very wide horizontal panel, aspect ratio 29:8, designed as dark leaded stained glass: a ring of many different lords' war banners facing one burning palace; dominant crimson and charcoal. Scene simplified into flat irregular glass pieces separated by thick dark lead lines, low contrast, dim muted colours as if lit weakly from behind, grain and dirt on the glass. Main subject placed left of centre, quiet empty area on the right for a title. Chinese Han to Jin dynasty setting. No text, no border.
```

**K1f　218 年**　`bm_uuii_218.dds`

```text
Very wide horizontal panel, aspect ratio 29:8, designed as dark leaded stained glass: mountain warriors charging down a forested ridge at a camp by a river bend; dominant deep green and dark red. Scene simplified into flat irregular glass pieces separated by thick dark lead lines, low contrast, dim muted colours as if lit weakly from behind, grain and dirt on the glass. Main subject placed left of centre, quiet empty area on the right for a title. Chinese Han to Jin dynasty setting. No text, no border.
```

**K1g　253 年**　`bm_hd_253.dds`

```text
Very wide horizontal panel, aspect ratio 29:8, designed as dark leaded stained glass: a river fortress on a dam in snowfall with warships below; dominant cold blue and white-grey. Scene simplified into flat irregular glass pieces separated by thick dark lead lines, low contrast, dim muted colours as if lit weakly from behind, grain and dirt on the glass. Main subject placed left of centre, quiet empty area on the right for a title. Chinese Han to Jin dynasty setting. No text, no border.
```

**K1h　263 年**　`bm_hd_263.dds`

```text
Very wide horizontal panel, aspect ratio 29:8, designed as dark leaded stained glass: soldiers sliding down a sheer cliff wrapped in felt beneath a narrow plank road gate; dominant slate grey and moss green. Scene simplified into flat irregular glass pieces separated by thick dark lead lines, low contrast, dim muted colours as if lit weakly from behind, grain and dirt on the glass. Main subject placed left of centre, quiet empty area on the right for a title. Chinese Han to Jin dynasty setting. No text, no border.
```

**K1i　304 年**　`bm_hd_304.dds`

```text
Very wide horizontal panel, aspect ratio 29:8, designed as dark leaded stained glass: a steppe king in Han robes raising a red banner before a walled hill town; dominant brick red and gold. Scene simplified into flat irregular glass pieces separated by thick dark lead lines, low contrast, dim muted colours as if lit weakly from behind, grain and dirt on the glass. Main subject placed left of centre, quiet empty area on the right for a title. Chinese Han to Jin dynasty setting. No text, no border.
```

**K1j　346 年**　`bm_hd_346.dds`

```text
Very wide horizontal panel, aspect ratio 29:8, designed as dark leaded stained glass: a fleet of tower ships rowing upstream between towering river gorges; dominant emerald and dark blue. Scene simplified into flat irregular glass pieces separated by thick dark lead lines, low contrast, dim muted colours as if lit weakly from behind, grain and dirt on the glass. Main subject placed left of centre, quiet empty area on the right for a title. Chinese Han to Jin dynasty setting. No text, no border.
```

**K1k　370 年**　`bm_hd_370.dds`

```text
Very wide horizontal panel, aspect ratio 29:8, designed as dark leaded stained glass: armoured horsemen before the triple terraces of Ye city; dominant purple-grey and bronze. Scene simplified into flat irregular glass pieces separated by thick dark lead lines, low contrast, dim muted colours as if lit weakly from behind, grain and dirt on the glass. Main subject placed left of centre, quiet empty area on the right for a title. Chinese Han to Jin dynasty setting. No text, no border.
```

**K1l　404 年**　`bm_hd_404.dds`

```text
Very wide horizontal panel, aspect ratio 29:8, designed as dark leaded stained glass: a small band of warriors storming a riverside city gate at dawn with raised dao swords; dominant orange dawn and navy. Scene simplified into flat irregular glass pieces separated by thick dark lead lines, low contrast, dim muted colours as if lit weakly from behind, grain and dirt on the glass. Main subject placed left of centre, quiet empty area on the right for a title. Chinese Han to Jin dynasty setting. Any dao is perfectly straight and narrow with a plain ring pommel and no crossguard, never curved or broad-bladed. No text, no border.
```

**K1m　617 年**　`bm_hd_617.dds`

```text
Very wide horizontal panel, aspect ratio 29:8, designed as dark leaded stained glass: an army with white and crimson banners marching out of a great northern city gate; dominant crimson and pale cream. Scene simplified into flat irregular glass pieces separated by thick dark lead lines, low contrast, dim muted colours as if lit weakly from behind, grain and dirt on the glass. Main subject placed left of centre, quiet empty area on the right for a title. Chinese Sui to Tang dynasty setting. No text, no border.
```

## 战争借口图标

成品 60×60，生成 1024×1024，放 `icons/casus_bellis/`。

**K2a　通用攻占（三国争衡、白衣渡江、襄樊之战等 8 个）**　`conquest.dds`

```text
Game UI icon of a straight ring-pommel dao sword thrust upright into the top of a small rammed-earth city wall. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. The dao is a Han dynasty ring-pommel dao: perfectly straight, narrow, single-edged, of even width from hilt to tip, short angled tip, plain ring pommel, no crossguard. Not curved, not a sabre, not a broad-bladed dao. No text, no lettering, no border, no watermark.
```

**K2b　入寇、史实入侵、僚人入蜀、挺进中原、胡部求地、起兵自立**　`hd_invasion.dds`

```text
Game UI icon of a long nomad lance with a horsehair tuft and a horn bow stuck into several broken slabs of coloured earth. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K2c　军阀称帝、挟天子以令诸侯、夺取长安等**　`hd_claim.dds`

```text
Game UI icon of an unrolled silk war proclamation with a large blank vermilion square seal mark, an arrow laid across it. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K2d　攘夷、血仇、北伐中原（郡县级）**　`hd_county_conquest.dds`

```text
Game UI icon of a ring-pommel dao sword planted into one small green-brown slab of earth. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. The dao is a Han dynasty ring-pommel dao: perfectly straight, narrow, single-edged, of even width from hilt to tip, short angled tip, plain ring pommel, no crossguard. Not curved, not a sabre, not a broad-bladed dao. No text, no lettering, no border, no watermark.
```

**K2e　割据叛乱、黄巾起义、义军起义**　`hd_peasant_war.dds`

```text
Game UI icon of a wooden hoe and a bamboo spear crossed and tied with a strip of yellow cloth. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K2f　独立战争、举兵起义**　`hd_independence.dds`

```text
Game UI icon of a raised bamboo pole carrying a torn cloth as a rebel flag, a snapped wooden shackle at its base. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K2g　讨逆、讨不臣**　`hd_taoni.dds`

```text
Game UI icon of a bronze ceremonial yue axe resting on a rolled imperial edict of yellow silk. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K2h　攘夷（州级）、讨胡收复**　`hd_duchy_conquest.dds`

```text
Game UI icon of two ring-pommel dao swords planted into a large slab of earth with a small river line. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. The dao is a Han dynasty ring-pommel dao: perfectly straight, narrow, single-edged, of even width from hilt to tip, short angled tip, plain ring pommel, no crossguard. Not curved, not a sabre, not a broad-bladed dao. No text, no lettering, no border, no watermark.
```

**K2i　劫掠合约**　`hd_pillage.dds`

```text
Game UI icon of two crossed ring-pommel dao swords over an open grain sack. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. The dao is a Han dynasty ring-pommel dao: perfectly straight, narrow, single-edged, of even width from hilt to tip, short angled tip, plain ring pommel, no crossguard. Not curved, not a sabre, not a broad-bladed dao. No text, no lettering, no border, no watermark.
```

**K2j　开边**　`hd_kaibian.dds`

```text
Game UI icon of a stone boundary marker stele on a mound of earth with a small red pennant beside it. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K2k　清君侧**　`hd_qingjunce.dds`

```text
Game UI icon of a red palace gate leaf with rows of bronze studs, split by a jian sword driven through it. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K2l　起兵北还**　`hd_beihuan.dds`

```text
Game UI icon of a river warship with a mat-covered deck and a red banner, cutting through one wave. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

## 人物互动图标

成品 120×120，生成 1024×1024，放 `icons/character_interactions/`。

**K3a　招抚、请求支援**　`hd_zhaofu.dds`

```text
Game UI icon of a Han envoy's staff with three tiers of red yak-hair tassels held upright by one sleeved hand. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3b　拉拢**　`hd_lalong.dds`

```text
Game UI icon of an open hand offering a gold wolf-head belt plaque. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3c　挖墙脚（计谋图标同用）**　`hd_wajiao.dds`

```text
Game UI icon of a hand swapping a red pennant for a blue pennant on one short pole. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3d　册封军职**　`hd_junzhi.dds`

```text
Game UI icon of a silver turtle-knob seal with a blue silk ribbon lying on a small lacquer tray. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3e　帝师进言、请求归附**　`hd_guifu.dds`

```text
Game UI icon of a mianguan crown with hanging bead strings above a small offered court tablet. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. The mianguan is a thin flat board over a low round cap pinned by one horizontal jade hairpin, with only a few short, thick bead strings hanging from its front and back edges; no belt, no buckle, not a top hat. No text, no lettering, no border, no watermark.
```

**K3f　劝其归附**　`hd_quan_guifu.dds`

```text
Game UI icon of a black jinxian official's cap held out in two open hands. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3g　册立皇储、废黜皇储**　`hd_huangchu.dds`

```text
Game UI icon of a small gold crown-prince cap with jade hairpin resting on a folded yellow silk edict. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3h　遣散出宫**　`hd_chugong.dds`

```text
Game UI icon of a gold hairpin with dangling beads and a small cloth travelling bundle. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3i　衣带诏（计谋图标同用）**　`hd_yidai.dds`

```text
Game UI icon of a patterned silk robe belt, its seam cut open to reveal a hidden strip of white silk with red marks. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3j　勒兵入朝·清君侧**　`hd_lebing.dds`

```text
Game UI icon of a hand drawing a jade-fitted jian sword in front of red palace steps. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3k　煽动谋反（计谋图标同用）**　`hd_shandong.dds`

```text
Game UI icon of a mianguan crown tipping over and falling off a low lacquer stand, beads swinging. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. The mianguan is a thin flat board over a low round cap pinned by one horizontal jade hairpin, with only a few short, thick bead strings hanging from its front and back edges; no belt, no buckle, not a top hat. No text, no lettering, no border, no watermark.
```

**K3l　策反独立（计谋图标同用）**　`hd_ceduli.dds`

```text
Game UI icon of a hand snatching a square bronze seal away by its ribbon. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3m　联名保举、扶植家族集团、授予首都州郡**　`hd_baoju.dds`

```text
Game UI icon of two sleeved hands presenting a seal with a purple ribbon. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3n　收回权力**　`hd_shouquan.dds`

```text
Game UI icon of a closed fist pulling back a seal by its purple ribbon. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3o　弹劾此人、请求弹劾此人**　`hd_tanhe.dds`

```text
Game UI icon of a wooden memorial tablet with brush strokes and one angry red circle mark, a pointing finger beside it. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3p　策勋、国事来函、策命封爵、请求支持**　`hd_cexun.dds`

```text
Game UI icon of a bundle of bamboo slips sealed with a lump of brown clay bearing a square stamp impression. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3q　褫夺爵位**　`hd_duojue.dds`

```text
Game UI icon of a bamboo investiture document snapped in two with a cut ribbon. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3r　献地于朝廷、授以侨置**　`hd_fengtu.dds`

```text
Game UI icon of a clod of five-coloured earth wrapped in white cogon grass on a small tray. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3s　遥授宣称、遥领其州**　`hd_yaoshou.dds`

```text
Game UI icon of a yellow silk edict scroll lying on top of a simple painted map of rivers and hills. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3t　取得宣称**　`hd_zhengjue.dds`

```text
Game UI icon of two hands tugging at the ends of one bamboo document. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3u　联名抨击**　`hd_pingji.dds`

```text
Game UI icon of a long sheet of white silk covered by many small seal marks, torn down the middle. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3v　请求侨置授地**　`hd_qingdi.dds`

```text
Game UI icon of an open hand beside a small model village of thatched houses on a slab of green earth. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3w　提供入侵赞助、提供正统派支持**　`hd_zizhu.dds`

```text
Game UI icon of a full grain sack and a stack of wuzhu bronze coins with square holes next to a lamellar cuirass. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3x　请求入侵**　`hd_qingruqin.dds`

```text
Game UI icon of a nomad iron helmet with a fur rim beside a small pile of gold cakes. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3y　遣散客将**　`hd_qiansan.dds`

```text
Game UI icon of a lamellar helmet hung on a shoulder pole with a tied bundle, ready for departure. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3z　军务类通用（都督支援、诏督勤王、请奏军职等 14 个）**　`hd_shizu.dds`

```text
Game UI icon of bust of a Han infantry soldier in a lamellar iron cuirass and red headscarf holding a small wooden order tablet. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3A　拆毁坞堡**　`hd_huiwubao.dds`

```text
Game UI icon of a small fortified wubao manor with corner tower, collapsing wall and flames. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3B　自毁坞堡**　`hd_chaiwubao.dds`

```text
Game UI icon of a small fortified wubao manor with a wooden mallet and loose wall bricks in front. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3C　文书类通用（都督区事务、颁诏、廷议、赦免等 17 个）**　`hd_wenshu.dds`

```text
Game UI icon of a writing brush lying across two blank wooden document tablets beside a round inkstone. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3D　赠文**　`hd_zengwen.dds`

```text
Game UI icon of a silk scroll tied with a blue ribbon next to a brush and a small jade pendant. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3E　传经**　`hd_chuanjing.dds`

```text
Game UI icon of an old man's hand passing a bundle of bamboo slips to a young hand. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3F　推恩戚属、联姻吴姓**　`hd_lianyin.dds`

```text
Game UI icon of two halves of a small gourd cup joined by one red cord. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3G　晋为美人、钦定位份**　`hd_weifen.dds`

```text
Game UI icon of a pair of jade fish pendants linked by a pink silk cord. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3H　策反投靠、劝学（计谋图标同用）**　`hd_youshui.dds`

```text
Game UI icon of a folded letter on white silk with a jade huang pendant laid on top. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3I　废黜皇后、降一级位份**　`hd_feihou.dds`

```text
Game UI icon of an ornate phoenix hairpin snapped in two with scattered pearls. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3J　远征、请缨远征、较艺、授权募兵、挑战争雄**　`hd_yuanzheng.dds`

```text
Game UI icon of a forearm in lamellar armour gripping an upright ring-pommel dao sword. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. The dao is a Han dynasty ring-pommel dao: perfectly straight, narrow, single-edged, of even width from hilt to tip, short angled tip, plain ring pommel, no crossguard. Not curved, not a sabre, not a broad-bladed dao. No text, no lettering, no border, no watermark.
```

**K3K　约为盟好、议和、防御联盟等 8 个**　`hd_mengyue.dds`

```text
Game UI icon of a shallow bronze basin with red wine and two hands clasped above it. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3L　提议合营**　`hd_heying.dds`

```text
Game UI icon of two different-coloured army pennants tied together on one spear. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K3M　遣退属吏、请辞、解除冷宫幽禁**　`hd_shuli.dds`

```text
Game UI icon of bust of a young Han clerk in a grey robe and black cloth cap holding a court tablet with both hands. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

## 礼仪（信仰）图标

成品 100×100，生成 1024×1024，放 `icons/faith/`。

**K4a　北狄泛灵**　`hd_beidi.dds`

```text
Religious emblem icon: a howling wolf curled into a circle, steppe animal style, weathered bronze. Rendered as one single small ancient artefact, hand-painted semi-realistic style of Crusader Kings III, carved or cast relief with worn edges, restrained two-tone palette, soft light from above, frontal symmetrical view, strong silhouette. Filling about 80 percent of a square frame, readable at 40 pixels. Isolated on a plain flat light grey background, no cast shadow. No text.
```

**K4b　西戎泛灵**　`hd_xirong.dds`

```text
Religious emblem icon: a frontal ram head with large spiral horns, carved from pale worn stone with traces of red. Rendered as one single small ancient artefact, hand-painted semi-realistic style of Crusader Kings III, carved or cast relief with worn edges, restrained two-tone palette, soft light from above, frontal symmetrical view, strong silhouette. Filling about 80 percent of a square frame, readable at 40 pixels. Isolated on a plain flat light grey background, no cast shadow. No text.
```

**K4c　萨蛮**　`hd_saman.dds`

```text
Religious emblem icon: a round shaman hand drum with a painted reindeer and hanging iron rattles, hide and wood. Rendered as one single small ancient artefact, hand-painted semi-realistic style of Crusader Kings III, carved or cast relief with worn edges, restrained two-tone palette, soft light from above, frontal symmetrical view, strong silhouette. Filling about 80 percent of a square frame, readable at 40 pixels. Isolated on a plain flat light grey background, no cast shadow. No text.
```

**K4d　越巫**　`hd_yuewu.dds`

```text
Religious emblem icon: two entwined serpents forming a ring around a small sun, green-patinated bronze. Rendered as one single small ancient artefact, hand-painted semi-realistic style of Crusader Kings III, carved or cast relief with worn edges, restrained two-tone palette, soft light from above, frontal symmetrical view, strong silhouette. Filling about 80 percent of a square frame, readable at 40 pixels. Isolated on a plain flat light grey background, no cast shadow. No text.
```

**K4e　楚巫**　`hd_chuwu.dds`

```text
Religious emblem icon: a slender Chu phoenix with spread wings standing on a tiger, black and red lacquered wood. Rendered as one single small ancient artefact, hand-painted semi-realistic style of Crusader Kings III, carved or cast relief with worn edges, restrained two-tone palette, soft light from above, frontal symmetrical view, strong silhouette. Filling about 80 percent of a square frame, readable at 40 pixels. Isolated on a plain flat light grey background, no cast shadow. No text.
```

**K4f　巴人巫教**　`hd_bawu.dds`

```text
Religious emblem icon: a white tiger head in profile with bared fangs, in the style of a Ba bronze weapon engraving. Rendered as one single small ancient artefact, hand-painted semi-realistic style of Crusader Kings III, carved or cast relief with worn edges, restrained two-tone palette, soft light from above, frontal symmetrical view, strong silhouette. Filling about 80 percent of a square frame, readable at 40 pixels. Isolated on a plain flat light grey background, no cast shadow. No text.
```

**K4g　巫鬼信仰**　`hd_wugui.dds`

```text
Religious emblem icon: a ghostly round-eyed bronze mask with a wide mouth and small flame-shaped ears. Rendered as one single small ancient artefact, hand-painted semi-realistic style of Crusader Kings III, carved or cast relief with worn edges, restrained two-tone palette, soft light from above, frontal symmetrical view, strong silhouette. Filling about 80 percent of a square frame, readable at 40 pixels. Isolated on a plain flat light grey background, no cast shadow. No text.
```

**K4h　秽貊系原始萨满教**　`hd_yemaek.dds`

```text
Religious emblem icon: a seated tiger beneath a crescent moon, carved dark wood with faded ochre paint. Rendered as one single small ancient artefact, hand-painted semi-realistic style of Crusader Kings III, carved or cast relief with worn edges, restrained two-tone palette, soft light from above, frontal symmetrical view, strong silhouette. Filling about 80 percent of a square frame, readable at 40 pixels. Isolated on a plain flat light grey background, no cast shadow. No text.
```

**K4i　三韩萨满教**　`hd_samhan.dds`

```text
Religious emblem icon: a tall sotdae spirit pole with three carved wooden ducks on top, hung with small bells. Rendered as one single small ancient artefact, hand-painted semi-realistic style of Crusader Kings III, carved or cast relief with worn edges, restrained two-tone palette, soft light from above, frontal symmetrical view, strong silhouette. Filling about 80 percent of a square frame, readable at 40 pixels. Isolated on a plain flat light grey background, no cast shadow. No text.
```

## 建筑图标

成品 128×128，生成 1024×1024，放 `icons/building_types/special_buildings/`。

**K5a　寿春、晋阳、襄阳等 23 座城池**　`hd_han_city.dds`

```text
Solid black stencil pictogram of a landmark: a Han dynasty city gate, sloping rammed-earth wall with one gateway, a two-storey gate tower and twin flanking que towers. Flat pure black on pure white, architectural details such as roof tiles, eaves and wall edges cut out as thin even white lines, slight three-quarter view, no shading, no grey. Wide composition filling about 94 percent of the width of a square frame. Accurate Han dynasty architecture with straight, gently sloping roof lines, not upturned eaves. No text.
```

**K5b　坞堡**　`hd_wubao.dds`

```text
Solid black stencil pictogram of a landmark: a square fortified wubao manor with high blank walls, four corner watchtowers and a tall central tower. Flat pure black on pure white, architectural details such as roof tiles, eaves and wall edges cut out as thin even white lines, slight three-quarter view, no shading, no grey. Wide composition filling about 94 percent of the width of a square frame. Accurate Han dynasty architecture with straight, gently sloping roof lines, not upturned eaves. No text.
```

**K5c　邺城**　`hd_yecheng.dds`

```text
Solid black stencil pictogram of a landmark: three huge high earthen terraces in a row with palace halls on top joined by flying bridges. Flat pure black on pure white, architectural details such as roof tiles, eaves and wall edges cut out as thin even white lines, slight three-quarter view, no shading, no grey. Wide composition filling about 94 percent of the width of a square frame. Accurate Han dynasty architecture with straight, gently sloping roof lines, not upturned eaves. No text.
```

**K5d　峣关**　`hd_pass_mountain.dds`

```text
Solid black stencil pictogram of a landmark: a small gate tower wedged between two steep mountain slopes. Flat pure black on pure white, architectural details such as roof tiles, eaves and wall edges cut out as thin even white lines, slight three-quarter view, no shading, no grey. Wide composition filling about 94 percent of the width of a square frame. Accurate Han dynasty architecture with straight, gently sloping roof lines, not upturned eaves. No text.
```

**K5e　剑阁、阳平关、夏门关**　`hd_pass_zhandao.dds`

```text
Solid black stencil pictogram of a landmark: a cliff gate tower reached by a wooden plank road pinned to a sheer rock face. Flat pure black on pure white, architectural details such as roof tiles, eaves and wall edges cut out as thin even white lines, slight three-quarter view, no shading, no grey. Wide composition filling about 94 percent of the width of a square frame. Accurate Han dynasty architecture with straight, gently sloping roof lines, not upturned eaves. No text.
```

**K5f　居庸关、玉门关、阳关等**　`hd_pass_wall.dds`

```text
Solid black stencil pictogram of a landmark: a square rammed-earth fort with one gate and a beacon tower, a low long wall running behind it. Flat pure black on pure white, architectural details such as roof tiles, eaves and wall edges cut out as thin even white lines, slight three-quarter view, no shading, no grey. Wide composition filling about 94 percent of the width of a square frame. Accurate Han dynasty architecture with straight, gently sloping roof lines, not upturned eaves. No text.
```

**K5g　大学**　`hd_xuegong.dds`

```text
Solid black stencil pictogram of a landmark: a Chinese academy courtyard with a main lecture hall, tiled roofs and two standing stone steles in front. Flat pure black on pure white, architectural details such as roof tiles, eaves and wall edges cut out as thin even white lines, slight three-quarter view, no shading, no grey. Wide composition filling about 94 percent of the width of a square frame. Accurate Han dynasty architecture with straight, gently sloping roof lines, not upturned eaves. No text.
```

**K5h　天照神宫**　`hd_shinto.dds`

```text
Solid black stencil pictogram of a landmark: a raised wooden Ise-style shrine hall with crossed chigi roof finials. Flat pure black on pure white, architectural details such as roof tiles, eaves and wall edges cut out as thin even white lines, slight three-quarter view, no shading, no grey. Wide composition filling about 94 percent of the width of a square frame. Accurate ancient Japanese shrine architecture, raised floor, straight thatched gable roof. No text.
```

**K5i　巫峡、伊犁河谷、雅鲁藏布大峡谷**　`hd_gorge.dds`

```text
Solid black stencil pictogram of a landmark: a river winding between two towering layered cliffs. Flat pure black on pure white, architectural details such as roof tiles, eaves and wall edges cut out as thin even white lines, slight three-quarter view, no shading, no grey. Wide composition filling about 94 percent of the width of a square frame. Accurate Han dynasty architecture with straight, gently sloping roof lines, not upturned eaves. No text.
```

**K5j　都江堰**　`hd_dujiangyan.dds`

```text
Solid black stencil pictogram of a landmark: a river split in two by a fish-mouth shaped levee with bamboo gabions and wooden tripods. Flat pure black on pure white, architectural details such as roof tiles, eaves and wall edges cut out as thin even white lines, slight three-quarter view, no shading, no grey. Wide composition filling about 94 percent of the width of a square frame. Accurate Han dynasty architecture with straight, gently sloping roof lines, not upturned eaves. No text.
```

**K5k　长白山天池、九寨沟、苍山洱海等**　`hd_lake.dds`

```text
Solid black stencil pictogram of a landmark: an alpine lake ringed by jagged peaks and pine trees. Flat pure black on pure white, architectural details such as roof tiles, eaves and wall edges cut out as thin even white lines, slight three-quarter view, no shading, no grey. Wide composition filling about 94 percent of the width of a square frame. Accurate Han dynasty architecture with straight, gently sloping roof lines, not upturned eaves. No text.
```

## 庄园建筑外观

成品 813×511，生成 1536×1024，放 `window_domiciles/`。

**K6a　研习类建筑 1～2 级**　`hd_estate_study_01.dds`

```text
Small isometric building illustration of a small Han courtyard with one thatched study hall, a bamboo grove and an archery target by the wall. Seen from above at a three-quarter angle, confident dark ink outlines with fine roof-tile hatching, flat muted watercolour fills in grey-green, ochre and pale earth, enclosed by a low compound wall, a few plants. Centred compact block with generous empty margin. Han dynasty architecture with straight gently sloping roofs. Plain flat light grey background. No people, no text.
```

**K6b　研习类建筑 3～4 级**　`hd_estate_study_02.dds`

```text
Small isometric building illustration of a Han courtyard with a grey-tiled lecture hall on a low platform, two side rooms, a pond and an archery lane. Seen from above at a three-quarter angle, confident dark ink outlines with fine roof-tile hatching, flat muted watercolour fills in grey-green, ochre and pale earth, enclosed by a low compound wall, a few plants. Centred compact block with generous empty margin. Han dynasty architecture with straight gently sloping roofs. Plain flat light grey background. No people, no text.
```

**K6c　研习类建筑 5～6 级**　`hd_estate_study_03.dds`

```text
Small isometric building illustration of a large Han compound with a two-storey library tower, a lecture hall, covered galleries, a pond and a training yard. Seen from above at a three-quarter angle, confident dark ink outlines with fine roof-tile hatching, flat muted watercolour fills in grey-green, ochre and pale earth, enclosed by a low compound wall, a few plants. Centred compact block with generous empty margin. Han dynasty architecture with straight gently sloping roofs. Plain flat light grey background. No people, no text.
```

## 列阵将领特质

成品 120×120，生成 1024×1024，放 `icons/traits/`。

**K7a　激进的进攻者**　`embattle_aggressive_attacker.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: a blood-spattered ring-pommel dao laid diagonally. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. The dao is a Han dynasty ring-pommel dao: perfectly straight, narrow, single-edged, of even width from hilt to tip, short angled tip, plain ring pommel, no crossguard. Not curved, not a sabre, not a broad-bladed dao. No text, no lettering, no border, no watermark.
```

**K7b　谨慎的将领**　`embattle_cautious_leader.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: a tall rectangular wooden Han shield with an iron helmet resting against it. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7c　沙漠战士**　`embattle_desert_warrior.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: a two-humped Bactrian camel with packs standing on a dune. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7d　灵活的将领**　`embattle_flexible_leader.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: a commander's small triangular signal flag crossed with a bent willow branch. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7e　涉水者**　`embattle_forder.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: an inflated sheepskin raft and one paddle on rippling water. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7f　森林斗士**　`embattle_forest_fighter.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: a crouching archer in a brown cloak half hidden behind two pine trunks, cut out as one compact group. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7g　虔信之剑**　`embattle_holy_warrior.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: an upright straight double-edged bronze-hilted jian sword with a small jade guard, standing in a small bronze incense burner. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7h　丛林追猎者**　`embattle_jungle_stalker.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: a clouded leopard's face between broad dark jungle leaves. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7i　后勤专家**　`embattle_logistician.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: a wooden wheelbarrow loaded with grain sacks. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7j　军事工程师**　`embattle_military_engineer.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: a Han traction trebuchet with pull ropes. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7k　开阔地形专家**　`embattle_open_terrain_expert.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: a lone armoured horseman with a long lance on a small strip of grassy ground. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7l　组织者**　`embattle_organizer.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: three Han soldiers in lamellar standing in an even rank with upright spears. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7m　劫掠者**　`embattle_reaver.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: a burning torch above an open chest of bronze vessels and silk. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7n　鲁莽**　`embattle_reckless.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: a galloping horse's muddy hooves and a pair of worn leather boots in the stirrups. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7o　崎岖地形专家**　`embattle_rough_terrain_expert.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: a scout with a straw rain cape and a crossbow climbing a rocky slope. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7p　海袭者**　`embattle_sea_raider.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: the prow of a small mengchong war boat breaking through waves. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7q　防御者**　`embattle_unyielding_defender.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: a thick bronze-studded round shield with a taotie beast face, arrows stuck in it. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7r　冬将军**　`embattle_winter_soldier.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: a fur-trimmed iron helmet covered in frost and icicles, resting on a small mound of snow. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

## 列阵熟练度小图标

成品 60×60，生成 1024×1024，放 `icons/trait_level_tracks/`。

**K7at　激进的进攻者**　`embattle_aggressive_attacker.dds`

```text
Tiny game UI icon of a blood-spattered ring-pommel dao laid diagonally. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. Any dao is perfectly straight and narrow with a plain ring pommel and no crossguard, never curved or broad-bladed. No text, no lettering, no border, no watermark.
```

**K7bt　谨慎的将领**　`embattle_cautious_leader.dds`

```text
Tiny game UI icon of a tall rectangular wooden Han shield with an iron helmet resting against it. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7ct　沙漠战士**　`embattle_desert_warrior.dds`

```text
Tiny game UI icon of a two-humped Bactrian camel with packs standing on a dune. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7dt　灵活的将领**　`embattle_flexible_leader.dds`

```text
Tiny game UI icon of a commander's small triangular signal flag crossed with a bent willow branch. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7et　涉水者**　`embattle_forder.dds`

```text
Tiny game UI icon of an inflated sheepskin raft and one paddle on rippling water. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7ft　森林斗士**　`embattle_forest_fighter.dds`

```text
Tiny game UI icon of a crouching archer in a brown cloak half hidden behind two pine trunks, cut out as one compact group. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7gt　虔信之剑**　`embattle_holy_warrior.dds`

```text
Tiny game UI icon of an upright straight double-edged bronze-hilted jian sword with a small jade guard, standing in a small bronze incense burner. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7ht　丛林追猎者**　`embattle_jungle_stalker.dds`

```text
Tiny game UI icon of a clouded leopard's face between broad dark jungle leaves. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7it　后勤专家**　`embattle_logistician.dds`

```text
Tiny game UI icon of a wooden wheelbarrow loaded with grain sacks. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7jt　军事工程师**　`embattle_military_engineer.dds`

```text
Tiny game UI icon of a Han traction trebuchet with pull ropes. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7kt　开阔地形专家**　`embattle_open_terrain_expert.dds`

```text
Tiny game UI icon of a lone armoured horseman with a long lance on a small strip of grassy ground. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7lt　组织者**　`embattle_organizer.dds`

```text
Tiny game UI icon of three Han soldiers in lamellar standing in an even rank with upright spears. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7mt　劫掠者**　`embattle_reaver.dds`

```text
Tiny game UI icon of a burning torch above an open chest of bronze vessels and silk. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7nt　鲁莽**　`embattle_reckless.dds`

```text
Tiny game UI icon of a galloping horse's muddy hooves and a pair of worn leather boots in the stirrups. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7ot　崎岖地形专家**　`embattle_rough_terrain_expert.dds`

```text
Tiny game UI icon of a scout with a straw rain cape and a crossbow climbing a rocky slope. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7pt　海袭者**　`embattle_sea_raider.dds`

```text
Tiny game UI icon of the prow of a small mengchong war boat breaking through waves. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7qt　防御者**　`embattle_unyielding_defender.dds`

```text
Tiny game UI icon of a thick bronze-studded round shield with a taotie beast face, arrows stuck in it. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

**K7rt　冬将军**　`embattle_winter_soldier.dds`

```text
Tiny game UI icon of a fur-trimmed iron helmet covered in frost and icicles, resting on a small mound of snow. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Extremely simplified to one or two objects, no backing shape, centred, filling about 88 percent of a square frame, readable at 30 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no cast shadow. No text, no lettering, no border, no watermark.
```

## 幕府职事图标

成品 60×60，生成 1024×1024，放 `icons/character_interactions/`。

**K8a　幕府第一席（管理）**　`WJ_mufu_role_1.dds`

```text
Game UI icon of a bundle of bamboo counting rods beside a small wooden grain measure. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K8b　幕府第二席（外交）**　`WJ_mufu_role_2.dds`

```text
Game UI icon of a tasselled envoy's staff laid over a folded silk letter. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K8c　幕府第三席（谋略）**　`WJ_mufu_role_3.dds`

```text
Game UI icon of a short dagger hidden halfway inside a rolled map. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K8d　幕府第四席（军事）**　`WJ_mufu_role_4.dds`

```text
Game UI icon of a bronze tiger tally over two crossed arrows. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**K8e　幕府第五席（学识）**　`WJ_mufu_role_5.dds`

```text
Game UI icon of an opened bundle of bamboo slips with a writing brush. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

## 人物特质图标

成品 120×120，生成 1024×1024（横幅按比例），放 `icons/traits/`。

**K9a　抗命**　`hd_c2_kanghun_trait.dds`　底布：红圆（负面身份） `_frame_fame_bad`

```text
Game trait icon object: a wild goose betrothal gift lying on a lacquer tray, its red silk ribbon cut through by small iron scissors. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K9b　狼子**　`hd_c2_langzi_child_trait.dds`　底布：绿菱形（先天、血统） `_frame_physical_good`

```text
Game trait icon object: a small human child's hand resting on a wolf cub's head. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K9c　狼血**　`hd_c2_langzi_blood_trait.dds`　底布：绿菱形（先天、血统） `_frame_physical_good`

```text
Game trait icon object: a grey wolf's face with amber eyes, one half of it fading into a man's face. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K9d　凉州边将**　`hd_lz_bianjiang.dds`　底布：赤陶盾形（将领） `_frame_commander`

```text
Game trait icon object: a small rammed-earth frontier beacon tower with a short flame on top and a lamellar helmet in the foreground. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K9e　名士**　`hd_yuedan_mingshi.dds`　底布：蓝圆（中性身份） `_frame_fame_neutral`

```text
Game trait icon object: a deer-tail whisk fan lying over a single inscribed wooden tablet . Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K9f　王佐之才**　`hd_wangzuo_zhicai.dds`　底布：蓝绿方形（才艺） `_frame_lifestyle`

```text
Game trait icon object: a jade-handled feather fan resting on a spread strategy map with small stone weights. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

**K9g　嗣子**　`SanGong_Sizi.dds`　底布：蓝圆（中性身份） `_frame_fame_neutral`

```text
Game trait icon object: a small ancestral spirit tablet with a young green branch grafted beside it. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. Compact cut-out subject with a clean closed outline, centred, filling about 88 percent of a square frame, readable at 60 pixels. The object only: no cloth, no shield-shaped backing, no badge, no backing shape, no scenery behind it. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground shadow, no cast shadow. No text, no lettering, no border, no watermark.
```

## 派系战争借口

成品 60×60，生成 1024×1024，放 `icons/casus_bellis/`。

**K10a　拥立派系战争**　`install_puppet_faction_war.dds`

```text
Game UI icon of a child-sized mianguan crown with bead strings held up by a large armoured hand. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. The mianguan is a thin flat board over a low round cap pinned by one horizontal jade hairpin, with only a few short, thick bead strings hanging from its front and back edges; no belt, no buckle, not a top hat. No text, no lettering, no border, no watermark.
```

**K10b　割据派系战争**　`install_warlord_faction_war.dds`

```text
Game UI icon of a tasselled command staff and a bronze yue axe standing together on a patch of earth. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

## 学派革新图标

成品 180×120，生成 1536×1024，放 `icons/culture_innovations/`。

**B12a　章句之学**　`sot_innovation_zhangju.dds`

```text
Small horizontal painting, aspect ratio 3:2: close view of a scholar's hands marking phrases on bamboo slips with a red-tipped brush. Semi-realistic digital oil painting in the style of Crusader Kings III innovation art, tight close-up on hands or objects, one warm light source, deep brown shadows, muted sepia palette with one accent colour, broad brushstrokes, scene fills the whole frame edge to edge. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century, people sit on mats at low tables. No text, no lettering, no border, no watermark.
```

**B12b　古文训诂**　`sot_innovation_guwen.dds`

```text
Small horizontal painting, aspect ratio 3:2: old dusty bamboo slips being drawn from a broken rammed-earth wall by lamplight. Semi-realistic digital oil painting in the style of Crusader Kings III innovation art, tight close-up on hands or objects, one warm light source, deep brown shadows, muted sepia palette with one accent colour, broad brushstrokes, scene fills the whole frame edge to edge. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century, people sit on mats at low tables. No text, no lettering, no border, no watermark.
```

**B12c　天人感应**　`sot_innovation_tianren.dds`

```text
Small horizontal painting, aspect ratio 3:2: a court astronomer on a terrace looking up at a comet above a bronze armillary ring. Semi-realistic digital oil painting in the style of Crusader Kings III innovation art, tight close-up on hands or objects, one warm light source, deep brown shadows, muted sepia palette with one accent colour, broad brushstrokes, scene fills the whole frame edge to edge. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century, people sit on mats at low tables. No text, no lettering, no border, no watermark.
```

**B12d　名教之治**　`sot_innovation_mingjiao.dds`

```text
Small horizontal painting, aspect ratio 3:2: a son in hemp robes kneeling with a food tray before an ancestral altar. Semi-realistic digital oil painting in the style of Crusader Kings III innovation art, tight close-up on hands or objects, one warm light source, deep brown shadows, muted sepia palette with one accent colour, broad brushstrokes, scene fills the whole frame edge to edge. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century, people sit on mats at low tables. No text, no lettering, no border, no watermark.
```

**B12e　贵无**　`sot_innovation_guiwu.dds`

```text
Small horizontal painting, aspect ratio 3:2: an empty lacquer bowl on a bare mat, a scholar's shadow falling beside it. Semi-realistic digital oil painting in the style of Crusader Kings III innovation art, tight close-up on hands or objects, one warm light source, deep brown shadows, muted sepia palette with one accent colour, broad brushstrokes, scene fills the whole frame edge to edge. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century, people sit on mats at low tables. No text, no lettering, no border, no watermark.
```

**B12f　任自然**　`sot_innovation_ziran.dds`

```text
Small horizontal painting, aspect ratio 3:2: a barefoot scholar with loose robe and untied hair reclining in a bamboo grove with a wine cup. Semi-realistic digital oil painting in the style of Crusader Kings III innovation art, tight close-up on hands or objects, one warm light source, deep brown shadows, muted sepia palette with one accent colour, broad brushstrokes, scene fills the whole frame edge to edge. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century, people sit on mats at low tables. No text, no lettering, no border, no watermark.
```

**B12g　金丹**　`sot_innovation_jindan.dds`

```text
Small horizontal painting, aspect ratio 3:2: glowing cinnabar and gold pellets in a small tripod furnace, an alchemist's hand with tongs. Semi-realistic digital oil painting in the style of Crusader Kings III innovation art, tight close-up on hands or objects, one warm light source, deep brown shadows, muted sepia palette with one accent colour, broad brushstrokes, scene fills the whole frame edge to edge. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century, people sit on mats at low tables. No text, no lettering, no border, no watermark.
```

**B12h　符水**　`sot_innovation_fushui.dds`

```text
Small horizontal painting, aspect ratio 3:2: a talisman strip burning over a clay bowl of water held by a kneeling patient. Semi-realistic digital oil painting in the style of Crusader Kings III innovation art, tight close-up on hands or objects, one warm light source, deep brown shadows, muted sepia palette with one accent colour, broad brushstrokes, scene fills the whole frame edge to edge. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century, people sit on mats at low tables. No text, no lettering, no border, no watermark.
```

**B12i　格义**　`sot_innovation_geyi.dds`

```text
Small horizontal painting, aspect ratio 3:2: a Central Asian monk and a Han scholar comparing a palm-leaf manuscript with bamboo slips. Semi-realistic digital oil painting in the style of Crusader Kings III innovation art, tight close-up on hands or objects, one warm light source, deep brown shadows, muted sepia palette with one accent colour, broad brushstrokes, scene fills the whole frame edge to edge. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century, people sit on mats at low tables. No text, no lettering, no border, no watermark.
```

**B12j　般若性空**　`sot_innovation_bore.dds`

```text
Small horizontal painting, aspect ratio 3:2: a monk's open palm with light passing through drifting incense smoke. Semi-realistic digital oil painting in the style of Crusader Kings III innovation art, tight close-up on hands or objects, one warm light source, deep brown shadows, muted sepia palette with one accent colour, broad brushstrokes, scene fills the whole frame edge to edge. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century, people sit on mats at low tables. No text, no lettering, no border, no watermark.
```

**B12k　禅数**　`sot_innovation_chanshu.dds`

```text
Small horizontal painting, aspect ratio 3:2: a seated monk meditating in a cave, one hand counting breaths on its finger joints. Semi-realistic digital oil painting in the style of Crusader Kings III innovation art, tight close-up on hands or objects, one warm light source, deep brown shadows, muted sepia palette with one accent colour, broad brushstrokes, scene fills the whole frame edge to edge. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century, people sit on mats at low tables. No text, no lettering, no border, no watermark.
```

**B12l　念佛往生**　`sot_innovation_nianfo.dds`

```text
Small horizontal painting, aspect ratio 3:2: believers' joined hands facing a small gilt Buddha, a white lotus pond glowing behind. Semi-realistic digital oil painting in the style of Crusader Kings III innovation art, tight close-up on hands or objects, one warm light source, deep brown shadows, muted sepia palette with one accent colour, broad brushstrokes, scene fills the whole frame edge to edge. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century, people sit on mats at low tables. No text, no lettering, no border, no watermark.
```

## 灾害图标

成品 240×240，生成 1024×1024，放 `icons/situation_types/`。

**B13a　野火**　`natural_disaster_bushfire.dds`

```text
Game UI icon of a burning pine tree on a small dark ridge, orange flames leaning in the wind. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**B13b　山崩**　`natural_disaster_landslide.dds`

```text
Game UI icon of a mountainside sliding down with boulders and broken trees onto a road. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**B13c　雪灾**　`natural_disaster_snowstorm.dds`

```text
Game UI icon of a small tiled farmhouse buried to its eaves in wind-driven snow. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**B13d　沙暴**　`natural_disaster_sandstorm.dds`

```text
Game UI icon of a towering ochre wall of dust swallowing a beacon tower. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**B13e　雪崩**　`natural_disaster_avalanche.dds`

```text
Game UI icon of a steep white peak with a mass of snow breaking off in billows. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**B13f　海啸**　`natural_disaster_coastal_earthquake.dds`

```text
Game UI icon of a huge dark green sea wave rising over a small wooden fishing hut on stilts. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**B13g　火山喷发**　`natural_disaster_volcanic_eruption.dds`

```text
Game UI icon of a dark volcanic cone with glowing lava streams and a heavy ash column. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

## 灾后重建工程图标

成品 120×120，生成 1024×1024，放 `icons/great_projects/`。

**B14a　野火重建**　`great_project_bushfire.dds`

```text
Game UI icon of charred tree stumps with green saplings and a wooden water bucket. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**B14b　山崩重建**　`great_project_landslide.dds`

```text
Game UI icon of workers' baskets, a shoulder pole and a stone retaining wall half built against a slope. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**B14c　雪灾重建**　`great_project_snowstorm.dds`

```text
Game UI icon of a farmhouse roof being re-thatched, a wooden snow shovel leaning on the wall. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**B14d　沙暴重建**　`great_project_sandstorm.dds`

```text
Game UI icon of a well head with a rope pulley and a straw-grid windbreak in sand. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**B14e　雪崩重建**　`great_project_avalanche.dds`

```text
Game UI icon of a mountain road cleared through snow, with timber barrier posts and a mallet. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**B14f　海啸重建**　`great_project_coastal_earthquake.dds`

```text
Game UI icon of a sea dyke of stacked stone with a small boat frame under repair. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```

**B14g　火山重建**　`great_project_volcanic_eruption.dds`

```text
Game UI icon of a plough cutting through dark ash soil with fresh green shoots. Hand-painted semi-realistic game icon in the style of Crusader Kings III: simplified chunky forms, visible soft brushwork, crisp silhouette, thin dark painted edge lines, warm key light from above and slightly left, darker underside, worn aged materials, muted earthy browns, old gold and desaturated reds or blues. One centred object group in slight three-quarter view, filling about 85 percent of a square frame, still readable at 60 pixels. Historically grounded material culture of China and its steppe frontier, 2nd to 5th century. Isolated on a plain flat light grey background, no ground, no cast shadow. No text, no lettering, no border, no watermark.
```
