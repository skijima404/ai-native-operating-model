"""Render shared Working with AI scenes with parallel role viewpoints."""
from pathlib import Path
from html import escape as esc
import json
from threat_map_markup import render_threat_map
from dependency_markup import render_dependencies
from composition_markup import render_capabilities, render_timeline
R=Path(__file__).resolve().parents[1]
D=R/'04_representation/working-with-ai'
stories=json.loads((D/'stories.json').read_text())
paths={
'person':'<circle cx="40" cy="18" r="11"/><path d="M40 29v33M40 41L17 57M40 41l23-13M40 62L23 87M40 62l19 25"/>',
'robot':'<path d="M40 15V7"/><circle cx="40" cy="5" r="3"/><rect x="18" y="15" width="44" height="35" rx="8"/><path d="M28 29h3m18 0h3M30 40h20M40 50v16M40 57L18 70M40 57l22-12M40 66L24 88M40 66l18 22"/>',
'design':'<rect x="13" y="10" width="54" height="68" rx="6"/><path d="M24 24h32M24 36h20M25 60h12V49h17v11h8M31 60v8M55 60v8"/>',
'graph':'<circle cx="40" cy="15" r="10"/><circle cx="17" cy="48" r="9"/><circle cx="63" cy="48" r="9"/><circle cx="40" cy="80" r="9"/><path d="M34 24L23 40M46 24l11 16M22 56l12 17M58 56L46 73M26 48h28"/>',
'question':'<path d="M12 12h56v49H43L27 76V61H12Z"/><path d="M31 28c0-12 22-12 22 0 0 8-11 8-11 16M42 51v1"/>',
'review':'<path d="M40 8l28 10v26c0 19-20 33-28 37-8-4-28-18-28-37V18Z"/><path d="M40 25v22M40 57v2"/>'}
def icon(kind,id=''):
 return f'<svg {("id="+chr(34)+id+chr(34)) if id else ""} viewBox="0 0 80 96" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{paths[kind]}</g></svg>'
labels={'EA':'EA','SA':'System Architect','SEC':'Security','OPS':'Operations / SRE','DEV':'Development / QA','PO':'Product Owner','BO':'Business Owner','VA':'Change Agent','FIELD':'Field staff','PLAT':'Platform Team'}
slugs={'EA':'enterprise-architect','SA':'solution-architect','SEC':'security','OPS':'operations-sre','DEV':'development-qa','PO':'po','BO':'business-owner','VA':'value-architect','FIELD':'field-users','PLAT':'platform'}
paths.update({
 'bulb':'<path d="M26 60c0-12-10-15-10-29a24 24 0 0148 0c0 14-10 17-10 29Z"/><path d="M27 68h26M30 76h20M34 84h12M40 59V34M30 29l10 7 10-7"/>',
 'people':'<circle cx="40" cy="20" r="9"/><circle cx="16" cy="36" r="7"/><circle cx="64" cy="36" r="7"/><path d="M25 70V49q15-18 30 0v21M5 75V57q10-12 20 0M55 57q10-12 20 0v18"/>',
 'clock':'<circle cx="40" cy="46" r="31"/><path d="M40 24v24l19 12M34 7h12"/>',
 'chart':'<path d="M12 10v69h60M23 65V43h12v22M47 65V20h12v45M20 27l17-9 17 10 15-14"/>',
 'route':'<circle cx="18" cy="18" r="8"/><circle cx="62" cy="47" r="8"/><circle cx="18" cy="77" r="8"/><path d="M26 18h28q18 0 18 14M54 47H26Q8 47 8 62M18 26v43"/>'})
for s in stories:
 f=s['frames'][0]
 shift=''.join(f'<div class="shift-part" id="shift-{i}">{icon(k)}<div><small>{label}</small><strong>{esc(s["shift"][i])}</strong></div></div>' for i,(k,label) in enumerate([('clock','Constraint'),('robot','AI support'),('people','Human focus')]))
 output=D/s.get('output',s['slug']+'.html')
 shared=output.parent.resolve()==D.resolve()
 prefix='' if shared else '../working-with-ai/'
 other_heading={1:'Your perspective · Product Owner',2:'Same scene · Two viewpoints',3:'Same scene · Three viewpoints'}[len(s['roles'])]
 side=''
 if s.get('side_story'):
  side='<details class="side-story"><summary>Optional side story · What might the filter miss?</summary><div class="side-frames">'+''.join(f'<article id="side-frame-{i}"><span class="step">{i+1} / 3</span><h3>{esc(item["title"])}</h3><p>{esc(item["text"])}</p></article>' for i,item in enumerate(s['side_story']))+'</div><nav id="side-controls" class="controls" aria-label="Optional story controls" hidden><button id="side-previous" type="button">← Previous</button><span id="side-counter"></span><button id="side-next" type="button">Next →</button></nav></details>'
 funnel='<div id="funnel" class="funnel" aria-label="Idea exploration and fixed human-test capacity"></div>' if s.get('id')=='WAI-03-04' else ''
 objects=''.join(f'<div class="object" id="node-{i}">{icon(k)}<strong id="node-title-{i}">{esc(f["nodes"][i][0])}</strong><small id="node-detail-{i}">{esc(f["nodes"][i][1])}</small></div>' for i,k in enumerate([] if s.get('visual') in ('threat-map','capability-map','incident-timeline','dependency-map') else s.get('icons',['design','graph' if s['id']=='WAI-01' else 'review','question'])))
 renderers={'threat-map':render_threat_map,'capability-map':render_capabilities,'incident-timeline':render_timeline,'dependency-map':render_dependencies}
 board=renderers[s['visual']](s) if s.get('visual') in renderers else '<div class="workboard">'+objects+'</div>'+funnel
 views=''.join(f'<article class="view {key.lower()}"><div class="view-top">{icon("person")}<h3>{label}</h3></div><blockquote id="{key.lower()}-view">{esc(f[key.lower()])}</blockquote><p class="benefit"><strong>Benefit to aim for</strong>{esc(s["benefits"][key])}</p></article>' for key,label in [(key,labels[key]+' perspective') for key in s['roles']])
 other=stories[(stories.index(s)+1)%len(stories)]
 other_url='../'+str((D/other.get('output',other['slug']+'.html')).resolve().relative_to(R/'04_representation'))
 routes=''.join(f'<a href="../roles/{slugs[key]}.html#ai-heading">{esc(labels[key])} · Working with AI</a>' for key in s['roles'])
 def visual_text(frame):
  if s.get('visual')=='dependency-map':
   return '<p>'+esc('; '.join(s['graph_nodes'][i][0]+': '+v for i,v in enumerate(frame['dependency_statuses'])))+'</p>'
  if s.get('visual')=='capability-map':
   return '<p>'+esc('; '.join(s['capabilities'][i][0]+': '+status for i,status in enumerate(frame['component_statuses'])))+'</p>'
  if s.get('visual')=='incident-timeline':
   return '<p>'+esc('; '.join(' — '.join(event) for event in s['events']))+'</p><p>Phone request time and actual reading time remain unknown. Platform processing: 4 seconds; decision to handover: 18 minutes. Neither establishes cause.</p>'
  if s.get('visual')!='threat-map': return ''
  items=('Catalog → design: '+'; '.join(frame['catalog_panel'])+'; ') if frame.get('catalog_panel') else ''
  items+='; '.join(s['risks'][i][1]+': '+status for i,status in enumerate(frame['risk_statuses']) if status)
  if frame['chain']: items+='; Possible consequence: stolen session → unauthorized allocation → no equipment for emergency.'
  if frame['safeguards']: items+='; Proposed safeguards: stronger authentication and session protection; TLS peer validation and object authorization; request freshness and replay prevention.'
  if frame['residual']: items+='; Service identity, injection and availability remain under review. Test attack paths and recovery routes; Risk Owner decision is pending.'
  return '<p>'+esc(items)+'</p>'
 transcript=''.join(f'<li><strong>{esc(frame["title"])}</strong><p>{esc(frame["speaker"])}: {esc(frame["speech"])}</p><p>{"<br>".join(esc(labels[key])+": "+esc(frame[key.lower()]) for key in s["roles"])}</p><p>{esc(frame["move"])}</p>{visual_text(frame)}</li>' for frame in s['frames'])
 sources=''.join(f'<li><a href="../../01_working/raw-notes/{sid}.md">{sid}</a></li>' for sid in s['sources'])
 extra_style='<link rel="stylesheet" href="threat-map.css">' if s.get('visual')=='threat-map' else '<link rel="stylesheet" href="composition.css">' if s.get('visual') in ('capability-map','incident-timeline') else '<link rel="stylesheet" href="dependency.css">' if s.get('visual')=='dependency-map' else ''
 payload=json.dumps(s,ensure_ascii=False).replace('<','\\u003c')
 html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(s['title'])} — Working with AI</title><link rel="stylesheet" href="{prefix}shared.css">{extra_style}<script src="{prefix}shared.js" defer></script></head><body><header><span class="brand">AI-NATIVE SDLC</span><a href="../index.html">All roles</a></header><main><p class="eyebrow">Working with AI · {s['id']} · Shared picture story</p><h1>{esc(s['title'])}</h1><p class="intro">{esc(s['subtitle'])}</p><noscript><p>JavaScript is needed for frame controls. The complete <a href="#transcript">text version</a> is available below.</p></noscript><div class="shift-track" aria-label="How the work could change">{shift}</div><section class="stage" aria-label="Common scene"><div class="frame-heading"><h2 id="frame-title" aria-live="polite">{esc(f['title'])}</h2><span id="counter" class="step" aria-live="polite">1 / {len(s["frames"])}</span></div><div class="speech" id="speech">{icon('person','human-icon')}{icon('robot','robot-icon').replace('<svg ', '<svg hidden ')}<div><span class="speaker" id="speaker">{esc(f['speaker'])}</span><p id="speech-text">{esc(f['speech'])}</p></div></div>{board}</section><nav class="controls" aria-label="Picture story controls"><button id="previous" type="button">← Previous</button><div class="dots" id="dots" aria-label="Choose a frame"></div><button class="primary" id="next" type="button">Next →</button></nav><details class="explain"><summary>Inside this frame · {other_heading}</summary><p class="source-caption">Shared reference: {esc(s['source_label'])}</p><p class="move" id="move">{esc(f['move'])}</p><section class="view-grid {"single" if len(s["roles"])==1 else "triple" if len(s["roles"])==3 else ""}" aria-label="Parallel role perspectives">{views}</section></details>{side}<p class="quiet">Fictional equipment-service example · Intended benefits, not measured results · Arrow keys also work</p><section class="finish" id="finish" hidden><h2>In your organization</h2><p>{esc(s['question'])}</p><div class="routes"><a href="{other_url}">Next perspective on the work: {esc(other['kind'])} →</a><button id="restart" type="button">Start again</button></div></section><div class="routes">{routes}</div><details id="transcript"><summary>Read the story as text</summary><ol class="transcript">{transcript}</ol></details><details><summary>Sources and scope</summary><p>Dialogue, design details and the sequence are illustrative. AI support needs maintained context, inspectable evidence and suitable access. AI answers, comparisons and review findings do not replace human judgment or decision authority. Missing evidence and causal uncertainty remain explicit. These pages show possibilities, not a deployed assistant.</p><ul>{sources}</ul><a href="{prefix}README.md">Composition and verification</a></details></main><footer><span>A personal exploration</span><a href="../../README.md">Explore the repository</a></footer><script type="application/json" id="story-data">{payload}</script></body></html>'''
 output.write_text(html)
print(f'Rendered {len(stories)} shared interaction stories, {sum(len(s["frames"]) for s in stories)} frames.')
