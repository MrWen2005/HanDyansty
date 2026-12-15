// node tests/log_audit_followup.cjs -- offline production checks, not CK3 engine acceptance.
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {parse, byName, one, runner} = require('./helpers/ck3_effect_harness');
const mod = path.resolve(__dirname, '..');
const native = process.env.CK3_GAME_DIR || 'E:/SteamLibrary/steamapps/common/Crusader Kings III/game';
const read = (f, base=mod) => fs.readFileSync(path.join(base,f),'utf8');
const defs = (f, base=mod) => byName(parse(read(f,base)));
const walk = n => [n, ...(n.children || []).flatMap(walk)];
const shape = n => [n.key,n.op,n.value,n.children?.map(shape)];
let failed = 0;
function check(label, fn) {
 try { fn(); console.log('PASS '+label); }
 catch(e) { failed++; console.error('FAIL '+label+': '+e.message); }
}
check('N01 absent, empty, populated and self-owned military drafts',()=>{
 const effect=defs('common/scripted_effects/WJ_military_transfer_effects.txt').WJ_mt_snapshot_side;
 const values=Object.fromEntries(walk(effect).filter(n=>n.key==='value'&&/^WJ_/.test(n.value)).map(n=>[n.value,0]));
 Object.assign(values,{WJ_mt_order_score:80,WJ_mt_consequence_score:10,WJ_mt_chips_score_a:5,WJ_mt_chips_score_b:7});
 const game=runner({effects:{snapshot:effect},triggers:{},values,primitives:{
  has_variable_list:(c,s,n)=>Object.hasOwn(c.lists||{},n.value),
  variable_list_size:(c,s,n,p)=>{
   const name=one(n,'name').value;
   assert(Object.hasOwn(c.lists||{},name),'read a list that has not been created');
   return c.lists[name].length>game.number(one(n,'value'),c,s,p);
  },
 }});
 for(const side of ['a','b']) for(const state of ['absent','empty','populated','self']) {
  const c={vars:{wj_mt_a:{}}};
  if(state!=='absent')c.lists={wj_mt_pending:state==='empty'?[]:[{}]};
  if(state==='self')c.vars.wj_mt_a=c;
  game.run('snapshot',c,{}, {SIDE:side});
  const expected=state==='populated'?(side==='a'?95:97):100;
  assert.equal(c.vars['wj_mt_agreement_'+side],expected,state+' '+side);
  assert.equal(c.vars['wj_mt_chance_'+side],expected);
 }
});
check('N03 title-only noble-family succession uses the supported law interface',()=>{
 const law=defs('common/laws/WJ_qin_succession_law.txt').WJ_fief_qin_succession_law;
 assert(!law.children.some(n=>n.key==='can_realm_have'),'title-only succession cannot declare realm eligibility');
 const original=defs('common/laws/01_title_succession_laws.txt',native).noble_family_succession_law;
 assert.deepEqual(shape(one(law,'succession')),shape(one(original,'succession')));
 assert.equal(one(law,'flag').value,'can_designate_heirs');
});
check('N10-A actual harvest rewards read province tax, retaining multipliers and minima',()=>{
 const file='common/task_contracts/admin_contracts.txt';
 const task=defs(file).bountiful_harvest;
 const original=defs(file,native).bountiful_harvest;
 const amount=(tree,key)=>walk(one(walk(tree).find(n=>n.key===key&&n.children),'effect')).find(n=>n.key==='add_gold');
 const game=runner({effects:{},triggers:{},values:{governance_task_contract_tier_value:2,estate_granary_gold_bonus_value:0},primitives:{has_domicile_building_or_higher:()=>false}});
 for(const [key,mult,min] of [['harvest_sell_excess',10,2],['harvest_claim_it_yourself',25,5]]) {
  const gold=amount(task,key);
  assert.deepEqual(shape(gold),shape(amount(original,key)));
  for(const tax of [12,0.001]) {
   const c={domicile:{}};
   const scopes={task_contract:{task_contract_location:{total_monthly_tax_income:tax}}};
   assert.equal(game.number(gold,c,scopes),Math.max(min,Math.round(tax*mult*2)));
  }
 }
});
check('N10-B complete native tribute fallback and readings retain Beta map exclusions',()=>{
 const file='common/script_values/tgp_tribute_mission_values.txt';
 const here=structuredClone(defs(file).excessive_gold_tribute_value);
 const original=structuredClone(defs(file,native).excessive_gold_tribute_value);
 assert.equal(here.children[0].key,'save_temporary_scope_as');
 assert.equal(here.children[0].value,'tribute_target');
 // The only non-native target selectors are Beta's already disabled, absent-map powers.
 for(const tree of [here,original]) {
  const selection=tree.children.find(n=>n.key==='if');
  selection.children=selection.children.filter(n=>n.key!=='else_if');
 }
 assert.deepEqual(shape(here),shape(original));
 const text=read(file);
 assert(!/title:h_(roman_empire|eastern_roman_empire|dar_al_islam|india|roman_republic)/.test(text));
});
check('N06-B non-character schemes are excluded from both generic target searches',()=>{
 const event=defs('events/dlc/tgp/tgp_movement_events.txt')['tgp_movement_events.0060'];
 const option=event.children.find(n=>n.key==='option'&&one(n,'name').value==='tgp_movement_events.0060.a');
 const any=walk(option).find(n=>n.key==='any_scheme');
 const branch=option.children.find(n=>n.key==='else');
 const filter=one(one(branch,'random_scheme'),'limit');
 const rival={},guest={};
 const game=runner({effects:{},triggers:{},values:{},primitives:{
  is_scheme_target_type:(c,s,n)=>c.kind===n.value,
  scheme_target_character:(c,s,n)=>{
   assert.equal(c.kind,'character','cannot read a character from another target type');
   return c.target===s[n.value.replace('scope:','')];
  },
 }});
 const scopes={rival,guest};
 for(const nodes of [any.children,filter.children]) {
  assert.equal(game.check(nodes,{kind:'faith',is_hostile:true},scopes),false);
  assert.equal(game.check(nodes,{kind:'title',is_hostile:true},scopes),false);
  assert.equal(game.check(nodes,{kind:'character',is_hostile:true,target:rival},scopes),true);
  assert.equal(game.check(nodes,{kind:'character',is_hostile:true,target:guest},scopes),false);
 }
});
check('N09 claimant labels select a static fallback before accessing a player',()=>{
 const file='localization/simp_chinese/replace/WJ_native_overrides_l_simp_chinese.yml';
 const text=read(file);
 const loc=key=>{
  const line=text.split(/\r?\n/).find(l=>new RegExp('^\\s*'+key+':(?:\\d+)?\\s').test(l));
  assert(line,'missing '+key);return line;
 };
 for(const [key,dynamic,fallback,custom] of [
  ['claimant_faction','WJ_claimant_faction_player_name','WJ_claimant_faction_vanilla','WJClaimantFactionName'],
  ['claimant_faction_desc','WJ_claimant_faction_player_desc','WJ_claimant_faction_vanilla_desc','WJClaimantFactionDescription'],
 ]) {
  assert(loc(key).includes("SelectLocalization(GetPlayer.IsValid, '"+dynamic+"', '"+fallback+"')"));
  assert(loc(dynamic).includes("GetPlayer.Custom('"+custom+"')"));
  assert(!loc(fallback).includes('GetPlayer'));
 }
});
check('N04-B only one Xiahou family title is defined and referenced in history',()=>{
 const kept='c_hd_nf_famous_h_uuii_book_house_548814db6ff4';
 const removed='c_hd_nf_famous_h_uuii_book_house_d8c5b5c5ec35';
 const titles=defs('common/landed_titles/zz_hd_184_famous_noble_families.txt');
 assert(titles[kept]);assert(!titles[removed]);
 for(const file of fs.readdirSync(path.join(mod,'history/titles')).filter(f=>f.endsWith('.txt')))
  assert(!read('history/titles/'+file).includes(removed),'dangling history reference in '+file);
 const people=defs('history/characters/00_yuzhou.txt');
 for(const key of ['xia_hou_dun','xia_hou_shang','xia_hou_zuo']) {
  assert(people[key],key+' must remain');assert.equal(one(people[key],'dynasty_house').value.replace(/"/g,''),'qiaojun_xiahou');
 }
});
check('L19 sponsor AI excludes missing capitals and retains current native decision rules',()=>{
 const file='common/decisions/dlc_decisions/gdp/gdp_merchant_decisions.txt';
 const source=fs.existsSync(path.join(mod,file))?read(file):read(file,native);
 const tree=parse(source),decision=byName(tree).gdp_sponsor_merchant_company_decision;
 const eligibility=one(decision,'ai_potential');
 const game=runner({effects:{},triggers:{},values:{},primitives:{
  any_province_domicile:(c,s,n)=>c.domiciles.some(d=>game.check(n.children,d,{...s,prev:c})),
 }});
 const capital=domiciles=>({provinces:[{domiciles}]});
 for(const [tier,county,expected] of [[4,undefined,false],[3,capital([]),false],[4,capital([]),true],
  [5,capital([{owner:{governmentFlags:['government_is_merchant']}}]),false],
  [6,capital([{owner:{governmentFlags:[]}}]),true]])
  assert.equal(game.check(eligibility.children,{highest_held_title_tier:tier,capital_county:county}),expected);
 const copy=structuredClone(tree),potential=one(byName(copy).gdp_sponsor_merchant_company_decision,'ai_potential');
 assert.equal(potential.children.filter(n=>n.key==='exists'&&n.value==='capital_county').length,1);
 potential.children=potential.children.filter(n=>!(n.key==='exists'&&n.value==='capital_county'));
 assert.deepEqual(shape(copy),shape(parse(read(file,native))));
});
check('N12 track icon resolves and layout children use native positioning',()=>{
 const icon='gfx/interface/icons/trait_level_tracks/hd_lz_bianjiang.dds';
 assert(fs.readFileSync(path.join(mod,icon)).equals(fs.readFileSync(path.join(native,'gfx/interface/icons/trait_level_tracks/rough_terrain_expert.dds'))));
 // GUI type declarations are not CK3 script statements; use the existing layout's exact component.
 const gui=read('gui/WJ_military_transfer.gui');
 const start=gui.indexOf('hbox = { parentanchor = hcenter widgetanchor = hcenter position = { 0 685 } spacing = 8');
 const end=gui.indexOf('text_single = { text = WJ_mt_v6_total',start);
 assert(start>=0&&end>start);
 const row=gui.slice(start,end),icons=[...row.matchAll(/icon\s*=\s*\{ size = \{ 9 9 \}([^\n]+)/g)];
 assert.equal(icons.length,2);
 for(const icon of icons)assert(!/\b(position|parentanchor|widgetanchor)\s*=/.test(icon[1]));
 assert(row.includes('light_green.dds')&&row.includes('light_red.dds'));
 assert(!read('gui/WJ_tingyi.gui').includes('align = top|center'));
 assert(read('gui/WJ_tingyi.gui').includes('align = top|hcenter'));
});
check('judicial previews tolerate no target and retain selected-person and general-amnesty scores',()=>{
 const values=defs('common/script_values/WJ_tingyi_attitude_values.txt');
 // Crime assessment and legal multiplier are engine-context fixtures; scoring branches are production AST.
 const game=runner({effects:{},triggers:{},readOnly:true,values:{...values,
  WJ_ty_penalty_justification:45,WJ_ty_target_crime_grade:2,WJ_ty_legal_multiplier:2,
 },primitives:{
  has_trait:(c,s,n)=>(c.traits||[]).includes(n.value),
  'scope:wj_ty_observer':(c,s,n,p)=>{
   if(n.children)return game.check(n.children,s.wj_ty_observer,{...s,prev:c},p);
   const target=game.resolve(n.value,c,s,p);
   assert(target!=null,'judicial preview compared an unset target');
   return s.wj_ty_observer===target;
  },
 }});
 const cases=[
  ['justice',11,1,[],45,0],['justice',5,3,[],45,0],['justice',5,1,[],0,0],
  ['justice',13,2,[],45,0],['justice',13,1,[],0,0],['legal',11,1,[],45,0],
  ['collective',11,2,[],-60,0],['collective_fairness',11,2,['just'],-15,0],
  ['compassion',11,1,['compassionate'],-15,0],
  ['compassion',11,2,['compassionate'],-30,0],
  ['compassion',16,1,['compassionate'],-20,0],
  ['amnesty',21,1,['compassionate'],9,25],
 ];
 for(const [part,topic,tier,traits,selected,empty] of cases) {
  const observer={traits},target={};
  for(const state of ['absent','selected','self']) {
   const c={vars:{wj_ty_topic:topic,wj_ty_tier:tier}};
   if(state!=='absent')c.vars.wj_ty_target=state==='self'?observer:target;
   const scopes={wj_ty_observer:observer};
   const expected=state==='selected'?selected:empty;
   assert.equal(game.number(values['WJ_ty_political_'+part],c,scopes),expected,part+' '+state);
   // The footer/attitude breakdown reaches these same values through the public score.
   if(part!=='legal')assert.equal(game.number(values.WJ_ty_political_public,c,{
    ...scopes,wj_ty_row_group:10,wj_ty_row_source:'flag:WJ_ty_bd_political_'+part,
   }),expected,'public '+part+' '+state);
  }
 }
 const c={vars:{wj_ty_topic:19,wj_ty_tier:1,wj_ty_emperor:{is_at_war:true}}};
 assert.equal(game.number(values.WJ_ty_political_amnesty,c,{wj_ty_observer:{traits:['compassionate']}}),35,
  'general amnesty retains its personality and wartime scores without a person target');
});
console.log('CK3 loading, rendering, succession delivery and live object lifetimes: NOT_RUN.');
if(failed)process.exitCode=1;
