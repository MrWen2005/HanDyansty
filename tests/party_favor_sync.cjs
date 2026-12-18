'use strict';
// 王朝兴衰：五个身份组的时代数值效果，与「青睐」复制给君主的 hd_party_favor_<组>_<时代>_modifier 逐条一致。
// 生成器 docs/tools/gen_party_effects.py 已停用，两处靠手工同步，这里做离线核对。只读源码，不代表引擎内实际生效。
const assert=require('node:assert/strict');
const {read,parse,one}=require('./helpers/ck3_effect_harness');
const GROUPS={undecided_movement:'huanguan',pro_hegemon_movement:'waiqi',expansion_movement:'wuxun',conservative_movement:'shizu',advancement_movement:'hanmen'};
const ERAS=['stability_expansion','stability_advancement','instability_conquest','instability','chaos','hd_recovery','hd_collapse','hd_standoff'];
const PREFIX='situation_dynastic_cycle_phase_';
const numeric=block=>block?block.children.filter(n=>n.value!==undefined).map(n=>[n.key,Number(n.value)]):[];
const child=(node,key)=>node.children.find(n=>n.key===key);
const phases=one(one(parse(read('common/situation/situations/z_kuzhu_modified_dynastic_cycle.txt')),'dynastic_cycle'),'phases').children;
const favor=Object.fromEntries(parse(read('common/modifiers/hd_party_modifiers.txt')).children
 .filter(n=>n.key.startsWith('hd_party_favor_')).map(n=>[n.key,n]));
const sorted=list=>list.map(([k,v])=>k+'='+v).sort();
let cells=0,lines=0;
for(const era of ERAS){
 const phase=phases.find(n=>n.key===PREFIX+era);
 assert(phase,'missing phase '+era);
 const set=one(one(phase,'modifier_sets'),'dynastic_cycle_character_effects');
 for(const group of set.children){
  // 同一组内（人物 + 县）不得重复同一修正键：重复时引擎各算一次，面板上也会出现两行
  const all=[...numeric(child(group,'character_modifier')),...numeric(child(group,'county_modifier'))];
  const keys=all.map(([k])=>k);
  assert.equal(new Set(keys).size,keys.length,era+' '+group.key+' has a repeated modifier key');
  for(const [key,value] of all)assert(Number.isFinite(value),era+' '+group.key+' '+key+' is not numeric');
  if(!Object.hasOwn(GROUPS,group.key))continue;
  const name='hd_party_favor_'+GROUPS[group.key]+'_'+era+'_modifier';
  assert(favor[name],'missing '+name);
  const strip=list=>list.filter(([k])=>k!=='ai_war_chance'&&k!=='icon');	// A1 的战争倾向不随青睐复制
  assert.deepEqual(sorted(strip(numeric(favor[name]))),sorted(strip(all)),name+' differs from '+era+' '+group.key);
  cells++;lines+=strip(all).length;
 }
 for(const key of Object.keys(GROUPS))assert(child(set,key),era+' lacks '+key);
 // 世族的庄园营建是加成：建造时间类修正负值才是加快
 for(const [key,value] of numeric(child(child(set,'conservative_movement'),'character_modifier')))
  if(key==='domicile_build_speed')assert(value<0,era+' conservative domicile_build_speed must be negative to be a bonus');
}
assert.equal(cells,40);
assert.equal(Object.keys(favor).length,40,'no stray favour copies');
console.log('PASS '+cells+' identity/era cells ('+lines+' numeric lines) match their favour copies; no repeated keys in any participant group. Engine tooltips and in-game values NOT_RUN.');
