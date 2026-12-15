'use strict';
// Native title/government data are inputs. Execute the actual suffix dispatch, without initialization.
const assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const {read, parse, byName, one, runner} = require('./helpers/ck3_effect_harness');
const defs = f => byName(parse(read(f)));
const root = path.resolve(__dirname, '..'), counties = new Set();
for (const file of fs.readdirSync(path.join(root, 'common/landed_titles')).filter(f => f.endsWith('.txt'))) {
 const walk = rows => rows.forEach(n => {
  if (/^c_/.test(n.key) && n.children?.some(x => /^b_/.test(x.key))) counties.add(n.key);
  if (n.children) walk(n.children);
 });
 walk(parse(read('common/landed_titles/' + file)).children);
}
const adapters = Object.values(defs('common/flavorization/WJ_peerage_title_suffixes.txt'))
 .filter(n => n.children?.some(x => x.key === 'tier' && x.value === 'county'));
const adapterFor = new Map(adapters.map(n => [one(n, 'titles').children[0].key, n]));
for (const id of counties) assert(adapterFor.has(id), id + ' must use the shared county readout');
const loc = text => Object.fromEntries([...text.matchAll(/^\s*([^\s:]+):\d*\s+"([^"\r\n]*)"/gm)].map(m => [m[1], m[2]]));
for (const lang of ['simp_chinese', 'english', 'japanese', 'korean']) {
 const text = loc(read('localization/' + lang + '/custom_localization/' +
  (lang === 'english' ? 'zz_tr_' : '') + 'WJ_peerage_title_suffixes_l_' + lang + '.yml'));
 for (const [id, adapter] of adapterFor) {
  assert.deepEqual(one(adapter, 'governments').children.map(n => n.key), ['celestial_government', 'republic_government']);
  assert.equal(one(one(adapter, 'flavourization_rules'), 'top_liege').value, 'no');
  assert(!adapter.children.some(n => n.key === 'flag'));
  assert.equal(text[adapter.key], "[GetTitleByKey('" + id + "').Custom('WJ_PeerCountySuffix')]");
 }
}
const suffix = defs('common/customizable_localization/WJ_peerage_names.txt').WJ_PeerCountySuffix;
let engine;
engine = runner({effects: {}, triggers: {}, values: {}, primitives: {
 has_government: (c, s, n) => c.government === n.value,
 this: (c, s, n, p) => (engine.resolve(n.value, c, s, p) === c) === (n.op !== '!='),
 WJ_peer_valid: (c, s, n) => Boolean(c.validPeer) === (n.value === 'yes')
}});
const chinese = {
 ...loc(read('localization/simp_chinese/mechanisms/WJ_regional_flavour_l_simp_chinese.yml')),
 ...loc(read('localization/simp_chinese/mechanisms/WJ_peerage_l_simp_chinese.yml')),
 ...loc(read('localization/simp_chinese/custom_localization/WJ_names_l_simp_chinese.yml'))
};
const adapterLoc = loc(read('localization/simp_chinese/custom_localization/WJ_peerage_title_suffixes_l_simp_chinese.yml'));
const geography = loc(read('localization/replace/simp_chinese/uuii_dm_barony_missing_l_simp_chinese.yml'));
// The engine supplies the current title and current holder; the test supplies no display marker.
function render(id, base, holder, titleVars = {}) {
 const adapter = adapterFor.get(id);
 assert(adapter, id);
 if (!one(adapter, 'governments').children.some(n => n.key === holder.government)) return null;
 assert.equal(adapterLoc[adapter.key], "[GetTitleByKey('" + id + "').Custom('WJ_PeerCountySuffix')]");
 const title = {holder, vars: titleVars, title_province: {holdingType: 'city_holding'}, ['title:' + id]: null};
 title['title:' + id] = title;
 const row = suffix.children.find(n => n.key === 'text' &&
  (!n.children.some(x => x.key === 'trigger') || engine.check(one(n, 'trigger').children, title)));
 const key = one(row, 'localization_key').value;
 assert(Object.hasOwn(chinese, key), key);
 return base + chinese[key];
}
const holder = {
 government: 'republic_government', governmentFlags: [], is_alive: true, is_independent_ruler: true,
 primary_title: {tier: 2}, highest_held_title_tier: 3,
 titles: [{tier: 2}, {tier: 3, is_noble_family_title: true}], flags: []
};
assert.equal(geography.c_uuii_p_3138, '河池');
assert.equal(geography.b_uuii_p_3615, '马鸣阁');
assert.equal(render('c_uuii_p_3138', geography.c_uuii_p_3138, holder), '河池寨');
assert.equal(render('c_uuii_p_3615', geography.b_uuii_p_3615, holder), '马鸣阁寨');
assert.deepEqual(holder.flags, [], 'name lookup must not require or initialize saved flags');
holder.flags = ['WJ_republic_independent_count'];
assert.equal(render('c_uuii_p_3138', '河池', holder), '河池寨', 'obsolete flags have no influence');
holder.flags = [];
holder.is_independent_ruler = false;
assert.equal(render('c_uuii_p_3138', '河池', holder), '河池寨');
for (const [id,expected] of [[1749,'商城寨'],[669,'燕城寨'],[3670,'白马寨'],[3134,'两当寨']]) {
 const key = 'c_uuii_p_'+id;
 assert.equal(render(key,geography[key],holder),expected);
}

holder.is_independent_ruler = true; holder.primary_title.tier = 3;
assert.equal(render('c_uuii_p_3138', '河池', holder), '河池城', 'an independent duke owning a county still uses 城');
for (const id of [689,669,1749]) {
 const key='c_uuii_p_'+id;
 assert.equal(render(key,geography[key],holder),geography[key]);
}
holder.primary_title.tier = 2; holder.government = 'feudal_government';
assert.equal(render('c_uuii_p_3138', '河池', holder), null);
holder.government = 'celestial_government'; holder.governmentFlags = ['government_is_celestial'];
assert.equal(render('c_uuii_p_3138', '河池', holder), '河池县');
assert.equal(render('c_uuii_p_689',geography.c_uuii_p_689,holder),'鄄城县');
assert.equal(render('c_uuii_p_689',geography.c_uuii_p_689,holder,{wj_peer_name_owner:{validPeer:true},wj_peer_fief_rank:2}),'鄄城国');
assert.equal(render('c_uuii_p_758', '虎牢关', holder), '虎牢关');
assert.equal(render('c_uuii_p_3138', '河池', holder, {wj_peer_name_owner: {validPeer: true}, wj_peer_fief_rank: 2}), '河池国');
const regional = defs('common/flavorization/WJ_regional_flavour_titles.txt');
assert(!regional.WJ_rf_republic_independent_county_land, 'remove the old marker-gated native title rule');
const rule=regional.WJ_rf_republic_default_county_holder;
assert.equal(one(rule,'tier').value,'county');
const policy=one(rule,'flavourization_rules');
assert.equal(one(policy,'only_holder').value,'yes');
assert.equal(one(policy,'spouse_takes_title').value,'no');
assert(!policy.children.some(n=>n.key==='only_independent'));
const rank=defs('common/customizable_localization/WJ_native_names.txt').WJ_RepublicCountyRank;
const choices=defs('common/scripted_triggers/WJ_name_triggers.txt');
const titles=Object.fromEntries(one(choices.WJ_name_title_office_full_default,'OR').children.map(n=>[n.value,{}]));
titles['title:c_uuii_p_3670']={};
const rankEngine=runner({effects:{},values:{},triggers:choices,primitives:{is_landless_type_title:(_,s,n)=>n.value==='no'}});
for (const [id,full,expected] of [[1749,undefined,'商城豪帅'],[3134,0,'两当豪帅'],[3134,1,'两当寨豪帅'],[3670,1,'白马寨豪帅']]) {
 const key='c_uuii_p_'+id;
 const title=Object.assign(Object.create(titles),{tier:2,is_noble_family_title:false,vars:full===undefined?{}:{wj_office_full_choice:full}});
 title['title:'+key]=title;
 const character={is_alive:true,primary_title:title};
 const row=rank.children.find(n=>n.key==='text'&&rankEngine.check(n.children.find(x=>x.key==='trigger')?.children||[],character));
 assert.equal(geography[key]+chinese[one(row,'localization_key').value],expected);
}
console.log('PASS: actual county adapters -> exact Title context -> current holder -> final 河池寨/马鸣阁寨, without startup or saved flags; primary-tier/family-tier distinction, vassals, higher rulers, other governments and peerage priority. Native rendering pending.');
