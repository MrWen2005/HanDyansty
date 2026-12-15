'use strict';
// Native flavor matching/IsCountyCapital are fixture inputs; actual rendering remains a CK3 check.
const assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const {read, parse, byName, one, runner} = require('./helpers/ck3_effect_harness');
const base = path.resolve(__dirname, '..');
const defs = file => byName(parse(read(file)));
const registered = new Set(), parents = new Map();
for (const file of fs.readdirSync(path.join(base, 'common/landed_titles')).filter(f => f.endsWith('.txt'))) {
 const walk = (rows, parent) => { for (const n of rows) {
  if (/^b_/.test(n.key) && n.children) { registered.add(n.key); parents.set(n.key, parent); }
  if (n.children) walk(n.children, n.key);
 }};
 walk(parse(read('common/landed_titles/' + file)).children);
}
const adapters = Object.values(defs('common/flavorization/WJ_peerage_title_suffixes.txt')).filter(n => n.key.startsWith('WJ_castle_suffix_'));
assert.deepEqual(new Set(adapters.map(n => one(n, 'titles').children[0].key)), registered);
for (const n of adapters) {
 assert.equal(one(n, 'tier').value, 'barony');
 assert.equal(one(n, 'holding').value, 'castle_holding');
 assert.equal(one(n, 'priority').value, '901');
 assert.equal(one(one(n, 'flavourization_rules'), 'top_liege').value, 'no');
 assert.deepEqual(one(n, 'governments').children.map(x => x.key), ['celestial_government', 'republic_government']);
 assert(!n.children.some(x => x.key === 'flag'), 'a holder-wide flag cannot identify a capital barony');
 assert.equal(one(n, 'titles').children.length, 1);
}
const landRules = defs('common/flavorization/WJ_hanjin_land_titles.txt');
const han = 'celestial_government', republic = 'republic_government';
const namedIDs = new Map();
for (const [gov, kind] of [[han, 'castle'], [republic, 'pass']]) {
 const named = landRules['WJ_title_named_' + kind], regular = landRules['WJ_title_' + kind];
 for (const rule of [named, regular]) {
  assert.equal(one(rule, 'type').value, 'title');
  assert.equal(one(rule, 'tier').value, 'barony');
  assert.equal(one(rule, 'holding').value, 'castle_holding');
  assert.equal(one(rule, 'priority').value, rule === named ? '902' : '900');
  assert.equal(one(one(rule, 'flavourization_rules'), 'top_liege').value, 'no');
  assert.deepEqual(one(rule, 'governments').children.map(n => n.key), [gov]);
 }
 const ids = one(named, 'titles').children.map(n => n.key);
 namedIDs.set(gov, new Set(ids));
 assert.equal(namedIDs.get(gov).size, ids.length);
 for (const id of ids) assert(registered.has(id), id);
}
const suffix = defs('common/customizable_localization/WJ_peerage_names.txt').WJ_CastleBaronySuffix;
assert.equal(one(suffix, 'type').value, 'landed_title');
const engine = runner({effects: {}, triggers: {}, values: {}, primitives: {
 has_government: (holder, _, n) => holder.government === n.value
}});
const suffixKey = title => one(suffix.children.find(n => n.key === 'text' &&
 (!n.children.some(x => x.key === 'trigger') || engine.check(one(n, 'trigger').children, title))), 'localization_key').value;
const county = defs('common/customizable_localization/WJ_peerage_names.txt').WJ_PeerCountySuffix;
const countyRows = county.children.filter(n => n.key === 'text');
assert.equal(one(countyRows[0], 'localization_key').value, 'WJ_peer_country_suffix', 'a valid peerage still takes priority');
const passCountyRow = countyRows.find(n => n.children.some(x => x.key === 'trigger' && x.children.some(x => x.key === 'OR')));
for (const condition of one(one(passCountyRow, 'trigger'), 'OR').children) {
 const title = Object.fromEntries(one(one(passCountyRow, 'trigger'), 'OR').children.map(n => [n.value, {}]));
 title[condition.value] = title;
 assert(engine.check(one(passCountyRow, 'trigger').children, title));
 assert.equal(one(passCountyRow, 'localization_key').value, 'WJ_name_empty');
}
assert(one(one(passCountyRow, 'trigger'), 'OR').children.some(n => n.value === 'title:c_uuii_p_758'));
const loc = (file, key) => {
 const matches = [...read(file).matchAll(new RegExp('^\\s*' + key + ':\\d*\\s+"([^"\\r\\n]*)"', 'gm'))];
 assert.equal(matches.length, 1, file + ' ' + key);
 return matches[0][1];
};
const languages = [
 ['simp_chinese', 'WJ_names_l_simp_chinese.yml', 'WJ_name_memorial_l_simp_chinese.yml', '守将'],
 ['english', 'zz_tr_WJ_names_l_english.yml', 'zz_tr_WJ_name_memorial_l_english.yml', 'Garrison Commander'],
 ['japanese', 'WJ_names_l_japanese.yml', 'WJ_name_memorial_l_japanese.yml', '守将'],
 ['korean', 'WJ_names_l_korean.yml', 'WJ_name_memorial_l_korean.yml', '수장']
];
for (const [lang, names, memorial, rank] of languages) {
 const dir = 'localization/' + lang + '/custom_localization/';
 const file = dir + (lang === 'english' ? 'zz_tr_' : '') + 'WJ_peerage_title_suffixes_l_' + lang + '.yml';
 const locs = new Map([...read(file).matchAll(/^\s*(WJ_castle_suffix_[^\s:]+):\d*\s+"([^"\r\n]*)"/gm)].map(m => [m[1], m[2]]));
 assert.equal(locs.size, registered.size);
 for (const n of adapters) {
  const id = one(n, 'titles').children[0].key;
  assert.equal(locs.get(n.key), "[GetTitleByKey('" + id + "').Custom('WJ_CastleBaronySuffix')]");
 }
 assert.equal(loc(dir + names, 'WJ_title_named_pass'), '');
 assert.equal(loc(dir + names, 'WJ_title_named_castle'), '');
 assert.equal(loc(dir + names, 'WJ_title_castle'), {simp_chinese:'城', english:'Castle', japanese:'城', korean:'성'}[lang]);
 assert.equal(loc(dir + names, 'WJ_title_pass'), '$WJ_title_county$');
 assert.equal(loc(dir + names, 'WJ_name_pass_office'), rank);
 if(lang!=='simp_chinese') assert.equal(loc(dir + memorial, 'WJ_snapshot_WJ_dead_WJ_name_pass_office'), rank + ' ');
 const countyNames = lang === 'english' ? 'localization/english/zz_hd_english_recovery_mixed14a_l_english.yml' : dir + names;
 const deadNames = lang === 'english' ? countyNames : dir + memorial;
 assert(loc(countyNames, 'WJ_name_county_pass').includes(rank));
 assert(loc(deadNames, 'WJ_snapshot_WJ_dead_WJ_name_county_pass').includes(rank));
}
const names = 'localization/simp_chinese/custom_localization/WJ_names_l_simp_chinese.yml';
const geography = 'localization/replace/simp_chinese/uuii_dm_barony_missing_l_simp_chinese.yml';
assert.equal(loc(geography, 'b_uuii_p_1172'), '邺城');
assert.equal(loc(geography, 'b_uuii_p_758'), '虎牢关');
assert.equal(loc(geography, 'b_uuii_p_770'), '轩辕关');
const mapNames = Object.fromEntries([...read(geography).matchAll(/^\s*([bc]_[^:\s]+):\d* +"([^"]*)"/gm)].map(m=>[m[1],m[2]]));
for (const id of registered) {
 const name = mapNames[id];
 if (!name) continue; // Additional regional and vanilla localizations are outside this file.
 assert.equal(namedIDs.get(han).has(id), /[城关]$/.test(name) || name + '城' === mapNames[parents.get(id)], id);
}
const render = (number, capital, government = han, holding = 'castle_holding') => {
 const id = 'b_uuii_p_' + number;
 const rule = adapters.find(n => one(n, 'titles').children[0].key === id);
 if (one(rule, 'holding').value !== holding || !one(rule, 'governments').children.some(g => g.key === government)) return null;
 const key = namedIDs.get(government).has(id) ? (government === han ? 'WJ_title_named_castle' : 'WJ_title_named_pass')
  : suffixKey({holder:{government}, title_province:{is_county_capital:capital}});
 return mapNames[id] + loc(names, key);
};
for (const gov of [han, republic]) {
 for (const currentCapital of [1021, 1023]) for (const [id, name] of [[1021, '曲沃'], [1023, '王官']]) {
  assert.equal(render(id, id === currentCapital, gov), name + (id === currentCapital ? '' : gov === han ? '城' : '县'));
 }
 for (const capital of [true, false]) {
  assert.equal(render(758, capital, gov), '虎牢关');
  assert.equal(render(770, capital, gov), '轩辕关');
 }
}
for (const [id, name] of [[1172, '邺城'], [827, '函谷关'], [669, '燕'], [464, '郓'], [100, '蓼'], [1734, '宛']]) {
 for (const capital of [true, false]) assert.equal(render(id, capital), name);
}
assert.equal(render(817, false), '尹道城');
assert.equal(render(817, false, republic), '尹道');
assert.equal(render(1172, false, republic), '邺城县');
assert.equal(render(1023, false, 'feudal_government'), null);
assert.equal(render(1023, false, han, 'city_holding'), null);
assert.equal(render(1023, false, han, 'church_holding'), null);
assert.equal(loc(names, 'WJ_name_county_pass').replace('[ROOT.Char.GetPrimaryTitle.GetNameNoTierNoTooltip]', '邺城'), '邺城守将');
assert.equal(loc('localization/simp_chinese/custom_localization/WJ_name_memorial_l_simp_chinese.yml', 'WJ_snapshot_WJ_dead_WJ_name_county_pass').replace("[ROOT.Char.Custom('WJ_LastTitleBase')]", '邺城'), '邺城守将 ');

const nativeRank=defs('common/customizable_localization/WJ_native_names.txt').WJ_NativeBaronyRank;
for (const [kind,holding,unit] of [['market','city_holding','市'],['ting','church_holding','亭']]) {
 const regular=landRules['WJ_title_'+kind],named=landRules['WJ_title_named_'+kind];
 for (const rule of [regular,named]) {
  assert.equal(one(rule,'holding').value,holding);
  assert.deepEqual(one(rule,'governments').children.map(n=>n.key),['celestial_government','republic_government']);
  assert.equal(one(one(rule,'flavourization_rules'),'top_liege').value,'no');
 }
 const ids=one(named,'titles').children.map(n=>n.key);
 assert(+one(named,'priority').value>+one(regular,'priority').value);
 assert.deepEqual(new Set(ids),new Set([...registered].filter(id=>mapNames[id]?.endsWith(unit))));
 const row=nativeRank.children.find(n=>n.children?.some(x=>x.value==='WJ_'+kind+'_named_rank'));
 const primary=one(one(row,'trigger'),'primary_title');
 const ending='WJ_name_has_'+kind+'_ending';
 assert.equal(one(primary,ending).value,'yes');
 const trigger=defs('common/scripted_triggers/WJ_name_triggers.txt')[ending];
 assert.deepEqual(new Set(one(trigger,'OR').children.map(n=>n.value)),new Set(ids.map(id=>'title:'+id)));
 assert.equal(loc(names,named.key),'');
 assert.equal(loc(names,regular.key),unit);
 assert.equal(mapNames.b_uuii_p_927+loc(names,regular.key),'丰原'+unit);
}
console.log('PASS: all registered barony adapters and four languages; capital swaps, secondary holdings, real passes, government/holding boundaries, live/dead defender text. Native render/performance pending.');
