'use strict';
// node tests/log_audit_native.cjs [CK3 game directory]
// Uses production definitions and current native counterparts; engine loading is not simulated.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {parse, byName, one, runner} = require('./helpers/ck3_effect_harness');
const mod = path.resolve(__dirname, '..');
const native = process.argv[2] || 'E:/SteamLibrary/steamapps/common/Crusader Kings III/game';
const read = (f, base=mod) => fs.readFileSync(path.join(base,f),'utf8');
const defs = (f, base=mod) => byName(parse(read(f,base)));
const shape = n => [n.key,n.op,n.value,n.children?.map(shape)];
const check = (label, fn) => { fn(); console.log('PASS '+label); };

check('L11 death catalysts use the incoming reason while the character is still alive', () => {
  const effect = defs('common/scripted_effects/zz_hd_lz_effects.txt').hd_lz_on_death_effect;
  let fired=0;
  const game=runner({effects:{hd_lz_on_death_effect:effect},triggers:{},values:{},primitives:{
    death_reason(){throw Error('on_death must not query the living character death record');},
    hd_lz_opposite_sides_trigger:(c,s)=>!!s.killer&&s.killer!==c,
  },onEffect(n){if(n.key==='hd_lz_fire_pair_effect'){fired++;return true;}return false;}});
  for(const reason of ['death_execution','death_execution_blood_eagle','death_execution_blot',
    'death_hostage_execution','death_murder','death_murder_known','death_murder_feast']) {
    fired=0; game.run('hd_lz_on_death_effect',{is_alive:true},{killer:{},death_reason:'flag:'+reason});
    assert.equal(fired,1,reason);
  }
  for(const scopes of [{killer:{}},{killer:{},death_reason:'flag:death_natural'},
    {death_reason:'flag:death_execution'}]) {
    fired=0; game.run('hd_lz_on_death_effect',{is_alive:true},scopes); assert.equal(fired,0);
  }
});

check('L18 all native character-level hooks survive, with only the celestial exam exclusion',()=>{
  const relative='common/on_action/character_levels.txt';
  const here=parse(read(relative)), original=parse(read(relative,native));
  const merit=one(one(here,'on_merit_level_gain'),'effect');
  let exclusions=0;
  function withoutExclusion(n){
    if(n.key==='NOT'&&n.children?.length===1&&n.children[0].key==='government_has_flag'&&
      n.children[0].value==='government_is_celestial'){exclusions++;return null;}
    return [n.key,n.op,n.value,n.children?.map(withoutExclusion).filter(x=>x!==null)];
  }
  assert.deepEqual(withoutExclusion(here),shape(original)); assert.equal(exclusions,1);
  assert(JSON.stringify(merit).includes('passed_provincial_exam'));
  assert(!fs.existsSync(path.join(mod,'common/on_action/WJ_character_levels_override.txt')));
});
check('L31 one optional BOM only at the file start',()=>{
  const s=read('common/on_action/WJ_ty_new_matters_ai_on_actions.txt');
  assert(!s.slice(1).includes('\uFEFF')); parse(s);
});
check('L14 the missing holding icon is the complete current native definition',()=>{
  const key='holding_district_icon';
  const here=defs('gfx/interface/illustrations/scripted_illustrations/WJ_121_native_illustrations.txt')[key];
  const original=defs('gfx/interface/illustrations/scripted_illustrations/ingame.txt',native)[key];
  assert(here);assert.deepEqual(shape(here),shape(original));
  const folder=one(here,'folder').value.replace(/^"|"$/g,'');
  for(const texture of here.children.filter(n=>n.key==='texture')) {
    const file=one(texture,'reference').value.replace(/^"|"$/g,'');
    assert(fs.existsSync(path.join(native,folder,file)),file);
  }
});
check('L15 affected camp events use a registered background, not a texture path',()=>{
  const registered=defs('common/event_backgrounds/01_event_backgrounds.txt');
  assert(registered.army_camp,'army_camp must be a registered event background');
  const affected=['zz_hd_c2_nvwei_events.txt','zz_hd_c2_xianling_events.txt','zz_hd_c2_xianzhen_events.txt','zz_hd_hanfl_regional_events.txt','zz_hd_yiguan_events.txt','zz_hd_yiguan_gentry_events.txt','zz_hd_yiguan_south_events.txt'];
  let fixed=0;
  for(const file of fs.readdirSync(path.join(mod,'events')).filter(f=>f.endsWith('.txt'))){
    const s=read('events/'+file);
    assert(!/reference\s*=\s*tgp_camp_asia\s*[}\r\n]/.test(s),file);
    assert(!/override_background\s*=\s*\{\s*reference\s*=\s*"gfx\/interface\/illustrations\/event_scenes\/tgp_camp_asia\.dds"/.test(s),file+': a texture path is not a registered background key');
    if(affected.includes(file))fixed += [...s.matchAll(/override_background\s*=\s*\{\s*reference\s*=\s*army_camp\s*\}/g)].length;
  }
  assert(fixed>=12);
  assert(read('common/event_backgrounds/01_event_backgrounds.txt').slice(registered.army_camp.start,registered.army_camp.end).includes('tgp_camp_asia.dds'));
});
check('L16 divider icon margins belong to the parent layout',()=>{
  const s=read('gui/shared/WJ_tingyi_attitude.gui');
  assert(!/divider_light\s*=\s*\{[^}]*\}[^\r\n]*\bmargin\s*=/.test(s));
  assert(/hbox\s*=\s*\{\s*layoutpolicy_horizontal\s*=\s*expanding\s+margin\s*=\s*\{\s*0\s+5\s*\}\s+divider_light/.test(s));
});
check('L24 trigger and target selection use the same native courtier pool',()=>{
  const f='events/activities/tour_activity/tour_phase_host_a_dinner.txt',key='host_dinner_events.3080';
  const here=defs(f)[key],original=defs(f,native)[key];
  for(const field of ['trigger','immediate'])assert.deepEqual(shape(one(here,field)),shape(one(original,field)));
});
check('L27 both alliance acceptance blocks match the current complete native rules',()=>{
  const here=defs('common/character_interactions/zzzz_WJ_district_acceptance_00_alliance.txt');
  const original=defs('common/character_interactions/00_alliance.txt',native);
  for(const key of ['negotiate_alliance_interaction','perk_alliance_interaction'])
    assert.deepEqual(shape(one(here[key],'ai_accept')),shape(one(original[key],'ai_accept')));
});
check('L25 special landmark uses defined current building AI preferences',()=>{
  const a=one(defs('common/buildings/dm_preserved_buildings.txt').BASHIQI_01,'ai_value');
  assert(!JSON.stringify(a).includes('ai_tier_1_'));
  assert.equal(one(one(a,'ai_special_district_modifier'),'LEVEL').value,'1');
  const current=defs('common/scripted_modifiers/00_building_modifiers.txt',native);
  for(const key of ['ai_special_district_modifier','ai_economical_building_preference_modifier','ai_pious_building_preference_modifier']) {
    assert(current[key]);one(a,key);
  }
});
console.log('Native references and production branches checked. Game loading, UI and long-run AI remain NOT_RUN.');
