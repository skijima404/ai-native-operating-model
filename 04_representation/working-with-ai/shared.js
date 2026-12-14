'use strict';
const data = JSON.parse(document.getElementById('story-data').textContent);
const $ = id => document.getElementById(id);
const legacy = (location.hash || '').match(/^#frame-(\d+)$/);
const initial = Number(new URLSearchParams(location.search).get('frame') || (legacy ? legacy[1] : 0));
let current = Number.isInteger(initial) && initial >= 1 && initial <= data.frames.length ? initial - 1 : 0;
const dots = data.frames.map((frame, i) => {
  const b = document.createElement('button');
  b.type = 'button'; b.textContent = '●';
  b.setAttribute('aria-label', `Frame ${i + 1}: ${frame.title}`);
  b.addEventListener('click', () => show(i));
  $('dots').appendChild(b); return b;
});
function show(index) {
  const previousFrame = current;
  current = Math.max(0, Math.min(data.frames.length - 1, index));
  const f = data.frames[current];
  data.shift.forEach((_,i)=>{
    const part=$('shift-'+i);
    if(i===f.shift_step) part.setAttribute('aria-current','step');
    else part.removeAttribute('aria-current');
  });
  $('frame-title').textContent = f.title;
  $('counter').textContent = `${current + 1} / ${data.frames.length}`;
  $('speaker').textContent = f.speaker;
  $('speech-text').textContent = f.speech;
  const ai = f.is_ai === true || /^AI(?:-|$)/.test(f.speaker);
  $('speech').className = 'speech' + (ai ? ' ai' : '');
  if (ai) { $('robot-icon').removeAttribute('hidden'); $('human-icon').setAttribute('hidden',''); }
  else { $('robot-icon').setAttribute('hidden',''); $('human-icon').removeAttribute('hidden'); }
  f.nodes.forEach((node, i) => {
    $(`node-title-${i}`).textContent = node[0];
    $(`node-detail-${i}`).textContent = node[1];
    $(`node-${i}`).className = 'object' + (i === f.active ? ` active ${f.tone}` : '');
  });
  data.roles.forEach(key => { $(key.toLowerCase() + '-view').textContent = f[key.toLowerCase()]; });
  $('move').textContent = f.move;
  if (data.visual === 'threat-map') {
    $('catalog-match').hidden=!f.catalog_panel;
    ['case','condition','result'].forEach((key,i)=>{$('catalog-'+key).textContent=f.catalog_panel ? f.catalog_panel[i] : '';});
    f.risk_statuses.forEach((status,i)=>{
      $('risk-'+i).hidden=!status;
      $('risk-'+i).className='risk-card'+(status==='Candidate'?' candidate':/Focus|focus|Human/.test(status)?' focus':/proposed|Verify/.test(status)?' addressed':'');
      $('risk-status-'+i).textContent=status;
    });
    $('impact-chain').hidden=!f.chain;
    $('residual-risk').hidden=!f.residual;
    for(let i=0;i<3;i++) $('guard-'+i).hidden=!f.safeguards;
    $('map-legend').textContent = f.residual ? 'Proposed safeguards require evidence · Remaining risks require judgment' : f.safeguards ? 'Design proposals, not verified protection' : current===0 ? 'Human first model · Initial concerns, not a complete risk inventory' : 'Risk candidates and human findings · Neither a completeness score nor proven vulnerabilities';
  }
  if (data.visual === 'capability-map') {
    $('capability-map').className='capability-map'+(f.assembly?' assembled':'');
    $('empty-solution').hidden=f.show_components;
    f.component_statuses.forEach((status,i)=>{
      $('component-'+i).hidden=!f.show_components;
      $('component-'+i).className='cap-piece'+(i===3&&f.gap?' excluded':'');
      $('component-status-'+i).textContent=status;
    });
    $('assembly-link').hidden=!f.assembly;
    $('cap-gap').hidden=!f.gap;
    $('local-work').hidden=!f.local_work;
  }
  if (data.visual === 'incident-timeline') {
    $('incident-timeline').className='incident-timeline '+(f.timeline_ordered?'ordered':'scattered');
    $('unknown-time').hidden=!f.timeline_gaps;
    $('unknown-read').hidden=!f.timeline_gaps;
    $('duration-comparison').hidden=!f.timeline_durations;
    $('timeline-action').hidden=!f.timeline_action;
  }
  if (data.visual === 'dependency-map') {
    const stateClass = value => /Changed|Proposed change/.test(value)?'changed':/Unresolved|Unknown|Owner lookup|Decision needed/.test(value)?'unknown':/Checked|regression/.test(value)?'checked':/Candidate|discussion|Verify|Await/.test(value)?'candidate':'';
    f.dependency_statuses.forEach((status,i)=>{
      $('dep-node-'+i).setAttribute('class','dep-node '+stateClass(status));
      $('dep-status-'+i).textContent=status;
    });
    f.edge_statuses.forEach((status,i)=>$('dep-edge-'+i).setAttribute('class','dep-edge '+stateClass(status)));
    $('dependency-contacts').hidden=!f.contacts;
    $('dependency-summary').textContent=data.graph_nodes.map((node,i)=>node[0]+': '+f.dependency_statuses[i]).join(' · ');
  }
  if (f.funnel) {
    $('funnel').className='funnel'+(previousFrame<4 && current===4?' screening':'');
    const bulb='<svg aria-hidden="true" viewBox="0 0 20 30"><path d="M5 20C5 15 1 15 1 9a9 9 0 0118 0c0 6-4 6-4 11ZM6 23h8v3H6Z"/></svg>';
    const rows=f.funnel.map((count,i)=>{
      const symbols=Array.from({length:count},(_,j)=>{
        const added=j>=[50,15,5][i];
        if(i===2 && current>=4 && j>=count/2){
          return '<span class="set-aside'+(added?' added':'')+'">'+bulb+'</span>';
        }
        return added?'<span class="added">'+bulb+'</span>':bulb;
      }).join('');
      const label=['Ideas','Research','Experiments'][i];
      const prior=i ? ' of '+f.funnel[i-1] : '';
      const columns=(f.funnel[0]===100?[20,  10,  6]:[10, 5, 5])[i];
      const arrow=i?'<span class="narrow-arrow" aria-hidden="true">↓</span>':'';
      return arrow+'<div class="funnel-row tier-'+i+'"><strong>'+label+' · '+count+prior+'</strong><div class="bulbs" style="--cols:'+columns+'">'+symbols+'</div></div>';
    });
    if(current>=4) rows.push('<div class="screened"><span>15 shortlisted · in color</span><span>15 set aside · gray</span></div>');
    const caption='<div class="pool-key"><span>Original pool</span><span>With AI support</span></div>';
    const slots=[1,2].map(i=>'<span class="slot">'+(current===data.frames.length-1?bulb:'')+'Human test '+i+'</span>');
    $('funnel').innerHTML=caption+rows.join('')+'<div class="human-limit">↓ &nbsp; Only two human tests</div><div class="slots">'+slots.join('')+'</div>';
  }
  $('previous').disabled = current === 0;
  $('next').disabled = current === data.frames.length - 1;
  $('finish').hidden = current !== data.frames.length - 1;
  dots.forEach((b, i) => i === current ? b.setAttribute('aria-current','step') : b.removeAttribute('aria-current'));
}
$('previous').addEventListener('click', () => show(current - 1));
$('next').addEventListener('click', () => show(current + 1));
$('restart').addEventListener('click', () => {show(0); $('next').focus();});
document.addEventListener('keydown', event => {
  if (event.altKey || event.ctrlKey || event.metaKey || /^(INPUT|TEXTAREA|SELECT)$/.test(event.target.tagName) || event.target.isContentEditable) return;
  if (event.key === 'ArrowLeft') {event.preventDefault(); show(current - 1);}
  if (event.key === 'ArrowRight') {event.preventDefault(); show(current + 1);}
});
show(current);

if (data.side_story) {
  let sideIndex = 0;
  const renderSide = () => {
    data.side_story.forEach((_,i)=>{$('side-frame-'+i).hidden=i!==sideIndex;});
    $('side-counter').textContent = `${sideIndex+1} / ${data.side_story.length}`;
    $('side-previous').disabled=sideIndex===0;
    $('side-next').disabled=sideIndex===data.side_story.length-1;
  };
  $('side-controls').hidden=false;
  $('side-previous').addEventListener('click',()=>{sideIndex=Math.max(0,sideIndex-1);renderSide();});
  $('side-next').addEventListener('click',()=>{sideIndex=Math.min(data.side_story.length-1,sideIndex+1);renderSide();});
  renderSide();
}
