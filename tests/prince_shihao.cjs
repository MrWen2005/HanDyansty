'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const {read, parse, byName, one, runner} = require('./helpers/ck3_effect_harness');
const defs = file => byName(parse(read(file)));
const effects = {
  ...defs('common/scripted_effects/WJ_name_memorial_storage.txt'),
  ...defs('common/scripted_effects/WJ_tianjia_royal_effects.txt'),
  ...defs('common/scripted_effects/WJ_peerage_shihao_effects.txt'),
};
const triggers = {
  ...defs('common/scripted_triggers/WJ_tianjia_royal_triggers.txt'),
  ...defs('common/scripted_triggers/WJ_peerage_shihao_triggers.txt'),
};
const events = {...defs('events/WJ_prince_posthumous_events.txt'), ...defs('events/WJ_peerage_shihao_events.txt')};
const actions = defs('common/on_action/WJ_tianjia_royal_on_actions.txt');
const preDeath = one(defs('common/on_action/death.txt').on_death,'effect').children;
const death = preDeath.find(n=>n.key==='if' && n.children.some(c=>c.key==='WJ_prince_prepare_shihao'));
assert(death && preDeath.indexOf(death)>preDeath.findIndex(n=>n.key==='WJ_peer_before_death') &&
  preDeath.indexOf(death)<preDeath.findIndex(n=>n.key==='play_music_cue'),'freeze before native cleanup, after the other death snapshots');
assert(!actions.on_death,'one death capture only');
const pin = defs('common/on_action/WJ_name_memorial_on_actions.txt').WJ_memorial_pin_dead_label;
const names = defs('common/customizable_localization/WJ_peerage_shihao_names.txt');
let engine, queued = [], pendingDeaths = [], lastLog;
function finishNativeDeaths(){for(const c of pendingDeaths)c.is_alive=false;pendingDeaths=[];}
engine = runner({effects, triggers, values:{}, primitives:{
  WJ_inner_emperor_trigger: (c,s,n) => !!c.emperor === (n.value === 'yes'),
  has_trait: (c,s,n) => (c.traits || []).includes(n.value),
  has_nickname: (c,s,n) => c.nickname===n.value,
  has_dead_character_variable: (c,s,n) => Object.hasOwn(c.dead || {},n.value),
}, onEffect(n,c,s) {
  if (['WJ_name_before_death','WJ_royal_remove_east_palace_effect'].includes(n.key)) return true;
  if (n.key === 'create_character') {
    s[one(n,'save_scope_as').value] = {vars:{}, is_alive:true};
    return true;
  }
  // These are native engine boundaries. Production owns the captured subject, words,
  // receiver, confirmation order and persistent references.
  if (n.key === 'change_first_name') {
    if(n.value==='WJ_prince_rank_input'){
      assert.equal(s.wj_prince_patron,s.Taizi.vars.WJ_royal_patron);
      c.firstName=s.Taizi.style.slice(1);
    } else c.firstName = n.value === 'WJ_prince_style_input' ? s.Taizi.style : s.wj_prince_text_author.text;
    assert(c.firstName);
    return true;
  }
  if (n.key === 'death') { pendingDeaths.push(c); return true; }
  if (n.key === 'make_unprunable') { assert.equal(c.is_alive,false); c.persistent = true; return true; }
  if (n.key === 'set_dead_character_variable') {
    assert.equal(c.is_alive,false);
    const key = one(n,'name').value;
    const value = engine.resolve(one(n,'value').value,c,s);
    (c.dead ||= {})[key] = value;
    c['dead_var:'+key] = value;
    return true;
  }
  if (n.key === 'remove_trait') { c.traits = c.traits.filter(t => t !== n.value); return true; }
  if (n.key === 'add_trait') {
    if(n.value==='WJ_prince_memorial_trait')assert.equal(c.is_alive,false);
    if(!c.traits.includes(n.value))c.traits.push(n.value);return true;
  }
  if (n.key === 'remove_localized_text') { delete c.text; return true; }
  if (n.key === 'give_nickname') {
    c.nickname=n.value;
    if(n.value==='WJ_realm_frozen_name') {
      assert.equal(c.vars.wj_realm_source_is_fief,0);
      c.country=c.vars.wj_realm_source_title.name;
    }
    return true;
  }
  if (n.key === 'trigger_event') {
    queued.push({id:n.value || n.children?.find(n=>n.key==='id')?.value,
      onAction:n.children?.find(n=>n.key==='on_action')?.value,
      actor:c, scopes:{...s, root:c}, days:n.children?.find(n => n.key === 'days')?.value});
    return true;
  }
  if (n.key === 'debug_log') {lastLog=n.value.replaceAll('"','');return true;}
  return false;
}});
function make(tier, adult, style='皇太子') {
  const house = {}, realm = {tier,name:tier===6?'汉':'晋'};
  const crown = {emperor:true,is_alive:true,is_ai:false,vars:{},titles:[realm],primary_title:realm,house};
  realm.holder = crown;
  const prince = {is_alive:true,is_adult:adult,is_ai:false,age:adult?30:10,style,house,top_liege:crown,
    martial:8,stewardship:8,learning:8,diplomacy:8,traits:[tier === 6?'SanGong_Taizi':'WJ_independent_crown_heir'],
    vars:{WJ_royal_patron:crown},dead:{wj_peer_shihao:18}};
  crown.vars.WJ_royal_heir = prince;
  return {crown,prince,realm,scopes:{root:prince}};
}
function open(f, expectPetition=true) {
  queued = [];pendingDeaths=[];
  const hadPatron=f.prince.vars.WJ_royal_patron===f.crown;
  assert(engine.check(one(death,'limit').children,f.prince,f.scopes));
  engine.execute([death],f.prince,f.scopes);
  assert.equal(f.prince.vars.WJ_royal_patron,undefined);
  assert.equal(f.crown.vars.WJ_royal_heir,hadPatron?undefined:f.prince,
    'without a patron reference, do not mutate a guessed emperor');
  assert.deepEqual(f.prince.traits,[]);
  const deliveries = queued.filter(q=>q.onAction==='WJ_royal_store_dead_crown_prince');
  assert.equal(deliveries.length,hadPatron?2:1);
  const backup=deliveries.find(q=>q.actor===f.prince);
  const patron=deliveries.find(q=>q.actor===f.crown);
  assert(backup && (!hadPatron || patron));
  assert(deliveries.every(q=>q.days==='1' && q.scopes.Taizi===f.prince));
  assert.equal(f.prince.dead.wj_prince_style_label,undefined,'no dead data is written in on_death');
  const store=actions[backup.onAction];
  const deliver=q=>engine.execute(one(store,'effect').children,q.actor,q.scopes);
  const initial=queued.length;
  deliveries.forEach(deliver);
  assert.equal(queued.length,initial,'the death tick is still alive');
  assert.deepEqual(f.prince.traits,[]);
  f.prince.is_alive=false;
  if(!f.pending)finishNativeDeaths();
  if(f.lostLabel)for(const q of deliveries)delete q.scopes.wj_prince_style_label;
  f.afterNativeDeath?.();
  const relay=f.skipPatron || !patron?backup:patron;
  const before=queued.length;
  deliver(relay);
  assert(f.prince.traits.includes('WJ_prince_memorial_trait'));
  if(!f.lostLabel) {
    const record=f.prince.dead.wj_prince_style_label;
    assert.equal(record.firstName,hadPatron?f.prince.style.slice(1):f.prince.style);
    assert.equal(record.country,hadPatron?(f.realm.tier===6?'汉':'晋'):undefined);
  }
  const first=queued.length;
  deliveries.forEach(deliver);
  assert.equal(queued.length,first,'neither the second delivery nor a replay may open a second case');
  const petitions=queued.slice(before).filter(q=>q.id);
  if(!expectPetition){assert.equal(petitions.length,0);return relay;}
  assert.equal(petitions.length,1);
  assert.equal(petitions[0].id,f.prince.is_adult?'ZongWang_ShiHao.020':'ZongWang_ShiHao.021');
  const petition=queued.at(-1);
  assert.equal(petition.actor,f.crown);assert.equal(petition.days,undefined,'there is only one day of total delay');
  assert(engine.check(one(events[petition.id],'trigger').children,petition.actor,petition.scopes));
  engine.execute(one(events[petition.id],'immediate').children,petition.actor,petition.scopes);
  assert.equal(queued.at(-1).id,'WJ_peer.104');
  f.context = queued.at(-1);
  return f.context;
}
function select(event,key,context) {
  // A later player choice occurs after the engine commits queued character deaths.
  finishNativeDeaths();
  const option = events[event].children.filter(n => n.key === 'option').find(n => one(n,'name').value === key);
  assert(option,event+' '+key);
  const gate = option.children.find(n => n.key === 'trigger');
  if (gate) assert(engine.check(gate.children,context.actor,context.scopes));
  engine.execute(option.children.filter(n => !['name','trigger','ai_chance','is_cancel_option'].includes(n.key)),context.actor,context.scopes);
}
function chosenKey(name,c,s) {
  for (const item of names[name].children.filter(n => n.key === 'text')) {
    // Native _custom_loc.info evaluates setup_scope before the text trigger.
    const setup = item.children.find(n => n.key === 'setup_scope');
    if (setup) engine.execute(setup.children,c,s);
    const gate = item.children.find(n => n.key === 'trigger');
    if (!gate || engine.check(gate.children,c,s)) return one(item,'localization_key').value;
  }
  assert.fail(name);
}
for(const tier of [5,6]) for(const cause of ['NOT_EMPEROR','LOST_THRONE','DIFFERENT_HOUSE','NO_PATRON']) {
  const f=make(tier,true,'皇太侄');
  if(cause==='NOT_EMPEROR')f.crown.emperor=false;
  if(cause==='LOST_THRONE')f.afterNativeDeath=()=>{f.realm.holder={};};
  if(cause==='DIFFERENT_HOUSE')f.prince.house={};
  if(cause==='NO_PATRON')delete f.prince.vars.WJ_royal_patron;
  open(f,false);
  assert.equal(lastLog,'WJ_PRINCE_MEMORIAL '+cause);
  assert.equal(f.prince.dead.wj_prince_style_label.firstName,cause==='NO_PATRON'?'皇太侄':'太侄');
  assert.equal(f.prince.dead.wj_peer_shihao,18,'the existing peerage record is not overwritten');
}
const ordinary=make(6,true);ordinary.prince.traits=[];
engine.execute([death],ordinary.prince,ordinary.scopes);
assert(!ordinary.prince.traits.length && ordinary.prince.vars.WJ_royal_patron===ordinary.crown);
const fallback=make(6,true);fallback.skipPatron=true;open(fallback);
const pending=make(6,false);pending.pending=true;open(pending);
const pendingLabel=pending.prince.dead.wj_prince_style_label;
const pinTimer=queued.find(q=>q.onAction==='WJ_memorial_pin_dead_label' && q.actor===pendingLabel);
assert(pinTimer && pinTimer.days==='1' && !pendingLabel.persistent);
engine.execute(one(pin,'effect').children,pendingLabel,pinTimer.scopes);
assert(!pendingLabel.persistent);
finishNativeDeaths();
engine.execute(one(pin,'effect').children,pendingLabel,pinTimer.scopes);
assert(pendingLabel.persistent);
const missing=make(6,true);missing.lostLabel=true;const recovered=open(missing);
assert.equal(chosenKey('WJ_ShihaoRank',missing.prince,{}),'WJ_qin_heir_generic');
engine.run('WJ_peer_settle_shihao',missing.crown,recovered.scopes,{CODE:2});
assert.equal(missing.prince.dead.wj_prince_shihao,2);
assert(engine.check(one(events['WJ_peer.109'],'trigger').children,missing.crown,recovered.scopes));
const alsoPeer=make(6,true,'皇太孙');
alsoPeer.afterNativeDeath=()=>{
  // The independent peerage memorial callback can finish before the prince callback.
  alsoPeer.prince.traits.push('WJ_peer_memorial_trait');alsoPeer.prince.dead.wj_peer_rank=3;
};
open(alsoPeer);
assert(alsoPeer.prince.traits.includes('WJ_peer_memorial_trait'));
assert(alsoPeer.prince.traits.includes('WJ_prince_memorial_trait'));
assert.equal(alsoPeer.prince.dead.wj_peer_rank,3);
const memorial=defs('common/traits/WJ_peerage_memorial_traits.txt').WJ_prince_memorial_trait;
assert.deepEqual(memorial.children.map(n=>n.key).sort(),['category','desc','flag','icon','name','random_creation','shown_in_ruler_designer'].sort(),
  'the memorial has no living-heir flags, bonuses or succession score');
assert(read('localization/simp_chinese/mechanisms/WJ_royal_extra_l_simp_chinese.yml').includes("WJ_prince_style_input:0 \"[SCOPE.sC('Taizi').Custom('WJ_CrownHeirStyle')]\""));
assert.equal(one(memorial,'flag').value,'WJ_trait_use_context_name');
for(const [trait,fallback] of [[memorial,'WJ_qin_heir_generic'],
  [defs('common/traits/WJ_peerage_memorial_traits.txt').WJ_peer_memorial_trait,'WJ_peerage_trait']]) {
  const title=one(one(trait,'name'),'first_valid'), specific=one(title,'triggered_desc');
  assert.equal(one(one(specific,'trigger'),'exists').value,'this','no name lookup without a character');
  assert.equal(one(specific,'desc').value,trait.key+'_name');
  assert.equal(one(title,'desc').value,fallback);
}
assert(read('gui/shared/00_WJ_military_trait_tooltip.gui').includes("Trait.HasFlag( 'WJ_trait_use_context_name' )"));
const loc=Object.fromEntries(['royal_extra','peerage_shihao','realm_memorial'].flatMap(k=>
  [...read('localization/simp_chinese/mechanisms/WJ_'+k+'_l_simp_chinese.yml').matchAll(/^\s+(\w+):\d*\s+"(.*)"$/gm)].map(m=>[m[1],m[2]])));
assert(loc.WJ_prince_rank_input.includes("Custom2('WJ_HeirKinshipSuffix', SCOPE.sC('wj_prince_patron'))"));
assert(loc.WJ_realm_source_independent.includes('GetBaseNameNoTierNoTooltip'));
assert(loc.WJ_peer_memorial_parts_name.includes("Custom('WJ_LastPeerRank')"));
function renderName(c,field='WJ_ShihaoName') {
  const scopes={root:c};
  const key=chosenKey(field,c,scopes);
  return loc[key].replace(/\$(\w+)\$/g,(_,key)=>loc[key]).replace(/\[ROOT.Char.Custom\('(\w+)'\)\]/g,(_,sub)=>renderName(c,sub))
    .replace(/\[SCOPE.sC\('(\w+)'\).Get(FirstName|Nickname)NoTooltip\]/g,(_,scope,part)=>
      scopes[scope][part==='FirstName'?'firstName':'country']);
}
function preview(f,word,template=loc.WJ_peer_shihao_confirm_preview) {
  return template.replace(/\[SCOPE.sC\('wj_peer_deceased'\).Custom\('(WJ_ShihaoPlace|WJ_ShihaoRank)'\)\]/g,(_,k)=>renderName(f.prince,k))
    .replace("[ROOT.Char.Custom('WJ_peer_proposed_shihao')]",word);
}
const sample=make(6,false);
sample.afterNativeDeath=()=>{sample.realm.name='魏';};
const case1=open(sample);
assert.equal(renderName(sample.prince),'皇太子');
select('WJ_peer.104','WJ_prince_shihao_custom_option',case1);
sample.crown.text='怀';
select('ZongWang_ShiHao.022','WJ_prince_shihao_custom_propose',queued.at(-1));
const draft=queued.at(-1);
assert.equal(preview(sample,draft.scopes.wj_prince_custom_label.firstName),'身后称号改记为：汉孝怀太子。');
select('WJ_peer.108','WJ_peer_shihao_confirm',draft);
assert.equal(renderName(sample.prince),'汉孝怀太子');
const brother=make(6,true,'皇太弟'), petition=open(brother);
engine.run('WJ_peer_settle_shihao',brother.crown,petition.scopes,{CODE:1});
assert.equal(renderName(brother.prince),'汉孝文太弟');
// Ordinary peers have no frozen crown-heir labels, including when outer event
// scopes still contain a previous heir. Setup must not dereference an absent value.
for (const [name,label,fallback] of [
  ['WJ_ShihaoRank','wj_prince_style_label','WJ_peer_shihao_rank'],
  ['WJ_PrinceShihaoText','wj_prince_custom_label','WJ_prince_preset_word'],
]) {
  const entry = names[name].children.find(n => n.key === 'text');
  assert.equal(one(one(entry,'setup_scope'),'dead_var:'+label).op,'?=');
  for (const scopes of [{}, {[label]:{firstName:'stale'}}]) {
    assert.equal(chosenKey(name,{dead:{}},scopes),fallback);
  }
  const saved = {firstName:'皇太女'};
  assert.notEqual(chosenKey(name,{['dead_var:'+label]:saved,dead:{[label]:saved}},{}),fallback);
}
const wordChoices = [105,106,107].flatMap(page => events['WJ_peer.'+page].children
  .filter(n => n.key === 'option' && n.children.some(c => c.key === 'WJ_peer_nominate_shihao')));
assert.equal(wordChoices.length,34);
for (const tier of [5,6]) for (const adult of [false,true]) for (const option of wordChoices) {
  const f = make(tier,adult), context = open(f);
  const code = Number(one(one(option,'WJ_peer_nominate_shihao'),'CODE').value);
  engine.execute(option.children.filter(n => !['name','trigger','ai_chance'].includes(n.key)),context.actor,context.scopes);
  const confirmation = queued.at(-1);
  assert.equal(confirmation.id,'WJ_peer.108');
  const proposed = chosenKey('WJ_peer_proposed_shihao',f.crown,confirmation.scopes);
  assert.equal(one(option,'name').value.replace('_choose_','_'),proposed,'the button and awarded word use the same key');
  assert.equal(f.prince.dead.wj_prince_shihao,undefined);
  select('WJ_peer.108','WJ_peer_shihao_confirm',confirmation);
  assert.equal(f.prince.dead.wj_prince_shihao,code);
  assert.equal(f.prince.dead.wj_prince_shihao_done,1);
  assert.equal(f.prince.dead.wj_peer_shihao,18,'a separate peerage case keeps its own value');
  assert.equal(chosenKey('WJ_prince_memorial_shihao',f.prince,confirmation.scopes),proposed);
  assert.equal(renderName(f.prince),f.realm.name+'孝'+loc[proposed]+'太子');
  assert.equal(preview(f,loc[proposed]),'身后称号改记为：'+renderName(f.prince)+'。');
  assert.equal(preview(f,loc[proposed],loc['WJ_peer_shihao_preview_'+code]),'拟定身后称号：'+renderName(f.prince)+'。');
  assert.equal(f.prince.nickname,'WJ_prince_shihao');
  assert.equal(f.crown.dead,undefined);
  const count = queued.length;
  engine.run('WJ_peer_settle_shihao',f.crown,confirmation.scopes,{CODE:1});
  assert.equal(queued.length,count,'a closed case cannot settle twice');
  assert(!engine.check(one(events['ZongWang_ShiHao.020'],'trigger').children,f.crown,confirmation.scopes));
}
for (const style of ['皇太子','皇太女','皇太孙','皇太侄','皇太弟','皇太妹','皇太叔','皇太姑','皇太爷','皇太奶']) {
  const granted=make(6,true,style), caseScope=open(granted);
  granted.realm.name='魏';
  engine.run('WJ_peer_settle_shihao',granted.crown,caseScope.scopes,{CODE:1});
  assert.equal(renderName(granted.prince),'汉孝文'+style.slice(1));
  const f = make(6,true,style), context = open(f);
  f.prince.style = 'changed after death';
  engine.run('WJ_peer_settle_shihao',f.crown,context.scopes,{CODE:0});
  assert.equal(renderName(f.prince),style,'declining a word keeps the original style');
  assert.equal(f.prince.dead.wj_prince_shihao,undefined);
}
const custom = make(5,true,'皇太女'), home = open(custom);
select('WJ_peer.104','WJ_prince_shihao_custom_option',home);
const input = queued.at(-1);
assert.equal(input.id,'ZongWang_ShiHao.022');
custom.crown.text = '文贞';
select(input.id,'WJ_prince_shihao_custom_propose',input);
const confirmation = queued.at(-1);
assert.equal(confirmation.id,'WJ_peer.108');
assert.equal(confirmation.scopes.wj_prince_custom_label.firstName,'文贞');
assert.equal(custom.crown.text,undefined);
assert.equal(custom.prince.dead.wj_prince_shihao,undefined);
select('WJ_peer.108','WJ_peer_shihao_confirm',confirmation);
assert.equal(custom.prince.dead.wj_prince_custom_label.firstName,'文贞');
assert.equal(custom.prince.dead.wj_prince_custom_label.persistent,true);
assert.equal(renderName(custom.prince),'晋孝文贞太女');
const returning = make(6,false), context = open(returning);
select('WJ_peer.104','WJ_prince_shihao_custom_option',context);
const abandonedInput = queued.at(-1);
select(abandonedInput.id,'WJ_peer_shihao_back',abandonedInput);
assert.equal(queued.at(-1).id,'WJ_peer.104');
assert.equal(returning.prince.dead.wj_prince_shihao_done,undefined);
engine.run('WJ_peer_nominate_shihao',returning.crown,context.scopes,{CODE:20});
select('WJ_peer.108','WJ_peer_shihao_back',queued.at(-1));
assert.equal(returning.prince.dead.wj_prince_shihao_done,undefined);
returning.realm.holder = {};
engine.run('WJ_peer_settle_shihao',returning.crown,context.scopes,{CODE:20});
assert.equal(returning.prince.dead.wj_prince_shihao_done,undefined,'a lost throne cannot confirm the case');
for (const f of [make(6,true),make(5,false)]) {
  const context = open(f);
  f.crown.emperor = false;
  engine.run('WJ_peer_settle_shihao',f.crown,context.scopes,{CODE:20});
  assert.equal(f.prince.dead.wj_prince_shihao_done,undefined);
}
for (const id of ['ZongWang_ShiHao.020','ZongWang_ShiHao.021']) {
  assert(!events[id].children.some(n => n.key === 'option'),'legacy pages forward into the shared word pool');
}
const inputWidget = one(events['ZongWang_ShiHao.022'],'widget');
assert(!one(one(inputWidget,'controller'),'data').children.some(n => n.key === 'default'));
assert.equal(one(events['ZongWang_ShiHao.022'].children.find(n => n.key === 'option' &&
  one(n,'name').value === 'WJ_peer_shihao_back'),'is_cancel_option').value,'yes');
console.log('PASS imperial and independent crown heirs, 34 shared words, preview/final agreement, ten frozen styles, custom confirmation, decline/back, lost authority and once-only settlement. Native text input and event rendering need game verification.');

