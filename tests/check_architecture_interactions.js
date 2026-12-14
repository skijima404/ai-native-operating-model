// Validation-only: exercise the shared controller without browser/network dependencies.
const fs = require('fs'), vm = require('vm'), assert = require('assert');
const path = require('path');
const dir = path.join(__dirname, '../04_representation/working-with-ai');
const stories = JSON.parse(fs.readFileSync(path.join(dir,'stories.json'),'utf8'));
const code = fs.readFileSync(path.join(dir,'shared.js'),'utf8');
function setup(story, search='') {
  const elements={};
  const el=()=>({attrs:{},listeners:{},children:[],textContent:'',className:'',hidden:false,disabled:false,
    setAttribute(k,v){this.attrs[k]=v},removeAttribute(k){delete this.attrs[k]},
    addEventListener(k,f){this.listeners[k]=f},appendChild(b){this.children.push(b)},focus(){this.focused=true}});
  const document={listeners:{},getElementById(id){return elements[id] ||= el()},createElement:el,addEventListener(k,f){this.listeners[k]=f}};
  document.getElementById('story-data').textContent=JSON.stringify(story);
  vm.runInNewContext(code,{document,location:{search},URLSearchParams});
  return {e:elements,document};
}
assert.deepEqual(stories.map(s=>s.id),['WAI-01','WAI-02','WAI-12','WAI-17','WAI-18','WAI-05','WAI-07','WAI-03-04','WAI-06','WAI-09','WAI-11','WAI-08','WAI-15']);
for(const story of stories){
  const n=story.frames.length; assert.equal(n,story.id==='WAI-07'?9:story.id==='WAI-11'?8:7);
  const html=fs.readFileSync(path.join(dir,story.output || story.slug+'.html'),'utf8');
  const embedded=JSON.parse(html.match(/<script type="application\/json" id="story-data">([\s\S]*?)<\/script>/)[1]);
  assert.deepEqual(embedded,story);
  assert(html.indexOf('class="controls"') > 0);
  assert(html.indexOf('class="controls"') < html.indexOf('<details class="explain">'));
  assert.equal(story.frames[0].shift_step,0);
  assert.equal(story.frames.at(-1).shift_step,2);
  assert(story.frames.some(f=>f.shift_step===1));
  assert(html.includes('id="transcript"'));assert(html.includes('<svg hidden id="robot-icon"'));
  const {e,document}=setup(story);
  assert(e.previous.disabled);assert(e.finish.hidden);
  if(story.side_story){
    assert.equal(story.side_story.length,3);
    assert(!e['side-frame-0'].hidden);assert(e['side-frame-1'].hidden);
    e['side-next'].listeners.click();assert(!e['side-frame-1'].hidden);
    e['side-next'].listeners.click();assert(e['side-next'].disabled);assert(!e['side-frame-2'].hidden);
    e['side-previous'].listeners.click();assert(!e['side-frame-1'].hidden);
    assert(e.previous.disabled); // optional branch does not advance the main story
  }
  for(let i=0;i<n;i++){
    const f=story.frames[i];
    assert.equal([0,1,2].filter(j=>e['shift-'+j].attrs['aria-current']==='step').length,1);
    assert.equal(e['shift-'+f.shift_step].attrs['aria-current'],'step');
    if(f.funnel){
      const chart=e.funnel.innerHTML;
      assert.equal(chart.match(/class="slot"/g).length,2);
      const experiments=chart.split('Experiments · ')[1].split('</div>')[0];
      assert.equal((experiments.match(/<svg/g)||[]).length,i<2?5:30);
      assert.equal((experiments.match(/class="set-aside/g)||[]).length,i<4?0:15);
    }
    if(story.visual==='dependency-map'){
      f.dependency_statuses.forEach((status,j)=>assert.equal(e['dep-status-'+j].textContent,status));
      f.edge_statuses.forEach((status,j)=>assert(e['dep-edge-'+j].attrs.class.startsWith('dep-edge')));
      assert.equal(e['dependency-contacts'].hidden,!f.contacts);
      assert(html.includes('dependency.css'));assert(html.includes('dep-description'));
      assert(e['dependency-summary'].textContent.includes('Legacy consumer'));
      if(i===3){assert(e['dep-node-2'].attrs.class.includes('checked'));assert(e['dep-node-5'].attrs.class.includes('unknown'));}
    }
    if(story.visual==='capability-map'){
      assert.equal(e['empty-solution'].hidden,f.show_components);
      f.component_statuses.forEach((status,j)=>{
        assert.equal(e['component-'+j].hidden,!f.show_components);
        assert.equal(e['component-status-'+j].textContent,status);
      });
      assert.equal(e['assembly-link'].hidden,!f.assembly);
      assert.equal(e['cap-gap'].hidden,!f.gap);
      assert.equal(e['local-work'].hidden,!f.local_work);
      assert(html.includes('Same scene · Three viewpoints'));
    }
    if(story.visual==='incident-timeline'){
      assert.equal(e['incident-timeline'].className,'incident-timeline '+(f.timeline_ordered?'ordered':'scattered'));
      assert.equal(e['unknown-time'].hidden,!f.timeline_gaps);
      assert.equal(e['unknown-read'].hidden,!f.timeline_gaps);
      assert.equal(e['duration-comparison'].hidden,!f.timeline_durations);
      assert.equal(e['timeline-action'].hidden,!f.timeline_action);
      story.events.forEach(event=>assert(html.includes(event[0])));
    }
    if(story.visual==='threat-map'){
      assert.equal(e['catalog-match'].hidden,!f.catalog_panel);
      ['case','condition','result'].forEach((key,j)=>assert.equal(e['catalog-'+key].textContent,f.catalog_panel?f.catalog_panel[j]:''));
      assert.equal(f.risk_statuses.length,story.risks.length);
      f.risk_statuses.forEach((status,j)=>{
        assert.equal(e['risk-'+j].hidden,!status);
        assert.equal(e['risk-status-'+j].textContent,status);
      });
      assert.equal(e['impact-chain'].hidden,!f.chain);
      assert.equal(e['residual-risk'].hidden,!f.residual);
      for(let j=0;j<3;j++)assert.equal(e['guard-'+j].hidden,!f.safeguards);
      assert(html.includes('threat-map.css'));assert(!html.includes('class="workboard"'));
    }
    assert.equal(e['frame-title'].textContent,f.title);
    assert.equal(e['speech-text'].textContent,f.speech);
    story.roles.forEach(key=>assert.equal(e[key.toLowerCase()+'-view'].textContent,f[key.toLowerCase()]));
    assert.equal(e.move.textContent,f.move);
    assert.equal(Object.hasOwn(e['human-icon'].attrs,'hidden'),(f.is_ai === true || /^AI(?:-|$)/.test(f.speaker)));
    assert.equal(Object.hasOwn(e['robot-icon'].attrs,'hidden'),!(f.is_ai === true || /^AI(?:-|$)/.test(f.speaker)));
    f.nodes.forEach((n,j)=>{assert.equal(e[`node-title-${j}`].textContent,n[0]);assert.equal(e[`node-detail-${j}`].textContent,n[1])});
    assert.equal(e.dots.children.filter(b=>b.attrs['aria-current']==='step').length,1);
    if(i<n-1)e.next.listeners.click();
  }
  assert(e.next.disabled);assert(!e.finish.hidden);
  e.next.listeners.click();assert.equal(e.counter.textContent,`${n} / ${n}`);
  e.restart.listeners.click();assert(e.previous.disabled);assert(e.finish.hidden);assert(e.next.focused);
  e.previous.listeners.click();assert.equal(e.counter.textContent,`1 / ${n}`);
  e.dots.children[3].listeners.click();assert.equal(e['frame-title'].textContent,story.frames[3].title);
  document.listeners.keydown({key:'ArrowLeft',target:{tagName:'BODY'},preventDefault(){}});
  assert.equal(e.counter.textContent,`3 / ${n}`);
  document.listeners.keydown({key:'ArrowRight',target:{tagName:'TEXTAREA'},preventDefault(){throw Error('intercepted typing')}});
  assert.equal(e.counter.textContent,`3 / ${n}`);
  assert.equal(setup(story,'?frame='+n).e.counter.textContent,`${n} / ${n}`);
  for(const bad of ['0','-1','99','NaN','2.5'])assert.equal(setup(story,'?frame='+bad).e.counter.textContent,`1 / ${n}`);
}
console.log('Passed: thirteen stories, 94 main frames, threat/capability/timeline states, optional branch, role viewpoints, speaker icons, controls, deep links and embedded-data parity.');
