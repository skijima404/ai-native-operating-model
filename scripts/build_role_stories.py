"""Render source-linked fictional role flipbooks; no runtime JSON fetch."""
from pathlib import Path
from html import escape as esc
import json
R=Path(__file__).resolve().parents[1]
D=R/'04_representation/role-stories'
stories=json.loads((D/'stories.json').read_text())
icons={
'paper':'<rect x="14" y="8" width="36" height="48" rx="4"/><path d="M22 22h20M22 32h20M22 42h12"/>',
'people':'<circle cx="22" cy="20" r="8"/><circle cx="45" cy="24" r="7"/><path d="M8 54V42a14 14 0 0 1 28 0v12M38 40a12 12 0 0 1 19 10v4"/>',
'box':'<rect x="8" y="10" width="48" height="36" rx="5"/><path d="M23 57h18M32 46v11M8 20h48"/>',
'link':'<circle cx="14" cy="18" r="8"/><circle cx="49" cy="18" r="8"/><circle cx="32" cy="49" r="8"/><path d="M22 18h19M18 25l10 17M45 25L36 42"/>',
'shield':'<path d="M32 6l22 9v18c0 12-14 22-22 26-8-4-22-14-22-26V15Z"/><path d="M20 32l9 9 16-20"/>',
'chart':'<path d="M10 8v47h46M18 42l12-16 12 9 13-20"/>',
'data':'<ellipse cx="32" cy="14" rx="22" ry="8"/><path d="M10 14v36c0 10 44 10 44 0V14M10 32c0 10 44 10 44 0"/>',
'bulb':'<path d="M23 43c0-9-12-12-10-24 4-20 34-20 38 0 2 12-10 15-10 24ZM24 49h16M27 55h10"/>'}
roleicons={'PO':['people','bulb','chart'],'BO':['people','chart','bulb'],'VA':['paper','people','link'],'FIELD':['box','people','paper'],'EA':['bulb','data','chart'],'SA':['link','chart','data'],'SEC':['paper','shield','people'],'PLAT':['bulb','box','link'],'DEV':['box','shield','people'],'OPS':['chart','data','link']}
def icon(k):return '<svg viewBox="0 0 64 64" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'+icons[k]+'</g></svg>'
human='<svg viewBox="0 0 80 110" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"><circle cx="40" cy="19" r="13"/><path d="M40 32v40M40 45L14 63M40 45l26-13M40 72L20 102M40 72l22 30"/></g></svg>'
robot='<svg viewBox="0 0 80 110" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"><path d="M40 17V8"/><circle cx="40" cy="5" r="3"/><rect x="17" y="17" width="46" height="38" rx="10"/><path d="M28 32h3m18 0h3M30 44h20M40 55v20M40 63L14 75M40 63l26-12M40 75L22 102M40 75l20 27"/></g></svg>'
for s in stories:
 assert len(s['frames'])==6
 objects=''.join(f'<div id="node-{i}" class="object">{icon(k)}<span id="node-label-{i}"></span></div>' for i,k in enumerate(roleicons[s['role']]))
 sources=''.join(f'<li><a href="../../{x["path"]}">{esc(x["id"])}</a></li>' for x in s['sources'])
 data=json.dumps(s,ensure_ascii=False).replace('<','\\u003c')
 html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(s['title'])} — Picture story</title><link rel="stylesheet" href="story.css"><script src="story.js" defer></script></head><body><header><span class="brand">AI-NATIVE SDLC</span><a href="../roles/{s['slug']}.html">{esc(s['human'])} overview</a></header><main><p class="eyebrow">A personal exploration · {esc(s['human'])}</p><h1>{esc(s['title'])}</h1><p class="goal"><strong>Outcome in view:</strong> {esc(s['goal'])}</p><noscript><p>This flipbook needs JavaScript. <a href="../catalog/{s['case'].lower()}.html">Read the use case instead.</a></p></noscript><section class="stage" aria-label="Picture story"><div aria-live="polite" aria-atomic="true"><h2 class="frame-title" id="frame-title"></h2></div><div class="scene"><div class="actor" id="human">{human}<span id="human-name"></span></div><div class="workspace"><div id="speech" class="speech"><span class="speaker" id="speaker"></span><p id="speech-text"></p></div><div class="objects">{objects}</div></div><div id="ai" class="actor ai">{robot}<span>AI support</span></div></div><p class="handoff"><strong>What moves forward</strong><span id="handoff-text"></span></p></section><nav class="controls" aria-label="Story controls"><button type="button" id="previous">← Previous</button><div class="progress" id="progress" aria-label="Choose a frame"></div><button type="button" class="primary" id="next">Next →</button></nav><p id="counter" class="counter" aria-live="polite"></p><section class="finish" id="finish" hidden><h2>In your organization</h2><p>{esc(s['question'])}</p><a href="../roles/{s['slug']}.html">Back to this role</a><a href="../catalog/{s['case'].lower()}.html">Explore the use case</a><button type="button" id="restart">Start again</button></section><details><summary>Sources and scope</summary><p>A fictional shared-equipment scenario. Dialogue and decisions illustrate proposals, not completed trials or measured outcomes. Specific authority, controls and evidence thresholds belong to each organization.</p><ul>{sources}</ul><a href="README.md">About these picture stories</a></details></main><footer><a href="../index.html">All roles</a><span>Previous / Next · Arrow keys · 6 frames</span></footer><script type="application/json" id="story-data">{data}</script></body></html>'''
 (D/f'{s["slug"]}.html').write_text(html)
print(f'Rendered {len(stories)} role flipbooks.')
