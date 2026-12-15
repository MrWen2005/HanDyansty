'use strict';

const assert = require('node:assert/strict');
const path = require('node:path');
const { read, parse, byName, one } = require('./helpers/ck3_effect_harness');

const game = process.env.CK3_GAME || 'E:/SteamLibrary/steamapps/common/Crusader Kings III/game';
const locales = ['simp_chinese', 'english', 'japanese', 'korean'];
// Death data bindings must stay in the native template's context. In-engine,
// SelectLocalization's second-level strings lost TARGET_CHARACTER and spammed errors.
const deathName = field => "[Select_CString( And( Not( TARGET_CHARACTER.IsPlayer ), GetScriptedGui('WJ_uses_contextual_character_name').IsShown( GuiScope.SetRoot( TARGET_CHARACTER.MakeScope ).End ) ), TARGET_CHARACTER.Custom('" +
  (field === 'GetShortUIName' ? 'WJ_GetLinkedCompactUIName' : 'WJ_GetLinkedUIName') + "'), TARGET_CHARACTER." + field + " )]";
const localizations = file => Object.fromEntries(Array.from(
  read(file).matchAll(/^[ \t]+([\w.]+):\d*\s+"([^\r\n]*)"\s*$/gm), ([, key, text]) => [key, text]
));
const murderName = deathName('GetUIName');
const getter = /\[TARGET_CHARACTER\.(Get(?:ShortUIName|UIName(?:Possessive)?))\]/g;
const memoryName = /\[(duel_winner|duel_loser|victim|host)\.(GetTitledFirstName(?:Possessive)?)\]/g;
const memoryFamily = /^(?:(?:lost|won)_duel_desc|murder_feast_(?:solo_kill|massacre|goh_survivor)_)/;

const gate = byName(parse(read('common/scripted_guis/WJ_merit_road_scripted_guis.txt'))).WJ_uses_contextual_character_name;
assert.equal(one(gate, 'scope').value, 'character');
const valid = one(gate, 'is_shown');
assert.equal(one(valid, 'exists').value, 'this');
assert.equal(one(one(valid, 'OR'), 'WJ_name_ui_enabled_trigger').value, 'yes');
assert.equal(one(one(valid, 'OR'), 'WJ_has_miaoshi_trigger').value, 'yes');
const baseGui = 'gui/window_war_declared_overview.gui';
const normalize = source => source.replace(/\r\n/g, '\n');
assert.equal(normalize(read(baseGui)), normalize(read(path.join(game, baseGui)))
  .replace('text = "[Character.GetUINameNoTooltip]"', 'text = "WJ_UI_NAME_WITH_PLAYER"'));
assert.match(read('gui/window_war_overview.gui'), /text = "WJ_UI_NAME_WITH_PLAYER"/);

for (const locale of locales) {
  const dir = 'localization/' + locale;
  const file = dir + '/replace/zz_WJ_contextual_character_names_l_' + locale + '.yml';
  assert(read(file).startsWith('\uFEFF'));
  const loc = localizations(file);
  const native = name => localizations(path.join(game, dir, name + '_l_' + locale + '.yml'));
  const causes = native('death_reasons');
  const patched = Object.keys(loc).filter(key => key.startsWith('death_'));
  assert.deepEqual(patched, Object.keys(causes).filter(key => causes[key].search(getter) >= 0), 'only named stock reasons change');
  for (const key of patched) {
    assert.equal(loc[key], causes[key].replace(getter, (_, field) => deathName(field)), key);
  }
  assert(!Object.hasOwn(loc, 'death_murder'));
  assert(!Object.hasOwn(loc, 'CHARACTER_DEAD_TOOLTIP_HIDE_KILLER'));
  assert(!read(file).includes('WJ_death_named_person'), 'no second-level death name binding');
  assert.equal(loc.CHARACTER_FINDER_NAME, '$WJ_UI_NAME_WITH_PLAYER|U$');
  assert.match(loc.WJ_UI_NAME_WITH_PLAYER_VALID, /'WJ_UI_FULL_NAME_VALID', 'WJ_UI_NAME_WITH_PLAYER_NATIVE'/);
  assert.match(loc.CHARACTER_FINDER_NAME_RELATION, /WJ_GetShortUIName.*GetShortUINameNoTooltip.*GetRelationToString/);
  const memories = native('memories');
  const memoryKeys = Object.keys(memories).filter(key => memoryFamily.test(key) && memories[key].search(memoryName) >= 0);
  for (const key of memoryKeys) {
    const [, person, method] = memories[key].match(new RegExp(memoryName.source));
    const name = person + ".Custom('WJ_GetLinkedUIName')";
    assert(loc[key].includes(name), key);
    assert(loc[key].includes(person + '.' + method), key);
    assert(loc[key].includes(person + '.MakeScope'), key);
  }
  assert(!Object.hasOwn(loc, 'married_desc'));
}
const zh = localizations('localization/simp_chinese/replace/zz_WJ_contextual_character_names_l_simp_chinese.yml');
const nameFormats = localizations('localization/simp_chinese/replace/WJ_character_name_formats_l_simp_chinese.yml');
const officeNames = localizations('localization/simp_chinese/custom_localization/WJ_names_l_simp_chinese.yml');
// Native formats can run without CHARACTER. The office is already in the title or the custom name.
assert.equal(nameFormats.CHARACTER_TITLED_FIRST_NAME, '$TIER$$NAME$');
assert.equal(nameFormats.CHARACTER_TITLE_NAME, '$TIER$');
for (const [key, value] of Object.entries(nameFormats)) {
 if (/^CHARACTER_(TITLE_NAME|TITLED_FIRST_NAME)/.test(key)) assert(!value.includes('CHARACTER.'), key + ' needs to render without a character scope');
}
const nativeOffices=localizations('localization/simp_chinese/replace/WJ_additional_minister_titles_l_simp_chinese.yml');
for(const sex of ['male','female']){
 const tier = nativeOffices['WJ_cheng_xiang_'+sex];
 assert.equal(tier,'');
 for(const [title,person] of [['相国','董卓'],['丞相','王允']]){
  const formatted = nameFormats.CHARACTER_NAME.replace('$TITLE$',title).replace('$TIER$',tier).replace('$NAME$',person);
  assert.equal(formatted,title+'，'+person);
 }
}
assert.equal(officeNames.WJ_name_chancellor.trimEnd(), "[GetTitleByKey('e_WJ_minister_cheng_xiang').GetNameNoTierNoTooltip]");
assert.equal(nameFormats.CHARACTER_TITLED_FIRST_NAME_DYNASTY_ALWAYS_FIRST, '$TIER$，$DYNASTY$$NAME$');
const linkedName = byName(parse(read('common/customizable_localization/WJ_name_offices.txt'))).WJ_GetLinkedUIName;
const deadRankName = one(linkedName.children.find(entry => entry.key === 'text'), 'localization_key').value;
const ranks = localizations('localization/simp_chinese/replace/zz_WJ_real_fief_miaoshi_l_simp_chinese.yml');
assert.equal(deadRankName, 'WJ_rf_dead_full_name');
assert.ok(ranks[deadRankName].includes("Custom('WJ_rf_dead_name_prefix')"));
for (const [term, suffix] of [['duke', '公'], ['king', '王']]) {
  assert.equal(ranks['WJ_rf_dead_' + term], "[ROOT.Char.Custom('WJ_rf_dead_realm')]" + suffix);
}
assert.ok(officeNames.WJ_name_linked_full.includes("[ROOT.Char.GetFirstName][ROOT.Char.Custom('WJ_NameNickname')]"));
const example = '京兆太守 吕布“飞将”';
assert.equal(zh.death_murder_killer.replace(murderName, example), '被京兆太守 吕布“飞将”谋杀');
assert.equal(zh.death_execution_killer.replace(deathName('GetUINamePossessive'), example), '被京兆太守 吕布“飞将”下令处决');
console.log('PASS contextual names across death reasons, unmodified hidden killer cases, finder, war and duel/feast memory entry points.');
