'use strict';
// Run from Beta with node tests/palace_plot.cjs. This checks the shipped script, not the CK3 engine.
const assert = require('node:assert/strict');
const {read,parse,byName,one,runner} = require('./helpers/ck3_effect_harness');
const walk = node => [node,...(node.children || []).flatMap(walk)];
const find = (node,key) => walk(node).filter(n => n.key === key);
const load = file => {
  const data = read(file);
  assert(data.startsWith('\uFEFF') && !data.includes('\uFFFD'),file);
  const tree = parse(data);
  assert.equal(tree.children.length, Object.keys(byName(tree)).length,file);
  return byName(tree);
};
const common = dir => load('common/'+dir+'/WJ_palace_plot.txt');
const schemes = common('schemes/scheme_types'), agents = common('schemes/agent_types');
const effects = common('scripted_effects'), triggers = common('scripted_triggers');
const modifiers = common('modifiers'), values = common('script_values');
const loc = new Map();
for(const line of read('localization/simp_chinese/WJ_palace_plot_l_simp_chinese.yml').trim().split(/\r?\n/).slice(1)){
  const m = line.match(/^ ([\w.]+): "(.+)"$/);
  assert(m && !loc.has(m[1]),line);
  loc.set(m[1],m[2]);
}
const events = {};
for(const base of ['plot','preparation','outcomes']){
  const {namespace,...items} = load('events/WJ_palace_'+base+'.txt');
  assert.equal(namespace.value,'wj_plot');
  for(const [id,event] of Object.entries(items)){
    assert(!events[id] && find(event,'option').length,id);
    events[id]=event;
  }
}
const all = [...Object.values(events),...Object.values(effects),...Object.values(triggers),...Object.values(schemes),...Object.values(agents)].flatMap(walk);
for(const n of all){
  for(const child of n.children||[]){
    if((['text','custom_tooltip','title','desc','success_desc','discovery_desc'].includes(child.key)
      || (n.key==='option' && child.key==='name')) && /^(wj_plot\.|wp_|wj_coup_)/.test(child.value))
      assert(loc.has(child.value),'missing localization '+child.value);
  }
  if(n.key==='trigger_event' && n.value!=='$EVENT$'){
    const id=n.children ? one(n,'id').value : n.value;
    assert(events[id],id);
    if(/^wj_plot\.0[123]2/.test(id))assert.equal(one(n,'days').value,'1',id);
  }
  if(n.key.startsWith('wj_plot_')) assert(effects[n.key] || triggers[n.key],n.key);
}
for(const n of all.filter(n=>n.key==='wj_plot_bonus' && n!==effects.wj_plot_bonus)){
  const key='wp_q'+one(n,'Q').value+'_'+one(n,'N').value;
  assert(modifiers[key] && loc.has(key),key);
}
const open = events['wj_plot.0001'], prep = events['wj_plot.0020'];
const game=process.env.CK3_GAME_DIR || 'E:/SteamLibrary/steamapps/common/Crusader Kings III/game';
const slots=byName(parse(read(game+'/common/schemes/agent_types/agent_types.txt')));
const slotText=read(game+'/localization/simp_chinese/gui/potential_agents_l_simp_chinese.yml');
const ui=read(game+'/localization/simp_chinese/schemes_l_simp_chinese.yml');
assert(!read('common/scripted_triggers/WJ_palace_plot.txt').includes('prev.prev'));
assert(find(triggers.wj_plot_foe,'is_in_list').some(n=>n.value==='wp_imperial_agents'));
for(const event of Object.values(events)){
  for(const opt of find(event,'option')){
    const key=one(opt,'name').value;
    assert(key,'event option names must be simple localization keys '+event.key);
    const skill=walk(opt).find(n=>/^(root|scope:wp_a)\.(diplomacy|intrigue|martial|stewardship)$/.test(n.key));
    if(skill){
      const pair=find(opt,'scope:wp_b.prowess').length>0;
      const tag=pair?'pair':skill.key.startsWith('root.')?'king':skill.key.split('.')[1];
      assert(find(opt,'custom_tooltip').some(n=>n.value==='wp_check_'+tag),key);
      assert(loc.get('wp_check_'+tag).includes('#bold '+skill.value+'#!'),key);
      if(pair) assert(find(opt,'wj_plot_pair_answer').length,key);
    }
    if(loc.get(key)?.includes('[wp_b.')) assert(find(opt,'wj_plot_pair_answer').length,key);
  }
}
for(const [key] of Object.entries(modifiers)){
  assert(loc.has(key)&&!loc.get(key).includes('筹备·'),key);
}
const monthly = effects.wj_plot_monthly;
const draws = find(monthly,'random');
assert.equal(draws.length,1);
assert.equal(one(draws[0],'chance').value,'30');
for(const k of ['wj_plot_refresh','hostile_scheme_monthly_discovery_chance_effect']){
  assert.equal(find(monthly,k).length,1);
  assert(!find(draws[0],k).length);
}
for (const [id,value] of loc) if(id.startsWith('wj_plot.'))assert(!value.includes('权臣'),id);
const duels=all.filter(n=>n.key==='duel');
assert.deepEqual(duels.map(n=>one(n,'skill').value).sort(),['diplomacy','intrigue','martial']);
for(const duel of duels){
  assert.equal(one(duel,'target').value,'scope:wp_lord');
  assert.equal(find(duel,'compare_modifier').length,2);
  assert.equal(find(duel,'send_interface_toast').length,2);
}
const starts = find(open,'begin_scheme_with_agents_effect');
assert.equal(starts.length,3);
assert.equal(new Set(starts.map(s=>one(s,'SCHEME_TYPE').value)).size,3);
for(const [i,start] of starts.entries()){
  const type = one(start,'SCHEME_TYPE').value, scheme = schemes[type];
  assert.equal(one(start,'TARGET_SCOPE').value,'scope:wp_lord');
  const ids=new Set(),contributions=new Set();
  for(let j=1;j<=5;j++){
    const helper=one(start,'AGENT_'+j).value;
    ids.add(helper);
    assert(slots[helper] && slotText.includes(' '+helper+'_desc:'),helper);
    assert(!find(slots[helper],'valid_agent_for_slot').length,helper);
    contributions.add(one(slots[helper],'contribution_type').value);
  }
  assert.equal(ids.size,5);
  assert.deepEqual(contributions,new Set(['success_chance_max','speed','secrecy']));
  assert.equal(one(one(scheme,'valid'),'wj_plot_valid_pair').children[0].value,'scope:target');
  assert.equal(one(one(scheme,'on_monthly'),'wj_plot_monthly').value,'yes');
  assert.equal(one(one(scheme,'on_hud_click'),'wj_plot_prepare').value,'yes');
  const route = i+1;
  const dispatch=effects['wj_plot_'+route+'_dispatch'];
  const dispatchKey='wj_plot_'+route+'_dispatch';
  assert.equal(find(monthly,dispatchKey).length,1);
  assert.equal(find(draws[0],dispatchKey).length,1);
  const delegates=find(dispatch,'wj_plot_delegate');
  assert.equal(delegates.length,7);
  for(const delegate of delegates)assert(ids.has(one(delegate,'ROLE').value));
  const questions = find(effects['wj_plot_'+route+'_dispatch'],'wj_plot_ask');
  assert.equal(new Set(questions.map(q=>one(q,'ID').value)).size,16);
  for(const q of questions){
    const id = one(q,'ID').value, target = one(q,'EVENT').value;
    assert.equal(target,'wj_plot.0'+id);
    assert.equal(one(one(one(events[target],'after'),'wj_plot_answer_end'),'ID').value,id);
    const evt=events[target];
    assert(find(evt,'fallback').length,target);
    assert.equal(one(one(evt,'left_portrait'),'character').value,'root',target);
    if([9,15].includes(+id%100)){
      assert(!find(evt,'right_portrait').length && !loc.get(target+'.desc').includes('[wp_a.'),id);
    } else assert(one(one(evt,'right_portrait'),'trigger'),id);
  }
  const steps=[21,24,26];
  for(const [pos,stage] of steps.entries()){
    const event=events['wj_plot.0'+route+stage];
    const links=find(event,'trigger_event');
    assert.equal(links.length,pos===2?0:1);
    if(pos<2) assert.equal(one(links[0],'id').value,'wj_plot.0'+route+steps[pos+1]);
    assert.equal(find(event,'wj_plot_remove').length,stage===24?1:0);
    assert.equal(find(event,'wj_plot_sentence').length,stage===26?1:0);
    assert.equal(find(event,'random').length,0);
    assert.equal(find(one(event,'on_trigger_fail'),'wj_plot_interrupt').length,1);
  }
  const benefits=new Set(),opportunities=new Set();
  for(const q of questions){
    const evt=events[one(q,'EVENT').value];
    for(const call of find(evt,'wj_plot_bonus')) benefits.add(+one(call,'N').value);
    for(const change of find(evt,'change_opportunities')) if(+change.value>0)opportunities.add(+change.value);
    const duo = +one(q,'ID').value%100===19;
    assert.equal(loc.get(evt.key+'.desc').includes('[wp_b.'),duo,evt.key);
    if(duo)for(const opt of find(evt,'option').filter(n=>!find(n,'fallback').length)){
      assert(one(one(opt,'trigger'),'wj_plot_pair_answer'));
      assert(one(one(one(opt,'if'),'limit'),'wj_plot_pair_answer'));
    }
  }
  assert.deepEqual(benefits,new Set([1,2,3,4]));
  assert.deepEqual(opportunities,new Set([1,2,3]));
}
for(const [key,node] of Object.entries(modifiers)){
  const tier=key.match(/^wp_q[1-6]_([1-4])$/);
  if(tier) for(const field of ['scheme_success_chance','scheme_success_chance_max'])
    assert.equal(+one(node,field).value,[0,3,5,8,12][+tier[1]],key);
}
for(const tag of ['won','lost'])assert(loc.get('wj_plot.0124.'+tag).includes('亲卫')||loc.get('wj_plot.0124.'+tag).includes('伏兵'));
assert(loc.get('wj_plot.0124.desc').includes('伏兵'));
assert(loc.get('wp_check_pair').includes('#P 3#!'));
const commit=effects.wj_plot_commit, choices=find(prep,'wj_plot_commit');
assert.equal(choices.length,4);
const hidden=one(commit,'hidden_effect');
const roll=hidden.children.find(n=>n.key==='if' && find(n,'random').length);
assert.equal(find(commit,'random').length,1);
assert.equal(one(one(roll,'random'),'chance').value,'scheme_success_chance');
const run=runner({effects,triggers,values,primitives:{
  WJ_powerful_minister: c=>c.powerful===true,
  always: (_,s,n)=>n.value==='yes',
  any_scheme_agent_character: (ctx,scopes,n) => ctx.agents.some(agent=>run.check(n.children,agent,scopes))
}});
// An empty office must not absorb selection. Refreshing the office must invalidate the former target.
const throne={}, chancellery={}, emperor={titles:[throne],is_alive:true,is_adult:true,is_imprisoned:false};
throne.holder=emperor;
const office={'title:h_china':throne,'title:e_WJ_minister_cheng_xiang':chancellery};
Object.assign(emperor,office);
const minister={...office,powerful:true,top_liege:emperor,is_imprisoned:false};
const eligible=()=>run.check(triggers.wj_plot_valid_pair.children,emperor,{target:minister},{WHO:minister});
assert(!run.check(triggers.wj_plot_find_target.children,emperor,{}));
emperor.puppeteer=minister;
assert(eligible());
delete emperor.puppeteer;
emperor.diarch=minister;
assert(eligible());
chancellery.holder={...minister};
assert(!eligible());
chancellery.holder=minister;
assert(eligible());
minister.flags=['wj_palace_plot_survived'];
assert(!eligible());
minister.flags=[];
emperor.is_adult=false;
assert(!eligible());
// Execute the four real preparation-window risk branches, including departure and replacement.
const branches = one(effects.wj_plot_prepare,'if').children.filter(n=>
  ['if','else_if','else'].includes(n.key) && find(n,'name').some(c=>c.value==='wp_risk'));
assert.equal(branches.length,4);
const guard={is_alive:true,is_imprisoned:false}, other={...guard};
// Hold the scheme and question open while the actual seats change.
const seats=runner({effects, onEffect(n,ctx,s){
  if(n.key==='wj_plot_ask'){
    s.offered.push(+one(n,'ID').value%100);
  } else if(n.key==='random_list'){
    // Enumerate eligible tickets, then exercise the joint ticket with real selection limits.
    for(const ticket of n.children){
      if(!seats.check(one(ticket,'trigger').children,ctx,s))continue;
      const id=+one(find(ticket,'wj_plot_ask')[0],'ID').value%100;
      if(id===19)seats.execute(ticket.children.filter(c=>c.key!=='trigger'),ctx,s);
      else s.offered.push(id);
    }
  } else if(n.key==='random_scheme_agent_slot'){
    return true; // Vacant specialty. Delegate keeps the first live agent.
  } else if(n.key==='random_scheme_agent_character'){
    const pick=ctx.agents.find(a=>seats.check(one(n,'limit').children,a,s));
    if(pick)s[one(n,'save_scope_as').value]=pick;
  } else return false;
  return true;
},triggers:{...triggers,wj_plot_question:null},primitives:{
  wj_plot_question:()=>true,
  any_scheme_agent_character(ctx,scopes,n,params){
    const count=n.children.find(c=>c.key==='count');
    if(count)assert.equal(count.op,'>=');
    const present=ctx.agents.filter(a=>seats.check(n.children.filter(c=>c!==count),a,scopes,params));
    return present.length >= (count ? +count.value : 1);
  }
}});
for(const [agents,partner,mode] of [
  [[],undefined,0],[[guard],undefined,1],[[guard],guard,1],
  [[guard,{...other,is_imprisoned:true}],other,1],[[guard,{...other,is_alive:false}],other,1],
  [[guard,other],other,2],[[other],other,-1]
]){
  const scopes={scheme:{agents},wp_a:guard,wp_b:partner};
  for(const route of [1,2,3]){
    for(const [suffix,expected] of [[9,0],[15,0],[18,1],[19,2]]){
      const evt=events['wj_plot.0'+route+String(suffix).padStart(2,'0')];
      const opt=find(evt,'option')[0];
      for(const node of [one(opt,'trigger'),one(one(opt,'if'),'limit')]){
        assert.equal(seats.check(node.children,emperor,scopes),mode===expected,evt.key+' seats '+mode);
        const flag={9:'wp_unassisted',15:'wp_self',18:'wp_short',19:'wp_joint'}[suffix];
        assert(!seats.check(node.children,emperor,{...scopes,scheme:{agents,vars:{[flag]:1}}}),evt.key+' already answered');
      }
    }
  }
  assert.equal(seats.check(triggers.wj_plot_pair_answer.children,emperor,scopes),mode===2);
}
// Real dispatch, including an exhausted opposition pool, before any route-specific unlocks.
const drawAgent=one(draws[0],'random_scheme_agent_character');
for(const route of [1,2,3]){
  function offer(agents,vars={},counter=false){
    const scheme={agents,vars,scheme_agent_charges:0}, scopes={scheme,offered:[]};
    if(counter)Object.assign(scopes,{wp_side:1,wp_source:minister});
    seats.execute([drawAgent],scheme,scopes);
    seats.run('wj_plot_'+route+'_dispatch',scheme,scopes);
    if(scopes.offered.includes(19)){
      assert(scopes.wp_a && scopes.wp_b && scopes.wp_b!==scopes.wp_a);
      assert(seats.check(triggers.wj_plot_pair_answer.children,emperor,scopes));
    }
    return scopes.offered.sort((a,b)=>a-b);
  }
  const dead={is_alive:false,is_imprisoned:false}, jailed={is_alive:true,is_imprisoned:true};
  const pool=[null,[1,2,5],[1,3],[1,2,3,5]][route];
  for(let count=0;count<=5;count++){
    const agents=[dead,jailed,...Array.from({length:count},()=>({...guard}))];
    const expected=count===0?[9,15]:[...pool,count===1?18:19];
    assert.equal(seats.number(values.wp_court_weight,{agents}),[10,30,45,60,75,90][count]);
    assert.deepEqual(offer(agents),expected);
    assert.deepEqual(offer(agents,{},true),[14]);
    assert.deepEqual(offer(agents,{wp_counter4:1},true),expected);
    assert.deepEqual(offer(agents,{wp_self:1,wp_unassisted:1,wp_short:1,wp_joint:1}),count?pool:[]);
  }
}
// No treasury, no advantages, only one available assistant. Don't count the stale-case exit.
for(const id of [101,114,117,214,217,314,317]){
  for(const gold of [0,10,60])for(const charges of [0,1]){
    const scheme={agents:[guard],scheme_agent_charges:charges,vars:{wp_signed:1}};
    const scopes={scheme,wp_a:guard,wp_source:{...minister,is_alive:true}};
    const choices=find(events['wj_plot.0'+id],'option').filter(opt=>
      !find(opt,'fallback').length && seats.check(one(opt,'trigger').children,{gold},scopes));
    assert(choices.length>=2,'no alternative '+id+' gold '+gold+' advantages '+charges);
    for(const opt of choices)assert(seats.check(one(one(opt,'if'),'limit').children,{gold},scopes));
  }
}
for(const [route,vars,agents,expected] of [
  [1,{},[],0],[1,{wp_signed:1},[],1],[2,{},[],1],[2,{wp_front:1},[],2],
  [2,{wp_guard:guard,wp_escape:guard},[guard],3],[2,{wp_guard:guard,wp_escape:guard},[other],1],
  [2,{wp_guard:other,wp_escape:guard},[guard,other],1],[3,{},[],1]
]){
  const scheme={vars:{wp_route:route,...vars},agents}, scopes={scheme};
  run.execute(branches,scheme,scopes);
  assert.equal(scopes.wp_risk,expected,'route '+route);
}
const writes=new Set(all.filter(n=>n.key==='set_variable').map(n=>one(n,'name').value));
for(const n of all.filter(n=>n.key==='has_variable' && n.value.startsWith('wp_'))){
  assert(writes.has(n.value) || (/^wp_bonus_[1-6]$/.test(n.value)&&writes.has('wp_bonus_$Q$')),n.value);
}
for(const [i,choice] of choices.entries()){
  assert.equal(+one(choice,'COST').value,5*(i+1));
  const level=+one(choice,'LEVEL').value;
  assert.equal(level,i+1);
  assert.equal(run.check(one(roll,'limit').children,{}, {wp_tier:level}),level>1);
}
const spend=one(commit,'change_opportunities');
assert.equal(one(spend,'value').value,'$COST$');
assert.equal(one(spend,'multiply').value,'-1');
assert.equal(find(commit,'change_opportunities').length,1);
assert.equal(hidden.children.at(-1).key,'end_scheme');
for(const [i,opt] of find(prep,'option').slice(0,4).entries()){
  const key='scheme_critical_moments.0002.'+'abcd'[i];
  assert.equal(one(opt,'name').value,key);
  assert(ui.includes(' '+key+':'));
  assert.deepEqual(opt.children.filter(n=>n.key==='custom_tooltip').map(n=>n.value),[i?key+'.tt.progress':'wp_cost1',...(i===3?['wp_full_tier']:[])]);
  assert.equal(find(opt,'add_scheme_modifier').length,i?1:0);
  const calls=find(opt,'wj_plot_can_pay');
  assert.equal(calls.length,2);
  for(const x of calls){
    assert.equal(+one(x,'COST').value,5*(i+1));
    assert(ui.includes(' '+one(x,'TIP').value+':'));
  }
}
for(const [id,risks] of [['0126',[0,1]],['0226',[1,2,3]],['0326',[1]]]){
  const opts=find(events['wj_plot.'+id],'option');
  for(const risk of risks)assert.equal(opts.filter(opt=>run.check(one(opt,'trigger').children,{}, {wp_risk:risk})).length,1);
}
// Drive the real event effects, substituting clocks, offices and irreversible effects.
for(const route of [1,2,3])for(const won of [false,true]){
  const actor={vars:{wp_reveal:route*100+21}}, scopes=won?{wp_won:true}:{};
  const queue=[],results=[];
  let valid=true;
  const sim=runner({primitives:{wj_plot_revealing:()=>valid},onEffect(n){
    if(n.key==='trigger_event'){queue.push(one(n,'id').value);return true;}
    if(['wj_plot_remove','wj_plot_sentence','clear_variable_list','send_interface_toast'].includes(n.key)){
      results.push(n.key);return true;
    }
  },effects:{wj_plot_interrupt:effects.wj_plot_interrupt}});
  const first='wj_plot.0'+route+'21';
  assert(find(commit,'trigger_event').some(n=>one(n,'id').value===first));
  queue.push(first);
  const seen=[];
  while(queue.length){
    const id=queue.shift(), scene=events[id];
    assert(!seen.includes(id));seen.push(id);
    assert(sim.check(one(scene,'trigger').children,actor,scopes));
    sim.execute(one(scene,'after').children,actor,scopes);
  }
  assert.equal(seen.length,won?2:3);
  assert.deepEqual(results,[won?'wj_plot_remove':'wj_plot_sentence']);
  assert.equal(actor.vars.wp_reveal,undefined);
  valid=false;
  actor.vars.wp_reveal=route*100+21;
  const stale=events[first];
  assert(!sim.check(one(stale,'trigger').children,actor,scopes));
  sim.execute(one(stale,'on_trigger_fail').children,actor,scopes);
  assert.equal(actor.vars.wp_reveal,undefined);
  assert.deepEqual(results.slice(1),['clear_variable_list','send_interface_toast']);
  actor.vars.wp_reveal=route*100+24;
  sim.execute(one(stale,'on_trigger_fail').children,actor,scopes);
  assert.equal(actor.vars.wp_reveal,route*100+24);
}
assert.equal(one(find(commit,'add_character_flag')[0],'years').value,'10');
assert.equal(find(commit,'add_to_variable_list').length,1);
assert.equal(one(one(effects.wj_plot_sentence,'every_in_list'),'variable').value,'wp_condemned');
assert.equal(find(effects.wj_plot_remove,'WJ_cx_abolish').length,1);
assert.equal(find(effects.wj_plot_remove,'hdl_jg_release_ministry_effect').length,9);
assert.equal(find(effects.wj_plot_remove,'death').length,0);
console.log('PASS 3 schemes, 15 slots, 48 preparation events, 9 delayed outcome events, four tiers, failure roster and office release. '+loc.size+' Chinese keys. Engine NOT_RUN.');
