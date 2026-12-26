'use strict';

const el=id=>document.getElementById(id);
const labels={
  challenge:['Open a challenge','Task and common pass criterion'],
  evidence:['Submit evidence','Finding or answer'],
  revision:['Revise my evidence','Replacement and reason'],
  dissent:['Record dissent','Contested assumption or conclusion'],
  response:['Respond','Reply or clarification'],
  decision:['Record a decision','Chosen action and rationale'],
  probe:['Assess a matched trial','Rubric, evidence and assessment rationale']
};
let key='', state, tag='', pinned, mode='all', busy=false, retry;
const action=()=>el('action').value;
const target=()=>Number(el('target').value);
const assessed=()=>['probe','decision'].includes(action());
const text=(tag,value)=>{
  const element=document.createElement(tag);
  element.textContent=value;
  return element;
};
function card(e) {
  const box=document.createElement('article');
  box.append(text('small','#'+e.id+' · '+e.type.toUpperCase()+' · '+e.author+
    ' / '+state.members[e.author]+(e.target?' → #'+e.target:'')+(e.role?' / '+e.role:'')),
    text('p',e.text));
  if (e.source) box.append(text('div','Source · '+e.source));
  if (e.revisit) box.append(text('div','Revisit if · '+e.revisit));
  if (e.outcomes) box.append(text('div',e.outcomes.map(o=>'#'+o.ref+(o.pass?' pass':' fail')).join(' · ')));
  box.append(text('div',e.created+' UTC · saw v'+e.seen));
  return box;
}
function showHistory() {
  const events=[...state.events].reverse();
  for (const [id,entries,empty] of [
    ['stream',events.filter(e=>mode==='all' || (mode==='evidence'?state.evidence.includes(e.id):e.type===mode)),
      'No matching entries yet. Start with a challenge.'],
    ['minority',events.filter(e=>e.type==='dissent'),'No objections recorded.']
  ]) el(id).replaceChildren(...(entries.length?entries.map(card):[text('p',empty)]));
}
function assessments() {
  const panel=el('outcomes');
  panel.replaceChildren();
  if (action()!=='probe') return;
  panel.append(text('p','Choose at least two different authors. Check the exact version you reviewed.'));
  for (const e of state.events) {
    if (e.author===state.me || !['evidence','revision'].includes(e.type)) continue;
    let root=e;
    while (root.type==='revision') root=state.events[root.target-1];
    if (root.target!==target()) continue;
    const label=text('label','#'+e.id+' · '+e.author+' · '+e.text.slice(0,60));
    const select=document.createElement('select');
    select.dataset.ref=e.id;
    select.append(new Option('Unassessed',''),new Option('Pass','pass'),new Option('Fail','fail'));
    label.append(select);
    panel.append(label);
  }
}
function fields() {
  const type=action(), old=target();
  el('prompt').textContent=labels[type][1];
  el('pickRole').hidden=type!=='challenge';
  el('pickTarget').hidden=type==='challenge';
  el('pickSource').hidden=!['revision','evidence'].includes(type);
  el('pickRevisit').hidden=type!=='dissent';
  const options=state.events.filter(e=>{
    if (type==='revision') return e.author===state.me && state.evidence.includes(e.id);
    if (['probe','decision','evidence'].includes(type)) return e.type==='challenge';
    return type!=='challenge';
  });
  el('target').replaceChildren(...options.reverse().map(e=>new Option('#'+e.id+' · '+e.author+' · '+e.text.slice(0,50),e.id)));
  if (options.some(e=>e.id===old)) el('target').value=String(old);
  pinned=state.version;
  el('refresh').hidden=true;
  el('notice').textContent=type!=='challenge' && !options.length?'No eligible entry yet.':'';
  assessments();
}
function render(first) {
  el('identity').textContent=state.me+' / '+state.kind;
  el('version').textContent='v'+state.version;
  el('members').textContent=Object.entries(state.members).map(([a,k])=>a+' ('+k+')').join(' · ');
  const pct=x=>(x*100).toFixed(1)+'%';
  el('profiles').replaceChildren(...state.profiles.map(p=>text('article',
    p.role+' · '+p.member+' · '+p.passed+'/'+p.n+' · '+pct(p.mean)+' ± '+pct(p.sd)+
    '\nAssessments '+p.probes.map(i=>'#'+i).join(', '))));
  showHistory();
  if (first) {
    el('action').replaceChildren(...Object.keys(labels).filter(t=>state.kind==='human' ||
      !['decision','probe'].includes(t)).map(t=>new Option(labels[t][0],t)));
    fields();
  } else if (pinned!==state.version) {
    el('refresh').hidden=false;
    el('notice').textContent='New event. Review the record before refreshing choices. Your draft still references v'+pinned+'.';
    if (!el('message').value && !el('source').value && !el('revisit').value && !assessed()) fields();
  }
  el('room').hidden=false;
}
async function sync() {
  const headers={Authorization:'Bearer '+key};
  if (tag) headers['If-None-Match']=tag;
  const response=await fetch('/v1/state',{headers});
  if (response.status!==304) {
    if (!response.ok) throw Error('Cannot access this room. Check your key or reconnect.');
    const first=!state;
    state=await response.json();
    tag=response.headers.get('ETag');
    render(first);
  }
  el('join').hidden=true;
  el('status').textContent='Connected · '+state.me+' · updated '+new Date().toLocaleTimeString();
}
async function poll() {
  if (!key || busy) return;
  busy=true;
  try {await sync();}
  catch (err) {
    el('status').textContent='Offline · '+err.message;
    if (!state) key='';
  } finally {busy=false;}
}
el('join').onsubmit=e=>{
  e.preventDefault();
  if (busy) return;
  key=el('token').value.trim();
  el('token').value='';
  poll();
};
el('leave').onclick=()=>location.reload();
el('download').onclick=()=>{
  const link=document.createElement('a');
  link.href=URL.createObjectURL(new Blob([JSON.stringify(state,null,2)],{type:'application/json'}));
  link.download='PARALLAX-011-v'+state.version+'.json';
  link.click();
  setTimeout(()=>URL.revokeObjectURL(link.href),10000);
};
el('action').onchange=fields;
el('refresh').onclick=fields;
el('target').onchange=assessments;
for (const b of el('filter').children) b.onclick=()=>{
  mode=b.dataset.mode;
  for (const other of el('filter').children) other.setAttribute('aria-pressed',String(other===b));
  showHistory();
};
el('compose').onsubmit=async e=>{
  e.preventDefault();
  if (busy) {
    el('notice').textContent='Sync in progress. Please resubmit in a moment.';
    return;
  }
  const type=action();
  const event={type,seen:pinned,text:el('message').value.trim()};
  if (type==='challenge') event.role=el('role').value;
  else event.target=target();
  if (['revision','evidence'].includes(type)) event.source=el('source').value.trim();
  if (type==='dissent') event.revisit=el('revisit').value.trim();
  if (type==='probe') event.outcomes=[...el('outcomes').querySelectorAll('select')].filter(s=>s.value)
    .map(s=>({ref:Number(s.dataset.ref),pass:s.value==='pass'}));
  if (!retry || JSON.stringify(event)!==JSON.stringify(retry.event)) retry={request:crypto.randomUUID(),event};
  busy=true;
  el('submit').disabled=true;
  try {
    const res=await fetch('/v1/events',{method:'POST',body:JSON.stringify(retry),
      headers:{Authorization:'Bearer '+key,'Content-Type':'application/json'}});
    const result=await res.json();
    if (!res.ok) throw Error(result.error);
    retry=null;
    for (const id of ['message','source','revisit']) el(id).value='';
    try {
      await sync();
      fields();
      el('notice').textContent='Recorded #'+result.id;
    } catch {
      el('notice').textContent='Recorded #'+result.id+'. Waiting to reconnect.';
    }
  } catch (err) {el('notice').textContent=err.message;}
  finally {busy=false;el('submit').disabled=false;}
};
setInterval(poll,2000);
