// Run from Beta: node tests/merchant_compatibility.cjs
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {parse} = require('./helpers/ck3_source_parser');
const {runner} = require('./helpers/ck3_effect_harness');
const native = process.env.CK3_GAME_DIR || 'E:/SteamLibrary/steamapps/common/Crusader Kings III/game';
const files = [
 'common/scripted_triggers/gdp_merchant_triggers.txt',
 'common/task_contracts/gdp_merchant_trade_opportunity.txt',
 'common/scripted_effects/gdp_merchant_trade_opportunity_scripted_effects.txt',
 'common/on_action/trade_on_actions.txt',
];
const read = f => fs.readFileSync(f, 'utf8');
const walk = n => [n, ...(n.children || []).flatMap(walk)];
const iterations = tree => walk(tree).filter(n => ['any_character_task_contract','every_character_task_contract'].includes(n.key));
const guard = n => n.key === 'exists' && n.value === 'this';
const canonical = n => JSON.stringify(n, (k,v) => ['start','end','openEnd','closeStart'].includes(k) ? undefined : v);
const evaluator = runner({effects:{}, values:{}, triggers:{}, primitives:{
 has_task_contract_type: (c,s,n) => { assert(c, 'read type from a vanished contract'); return c.type === n.value; },
 has_task_contract_group: (c,s,n) => { assert(c, 'read group from a vanished contract'); return c.group === n.value; },
}});
let filters = 0;
for (const file of files) {
 // Reading native first also gives a meaningful pre-fix failure for the old predicates.
 const source = fs.existsSync(file) ? read(file) : read(path.join(native,file));
 const tree = parse(source), original = parse(read(path.join(native,file)));
 const edited = structuredClone(tree);
 for (const loop of iterations(edited)) {
  const filter = loop.key.startsWith('any_') ? loop : loop.children.find(n => n.key === 'limit');
  assert(filter && guard(filter.children[0]), file + ': contract existence must precede every property read');
  assert.equal(evaluator.check(filter.children, null), false, file + ': vanished reference must not match');
  filter.children.shift();
  if (filter !== loop && filter.children.length === 0) loop.children.splice(loop.children.indexOf(filter),1);
  filters++;
 }
 // Main defers invalidation until after iteration. Check that exact relocation
 // before comparing the remaining filters, effects and callbacks with vanilla.
 if (file === files[2]) {
  const body = edited.children.find(n => n.key === 'replace_stale_trade_opportunities_effect').children;
  const index = body.findIndex(n => n.key === 'every_character_task_contract');
  const loop = body[index].children, deferred = body[index+1];
  assert.equal(deferred.key, 'every_in_list');
  assert.deepEqual(deferred.children.map(n => [n.key,n.op,n.value]), [['list','=','hd_stale_contracts'],['invalidate_contract','=','yes']]);
  const record = loop.pop();
  assert.deepEqual([record.key,record.op,record.value], ['add_to_list','=','hd_stale_contracts']);
  loop.push(deferred.children[1]);
  body.splice(index+1,1);
 }
 assert.equal(canonical(edited), canonical(original), file + ': native rules, rewards and callbacks must otherwise remain unchanged');
}

const tasks = parse(read(files[1]));
for (const type of ['challenge_competitor','promote_goods','seek_debtors','build_category_connections']) {
 const definition = tasks.children.find(n => n.key === type);
 const filter = iterations(definition)[0];
 const matching = {type}, unrelated = {type:'another_contract'};
 assert.equal(evaluator.check(filter.children,matching),true, type + ': real duplicate still blocks a new offer');
 assert.equal(evaluator.check(filter.children,unrelated),false);
 assert.equal([null,matching].some(c=>evaluator.check(filter.children,c)),true);
 assert.equal([null,unrelated].some(c=>evaluator.check(filter.children,c)),false);
}
const destination = {}, other = {};
const locationDefinition = parse(read(files[0])).children.find(n=>n.key==='gdp_trade_opportunity_location_available_trigger');
const locationFilter = iterations(locationDefinition)[0];
for (const [contract,wanted] of [
 [null,false],
 [{group:'merchant_trade_opportunity_group',task_contract_location:destination},true],
 [{group:'merchant_trade_opportunity_group',task_contract_location:other},false],
 [{group:'laamp_contracts_criminal_group',task_contract_location:destination},false],
]) assert.equal(evaluator.check(locationFilter.children,contract,{trade_opportunity_location_check:destination}),wanted);

const helperPath = 'common/scripted_effects/WJ_121_native_helpers.txt';
const helper = read(helperPath), definitions = parse(helper).children;
const headers = [...helper.matchAll(/^# Source: (.+)$/gm)].map(m=>({file:m[1].trim(),start:m.index}));
const owners = new Map();
for (const definition of definitions) {
 if (!definition.children) {
  const literal = definition.key.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
  assert((helper.match(new RegExp(literal+'(?![A-Za-z0-9_])','g'))||[]).length>1, 'do not collect unused constants as helper definitions');
  continue;
 }
 assert(!owners.has(definition.key), 'duplicate helper ' + definition.key);
 const header = headers.filter(h=>h.start<definition.start).at(-1);
 assert(header, 'missing native provenance for ' + definition.key);
 assert(fs.existsSync(header.file), 'an unshadowed native file already supplies ' + definition.key);
 const betaOriginal = parse(read(header.file));
 assert(!betaOriginal.children.some(n=>n.key===definition.key), 'canonical Beta file already supplies ' + definition.key);
 assert(parse(read(path.join(native,header.file))).children.some(n=>n.key===definition.key), 'native source no longer defines ' + definition.key);
 owners.set(definition.key,header.file);
}
assert(owners.has('purge_excess_baron_gold_effect'));
assert(owners.has('select_fallback_pool_duchy_in_kingdom_effect'));
console.log('PASS ' + filters + ' contract filters: missing/live references, type/location matching, unchanged native callbacks and nonduplicate native helpers. Engine weak-handle iteration and startup parser NOT_RUN.');
