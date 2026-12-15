'use strict';
// Production-script checks. War registration timing is an explicit fixture, not engine proof.
const assert = require('node:assert/strict');
const {parse, read, byName, one, runner} = require('./helpers/ck3_effect_harness');
const defs = f => byName(parse(read(f)));
const effects = defs('common/scripted_effects/zzzzzzzzzzz_hds_sun_rework_effects.txt');
let starts, candidateCalls, invalidatedAfterPick;
const game = runner({effects, triggers:{}, values:{}, primitives:{
  hds_can_campaign_trigger: c => !c.wuWar,
  hds_candidate_enemy_trigger: (c,s) => {
    candidateCalls++;
    return c.is_alive && !c.atWar && c !== s.hds_campaign_actor;
  },
  can_declare_war: c => c.canDeclare,
  any_character_war: c => !!c.wuWar,
  any_de_jure_county: () => true,
}, onEffect(n,c,s,p) {
  if(n.key==='random_de_jure_county') {
    const t=c.counties.find(t=>game.check(one(n,'limit').children,t,s,p));
    if(t) {
      game.execute(n.children.filter(x=>x.key!=='limit'),t,s,p);
      if(invalidatedAfterPick)t.holder.top_liege.atWar=true;
    }
    return true;
  }
  if(n.key==='start_war') { starts.push({actor:c,target:game.resolve(one(n,'target').value,c,s)}); return true; }
  if(n.key==='hds_diag_bump_effect'||n.key==='set_global_variable')return true;
  if(n.key==='add_character_flag')return true;
  return false;
}});
function attempt({landed=true,failures=0,canDeclare=true,alreadyAtWar=false,wuWar=false,changeAfterPick=false}={}) {
  const enemy={is_alive:true,atWar:alreadyAtWar,titles:[]}; enemy.top_liege=enemy;
  const actor={is_alive:true,is_adult:true,is_imprisoned:false,is_landed:landed,
    vars:{hds_dy_fail_count:failures},flags:[],canDeclare,wuWar};
  const duchy={holder:enemy,counties:[{holder:enemy}]};
  actor['title:d_danyang']=duchy;
  starts=[]; candidateCalls=0; invalidatedAfterPick=changeAfterPick;
  game.run('hds_sun_danyang_war_effect',actor,{'title:d_danyang':duchy,'title:h_china':{},root:actor});
  assert(starts.length<=1,'one invocation cannot attempt legal and forced declarations');
  return {count:starts.length,actor,enemy};
}
assert.equal(attempt({failures:3}).count,1,'three prior failures retain the forced route');
assert.equal(attempt().count,1,'ordinary legal declaration');
assert.equal(attempt({landed:false,canDeclare:false}).count,1,'landless historical invasion remains forced');
assert.equal(attempt({canDeclare:false}).count,0,'ordinary failure waits for a later pulse');
assert.equal(attempt({alreadyAtWar:true}).count,0);
assert.equal(attempt({wuWar:true}).count,0);
assert.equal(attempt({changeAfterPick:true}).count,0,'recheck the selected actor at the actual declaration');
console.log('PASS L08: at most one declaration per invocation, both historical routes, failure and stale-target cases.');
const interaction=defs('common/character_interactions/00_vassal_interactions.txt').create_claimant_faction_against_interaction;
assert(!interaction.children.some(n=>n.key==='can_be_picked_title'),'native special interaction owns title selection');
assert(one(interaction,'can_be_picked')&&one(interaction,'can_send'),'candidate and final validation retained');
console.log('PASS L17: native title selection restored without removing candidate or send qualification.');
const native='E:/SteamLibrary/steamapps/common/Crusader Kings III/game/';
const courtFile='events/court_events/01_ep3_court_events_3.txt';
const court=byName(parse(read(courtFile)||read(native+courtFile)))['court_events.3020'];
const originalCourtTree=parse(read(native+courtFile));
const originalCourt=byName(originalCourtTree)['court_events.3020'];
const courtCheck=runner({triggers:{},effects:{},values:{},primitives:{amenity_level:()=>true,any_courtier_or_guest:()=>true}});
assert(!courtCheck.check(one(court,'trigger').children,{},{}),'lodging event needs a real capital');
assert(courtCheck.check(one(court,'trigger').children,{capital_province:{},capital_county:{}},{}));
console.log('PASS L20: the lodging event excludes characters without a real capital.');
const travel=defs('events/travel_events/travel_start_events.txt')['travel_start_event.1110'];
const travelCheck=runner({effects:{},triggers:{},values:{},primitives:{
  has_an_active_mandala_contract_trigger:()=>true,
  any_character_active_contract:(c,s,n)=>c.contracts.some(t=>travelCheck.check(n.children,t,s)),
  is_a_mandala_contract_trigger:t=>t.mandala,
}});
const voyager={is_available_travelling:true,is_ruler:true,capital_county:{},
  current_travel_plan:{next_destination_province:{county:{}}},contracts:[{mandala:true}]};
const originalTravel=byName(parse(read(native+'events/travel_events/travel_start_events.txt')))['travel_start_event.1110'];
assert(travelCheck.check(one(originalTravel,'trigger').children,voyager,{root:voyager}),'original trigger admits a contract without a location');
assert(!travelCheck.check(one(travel,'trigger').children,voyager,{root:voyager}),'a task without a location cannot supply travel scopes');
voyager.contracts.push({mandala:true,task_contract_location:{}});
assert(travelCheck.check(one(travel,'trigger').children,voyager,{root:voyager}));
const pickContract=one(one(travel,'immediate'),'random_character_active_contract');
assert(!travelCheck.check(one(pickContract,'limit').children,voyager.contracts[0],{}));
assert(travelCheck.check(one(pickContract,'limit').children,voyager.contracts[1],{}));
console.log('PASS L22: travel trigger and selection use a live, located contract from the same pool.');
const titleGui=read('gui/window_title.gui');
assert(/vbox = \{\s*name = "WJ_faith_gate_player_checks"\s*visible = "\[GetPlayer.IsValid\]"/.test(titleGui),
  'faith checks need the native valid-player parent visibility pattern');
function faithRows(source,tabs) {
  const prefix='\t'.repeat(tabs);
  const first=source.indexOf("GetScriptedGui( 'empire_faith_gate_organized_faith_check' )");
  const last=source.indexOf("GetScriptedGui( 'empire_faith_gate_vassals_check' )");
  const start=source.lastIndexOf('\n'+prefix+'hbox = {',first)+1;
  const end=source.indexOf('\n'+prefix+'}',last)+prefix.length+2;
  assert(start>0&&end>start);
  return parse(source.slice(start,end));
}
const shape=n=>[n.key,n.op,n.value,n.children?.map(shape)];
const courtTree=parse(read(courtFile));
assert.deepEqual(courtTree.children.map(n=>shape(n.key==='court_events.3020'?originalCourt:n)),
  originalCourtTree.children.map(shape),'same-path compatibility retains every other native event');
function courtShape(n,parent='') {
  if(parent==='trigger'&&n.key==='exists'&&['capital_province','capital_county'].includes(n.value))return null;
  return [n.key,['capital_province','capital_county'].includes(n.key)&&n.op==='?='?'=':n.op,n.value,
    n.children?.map(c=>courtShape(c,n.key)).filter(c=>c!==null)];
}
assert.deepEqual(courtShape(court),shape(originalCourt),'only capital availability and optional capital traversals change');
assert.deepEqual(shape(faithRows(titleGui,7)),shape(faithRows(read(native+'gui/window_title.gui'),6)),
  'all three native religious requirements and player-root calls survive unchanged');
console.log('PASS L21: native valid-player parent pattern and unchanged check bodies. Observer rendering NOT_RUN.');
const retirement=defs('common/laws/04_republic_laws.txt').republic_end_term_law_3;
const nativeRetirement=byName(parse(read(native+'common/laws/04_republic_laws.txt'))).republic_end_term_law_3;
const retirementGuard=one(one(retirement,'on_pass'),'if');
assert.deepEqual(retirementGuard.children.filter(n=>n.key!=='limit').map(shape),one(nativeRetirement,'on_pass').children.map(shape),
  'retirement keeps every native effect inside the execution guard');
let ended,consumed;
const retirementCheck=runner({effects:{},triggers:{},values:{},primitives:{
  gdp_is_assembly_head_trigger:c=>c.assemblyHead,
  has_realm_law_flag:c=>c.usesTerms,
},onEffect(n){
  if(n.key==='end_elective_term'){ended++;return true;}
  if(n.key==='gdp_consume_republic_assembly_preparation_effect'||n.key==='gdp_spend_pledged_law_approvers_effect'){consumed++;return true;}
  return n.key==='add_character_flag';
}});
function retire(c){ended=0;consumed=0;retirementCheck.execute(one(retirement,'on_pass').children,c,{});return [ended,consumed];}
assert.deepEqual(retire({assemblyHead:false,usesTerms:true}),[0,0],'a former assembly head cannot end a term after the vote');
assert.deepEqual(retire({assemblyHead:true,usesTerms:false}),[0,0],'a changed succession system has no elective term to end');
assert.deepEqual(retire({assemblyHead:true,usesTerms:true}),[1,2],'valid native retirement and original support cleanup remain');
console.log('PASS L23: execution rechecks native head and succession-term flags; actual engine term existence NOT_SIMULATED.');
