'use strict';
const assert = require('node:assert/strict');
const {read, parse, byName, one, runner} = require('./helpers/ck3_effect_harness');
const defs = file => byName(parse(read(file)));
const custom = Object.assign({}, ...['WJ_name_offices','WJ_name_memorial','WJ_harem_names','WJ_name_fragments','WJ_native_names','WJ_life_memory_loc']
 .map(file => defs('common/customizable_localization/' + file + '.txt')));
const nameTriggers = defs('common/scripted_triggers/WJ_name_triggers.txt');
const loc = file => Object.fromEntries([...read(file).matchAll(/^\s*([\w.]+):\d*\s*"(.*)"/gm)]
 .map(match => [match[1], match[2]]));
const names = {
 ...loc('localization/simp_chinese/custom_localization/WJ_name_memorial_l_simp_chinese.yml'),
 ...loc('localization/simp_chinese/mechanisms/WJ_harem_l_simp_chinese.yml'),
 ...loc('localization/simp_chinese/custom_localization/WJ_court_context_l_simp_chinese.yml'),
 ...loc('localization/simp_chinese/custom_localization/WJ_names_l_simp_chinese.yml'),
 ...loc('localization/simp_chinese/replace/WJ_native_overrides_l_simp_chinese.yml')
};

// The concept page and the current councillor share the same duties.
const court = loc('localization/simp_chinese/replace/zz_hd_han_court_l_simp_chinese.yml');
for(const duties of [court.minister_grand_chancellor_action_breakdown, names.WJ_desc_councillor_chancellor_actions,
 court.minister_of_rites_action_breakdown, names.WJ_desc_councillor_court_chaplain_actions]) {
 assert.ok(duties);
 assert.doesNotMatch(duties,/WJ_office_peerage_|爵号与食邑|\\n#!#!$/);
}
for(const rites of [court.minister_of_rites_action_breakdown,names.WJ_desc_councillor_court_chaplain_actions])
 assert.ok(rites.includes('$WJ_office_rites_shihao_action$'));
assert.match(court.WJ_office_rites_shihao_action,/谥/);

const identityFacts = [
 'WJ_has_miaoshi_trigger','WJ_inner_emperor_trigger','WJ_name_local_king_trigger','WJ_harem_member',
 'WJ_rf_has_fief','WJ_cr_crowned_king','WJ_name_capital_prefect','WJ_royal_crown_prince',
 'WJ_name_peer_is_primary','WJ_name_xiang_trigger','WJ_name_pass_county_trigger','WJ_zhoumu_active',
 'WJ_name_baron_trigger','WJ_peer_valid','WJ_dd_head_trigger','WJ_name_family_head_trigger',
 'WJ_mufu_member_valid','WJ_name_court_honor_trigger','WJ_name_court_service_held_trigger',
 'WJ_name_local_official_display_trigger','WJ_contract_local_official_trigger','WJ_name_dead_child_plain',
 'WJ_name_actual_emperor_trigger','WJ_name_title_office_full','tgp_is_any_minister','tgp_is_minister_title'
];
const sili = {tier:4, base:'司隶', vars:{}};
const currentEmperor = {};
const engine = runner({effects:{},values:{'title:k_uuii_sili':()=>sili,'title:h_china.holder':()=>currentEmperor},triggers:{
 WJ_name_reigning_parent: nameTriggers.WJ_name_reigning_parent,
 WJ_name_office_councillor: nameTriggers.WJ_name_office_councillor,
 WJ_name_has_market_ending: nameTriggers.WJ_name_has_market_ending,
 WJ_name_has_ting_ending: nameTriggers.WJ_name_has_ting_ending,
 WJ_name_basic_office_trigger: nameTriggers.WJ_name_basic_office_trigger,
 WJ_name_ordinary_relative_source_trigger: nameTriggers.WJ_name_ordinary_relative_source_trigger
},primitives:{
 ...Object.fromEntries(identityFacts.map(key => [key,(person,_,n) => Boolean(person[key]) === (n.value === 'yes')])),
 WJ_name_ui_enabled_trigger: () => true,
 is_parent_of: (c,s,n) => { const child=engine.resolve(n.value,c,s);return child?.father===c||child?.mother===c; },
 has_council_position: (person,_,n) => person.seat === n.value,
 has_variable: (person,_,n) => Object.hasOwn(person.vars || {}, n.value),
 has_dead_character_variable: () => false,
 has_trait: (c,_,n) => c.trait===n.value,
 is_spouse_of: (c,scopes,n) => c.primary_spouse===engine.resolve(n.value,c,scopes),
 is_noble_family_title: (c,_,n)=>!!c.is_noble_family_title===(n.value==='yes'),
 has_holding_type: (c,_,n)=>c.holdingType===n.value,
 this:(c,s,n)=>c===engine.resolve(n.value,c,s),
 vassal_contract_has_flag: (c,_,n) => c.contract === n.value
}});

// Evaluate actual name selection and substitutions with native object getters supplied by fixtures.
const otherPrefixes = new Set(['WJ_NameChildPrefix','WJ_NameYangwang','WJ_NameIdentityPrefix',
 'WJ_NameCapitalState','WJ_NameNineGifts','WJ_NamePeerage','WJ_NameNickname']);
function name(key, person) {
 if (otherPrefixes.has(key)) return '';
 if (key==='WJ_LastTitleBase') return person['dead_var:wj_last_title']?.base || '';
 if (key==='WJ_NameCourtService') return person.service+' ';
 const choice = custom[key].children.find(row => row.key === 'text' && engine.check(
  row.children.find(n => n.key === 'trigger')?.children || [], person));
 return render(one(choice,'localization_key').value, person);
}
function render(key, person) {
 assert(Object.hasOwn(names,key), key);
 return names[key].replace(/\$([\w]+)\$/g, (_, nested) => render(nested,person)).replace(/\[([^\]]+)\]/g, (_, expr) => {
  if (expr==="SelectLocalization(ROOT.Char.IsFemale, 'WJ_name_grand_dowager', 'WJ_name_retired_emperor')") return names[person.is_female?'WJ_name_grand_dowager':'WJ_name_retired_emperor'];
  const call = /^ROOT\.Char(\.GetPrimarySpouse)?\.Custom\('([\w]+)'\)$/.exec(expr);
  if (call) return name(call[2], call[1] ? person.primary_spouse : person);
  if (expr === 'ROOT.Char.GetLiege.GetPrimaryTitle.GetBaseNameNoTooltip') return person.liege.primary_title.full;
  if (expr === 'ROOT.Char.GetPrimaryTitle.GetBaseNameNoTierNoTooltip') return person.primary_title.base;
  if (expr === "AddTextIf( Not( StringIsEmpty( ROOT.Char.Custom('WJ_HanjinOfficeFull') ) ), '县' )") return '';
  if (expr === 'ROOT.Char.GetCouncilTitle') return person.office;
  if (expr === 'ROOT.Char.GetPrimaryTitle.GetNameNoTierNoTooltip') return person.primary_title.base;
  if (expr === "ROOT.Char.MakeScope.Var('wj_harem_realm').Title.GetBaseNameNoTierNoTooltip") return person.vars.wj_harem_realm.base;
  if (expr === "ROOT.Char.GetPrimarySpouseOrBetrothed.Custom('WJ_GetLinkedUIName')") return name('WJ_GetLinkedUIName',person.primary_spouse);
  if (expr === "SCOPE.sC('councillor').Custom('WJ_HaremRank')") return name('WJ_HaremRank',person.primary_spouse);
  if (/^ROOT\.Char\.GetFirstName(NoTooltip)?$/.test(expr)) return person.name;
  assert.fail('unexpected getter ' + expr);
 });
}

const han = {primary_title:{full:'汉'}};
const person = (name, data) => ({name,is_alive:true,is_female:false,is_landed:false,is_councillor:false,is_independent_ruler:false,
 titles:[],vars:{},governmentFlags:['government_is_celestial'],...data});
const councillor = (name, office, liege, top_liege=liege) => person(name,{office,liege,top_liege,is_councillor:true});
const jibei = {primary_title:{full:'济北国'}};
const shao = councillor('鲍邵','郡丞',jibei);
const chaoge = {primary_title:{full:'朝歌郡'}};
const xiang = Object.assign(councillor('阎相','郡丞',chaoge),{
 is_landed:true,primary_title:{tier:2,base:'朝歌',prosperity_level:9},
 WJ_contract_local_official_trigger:true,WJ_name_local_official_display_trigger:true
});
for(const [relation,label] of [['father','太上皇 刘普'],['mother','太皇太后 何氏']]){
 const p={is_alive:true,is_female:relation==='mother',name:label.split(' ')[1],vars:{}};
 currentEmperor[relation]=p;
 for(const heir of [false,true]){
  p.WJ_royal_crown_prince=heir;
  for(const key of ['WJ_GetUIName','WJ_GetShortUIName','WJ_GetLinkedUIName','WJ_GetCompactUIName','WJ_GetLinkedCompactUIName'])assert.equal(name(key,p),label);
  assert.equal(name('WJ_NativeDesignation',p),label.split(' ')[0]+' ');
 }
 p.is_alive=false;assert(!engine.check(nameTriggers.WJ_name_reigning_parent.children,p));
 p.is_alive=true;delete currentEmperor[relation];assert(!engine.check(nameTriggers.WJ_name_reigning_parent.children,p));
}
for (const entry of ['WJ_GetUIName','WJ_GetLinkedUIName']) {
 assert.equal(name(entry,shao),'济北国郡丞 鲍邵');
 assert.equal(name(entry,xiang),'朝歌郡郡丞 朝歌长 阎相');
}
jibei.primary_title.full='新邑郡';
assert.equal(name('WJ_GetUIName',shao),'新邑郡郡丞 鲍邵');
assert.equal(name('WJ_NameDesignation',councillor('某','郡丞',{},han)),'郡丞 ');

const li = councillor('李儒','刺奸掾',{primary_title:{full:'相国府'}},han);
const dong = person('董宜',{primary_spouse:li,is_female:true,is_councillor:true,seat:'councillor_spouse'});
assert.equal(name('WJ_GetUIName',li),'相国府刺奸掾 李儒');
assert.equal(name('WJ_GetUIName',dong),'相国府刺奸掾夫人 董宜');
assert.equal(name('WJ_NativeConsortRank',dong),'相国府刺奸掾夫人');
assert.equal(name('WJ_NativeConsortRank',{...dong,is_female:false}),'相国府刺奸掾夫君');
assert.equal(name('WJ_NameRelativeStem',xiang),'朝歌长');
assert.equal(name('WJ_NativeConsortOfficeRank',xiang),'长');
assert.equal(name('WJ_GetUIName',{...dong,office:'主簿',seat:'councillor_steward',liege:chaoge}),'朝歌郡主簿 董宜');
const taiwei = {...councillor('某','太尉',han),tgp_is_any_minister:true};
assert.equal(name('WJ_NameCentralOffice',taiwei),'太尉 ');
assert.equal(name('WJ_NativeConsortRank',{...dong,primary_spouse:taiwei}),'太尉夫人');
assert.equal(name('WJ_NativeConsortRank',{...dong,governmentFlags:[]}),'夫人');

// The engine supplies both the council owner and the incumbent to the name block.
const firstValid = one(one(defs('common/council_positions/00_council_positions.txt').councillor_spouse,'name'),'first_valid');
const seat = (owner, councillor=owner.primary_spouse) => {
 const scopes={root:owner,councillor};
 const match=block=>block.children.find(row=>row.key==='desc'||engine.check(one(row,'trigger').children,owner,scopes));
 const row=match(firstValid),desc=one(row,'desc');
 if(desc.value) return desc.value;
 const part=match(one(desc,'first_valid'));
 const key=part.key==='desc'?part.value:one(part,'desc').value;
 return names[key]?render(key,owner):key;
};
const emperor=person('刘协',{WJ_inner_emperor_trigger:true});
const lady=person('黄淑仪',{is_female:true,WJ_harem_member:true,primary_spouse:emperor,vars:{wj_harem_realm:{holder:emperor,base:'汉'}}});
assert.equal(seat(emperor),'councillor_spouse');
emperor.primary_spouse=lady;
assert(names.cooltip_spouse_listing.includes("government_is_celestial") && names.cooltip_spouse_listing.includes("WJ_cooltip_spouse_han"));
assert.equal(names.WJ_cooltip_spouse_native,'[ROOT.Char.GetPrimarySpouseOrBetrothed.GetName]');
for(const [trait,rank] of [['WJ_harem_guiren','贵人'],['SanGong_GongWei_1','皇后'],['WJ_harem_meiren','美人'],['WJ_harem_gongren','宫人'],['WJ_harem_cainv','采女']]){
 lady.trait=trait;
 assert.equal(render('WJ_cooltip_spouse_han',emperor),'汉'+rank+' 黄淑仪');
 assert.equal(render('WJ_cooltip_spouse_han',emperor),name('WJ_GetUIName',lady));
 assert.equal(seat(emperor),rank);
}
lady.WJ_harem_member=false;delete lady.trait;
assert.equal(seat(emperor),'夫人');
const governor=person('某',{primary_title:{tier:4,base:'荆州'},is_landed:true,WJ_contract_local_official_trigger:true,WJ_name_local_official_display_trigger:true});
const physician=person('马季兰',{primary_spouse:governor,is_female:true,is_councillor:true,seat:'councillor_spouse',WJ_name_court_service_held_trigger:true,service:names.WJ_CP_court_physician_state});
governor.primary_spouse=physician;
assert.equal(name('WJ_GetUIName',physician),'州部医曹 马季兰');
assert.equal(seat(governor),'荆州刺史夫人');
governor.WJ_zhoumu_active=true;
assert.equal(seat(governor),'荆州牧夫人');
governor.WJ_name_local_king_trigger=true;
assert.equal(seat(governor),'councillor_spouse_queen');
const geography=loc('localization/replace/simp_chinese/uuii_dm_barony_missing_l_simp_chinese.yml');

// Exercise the actual title effect. Native name cache invalidation remains an in-game check.
const official=person('甲',{primary_title:sili,is_landed:true,WJ_contract_local_official_trigger:true,
 WJ_name_local_official_display_trigger:true,'title:k_uuii_sili':sili});
const contract='WJ_celestial_province_sili', changes=[];
sili.holder=official;
sili['title:k_uuii_sili']=sili;
const titleRules=defs('common/flavorization/WJ_hanjin_land_titles.txt');
assert.deepEqual(one(titleRules.WJ_title_sili,'titles').children.map(t=>t.key),['k_uuii_sili']);
assert.equal(one(titleRules.WJ_title_sili,'subject_contract_obligation_flags').children[0].key,contract);
const provinceRules={...titleRules,...defs('common/flavorization/WJ_zhoumu_titles.txt')};
const provinceSuffix=(id,flag)=>{
 const match=(rule,key,value)=>!rule.children.some(n=>n.key===key)||one(rule,key).children.some(n=>n.key===value);
 const candidates=Object.values(provinceRules).filter(rule=>rule.children.some(n=>n.key==='type'&&n.value==='title') &&
  one(rule,'tier').value==='kingdom' && match(rule,'titles',id) && match(rule,'subject_contract_obligation_flags',flag));
 return candidates.sort((a,b)=>+one(b,'priority').value-+one(a,'priority').value)[0].key;
};
assert.equal(provinceSuffix('k_sizhou',contract),'WJ_title_province');
assert.equal(provinceSuffix('k_uuii_jingzhou','celestial_province_protectorate'),'WJ_title_duhu');
assert.equal(provinceSuffix('k_uuii_jingzhou','WJ_zhoumu_granted'),'WJ_title_zhoumu');
const refresh=runner({effects:defs('common/scripted_effects/WJ_sili_effects.txt'),triggers:{},values:{},
 primitives:{vassal_contract_has_flag:(c,_,n)=>c.contract===n.value},
 onEffect(n,t){
  if(!['set_title_name','reset_title_name'].includes(n.key))return false;
  assert.equal(t,sili);
  t.base=n.key==='set_title_name'?render(n.value,official):geography.k_uuii_sili;
  changes.push(t.base);
  return true;
 }});
for(const [flag,office,land] of [[contract,'司隶校尉','司隶校尉部'],[null,'司州刺史','司州刺史部'],
 ['celestial_province_protectorate','司州刺史','司州刺史部'],['WJ_zhoumu_granted','司州刺史','司州刺史部'],[contract,'司隶校尉','司隶校尉部']]){
 official.contract=flag;
 refresh.run('WJ_sili_holder_name_changed',official);
 refresh.run('WJ_sili_refresh_name',sili);
 assert.equal(name('WJ_NameBasicOffice',official),office);
 assert.equal(sili.base+name('WJ_NativeProvinceRank',official),office);
 assert.equal(sili.base+render(provinceSuffix('k_uuii_sili',flag),official),land);
}
assert.deepEqual(changes,['司州','司隶']);
official.primary_title={tier:4,base:'荆州'};
assert.equal(name('WJ_NameBasicOffice',official),'荆州刺史');
assert.equal(name('WJ_NativeProvinceRank',official),'刺史');
refresh.run('WJ_sili_refresh_name',{'title:k_uuii_sili':sili,holder:{},vars:{}});
assert.equal(changes.length,2);
const priorOffice = rank => name('WJ_MemoryTitle',{vars:{landed_title:sili,wj_life_office:'flag:'+rank}});
assert.equal(priorOffice('WJ_native_province_inspector'),'司州刺史');
sili.holder={};
refresh.run('WJ_sili_refresh_name',sili);
assert.equal(priorOffice('WJ_native_sili_rank'),'司隶校尉');
delete sili.holder;
refresh.run('WJ_sili_refresh_name',sili);
assert.deepEqual(changes,['司州','司隶','司州','司隶']);

for(const [id,holding,expected] of [[927,'city','丰原市令'],[927,'castle','丰原守将'],[1023,'castle','王官守将'],[927,'church','丰原亭长'],[666,'city','故市令'],[903,'church','辰亭长']]){
 const k='b_uuii_p_'+id;
 const title={tier:1,base:geography[k],title_province:{holdingType:holding+'_holding'}};
 title['title:'+k]=title;
 const baron=person('廖朝',{WJ_name_baron_trigger:true,primary_title:title});
 assert.equal(name('WJ_GetUIName',baron),expected+' 廖朝');
 assert.equal(geography[k]+name('WJ_NativeBaronyRank',baron),expected);
 const office='WJ_dead_WJ_name_'+({city:'city',castle:'pass',church:'ting'})[holding]+'_office';
 const old={is_alive:false,'dead_var:wj_last_title':title,'dead_var:wj_last_office':'flag:'+office};
 old['flag:'+office]='flag:'+office;
 title.title_province.holdingType='other';
 assert.equal(render('WJ_snapshot_'+office,old),expected+' ');
 delete old['dead_var:wj_last_title'];
 assert.equal(render('WJ_snapshot_'+office,old),({city:'市令 ',castle:'守将 ',church:'亭长 '})[holding]);
}
console.log('PASS: official and spouse names, five palace ranks, governor/king seats, native rank vs full barony name. CK3 relations and UI pending.');
