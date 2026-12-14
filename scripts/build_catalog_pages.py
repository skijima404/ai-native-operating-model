"""Render static catalog navigation. Run after changing catalog.json; no browser fetch required."""
from pathlib import Path
import json
from html import escape as esc

ROOT = Path(__file__).resolve().parents[1]
REP = ROOT / '04_representation'
data = json.loads((REP / 'catalog/catalog.json').read_text())
roles = {r['id']: r for r in data['roles']}
cases = {c['id']: c for c in data['use_cases']}
stories = json.loads((REP / 'role-stories/stories.json').read_text())
stories_by_role = {story['role']: story for story in stories}
story_count = 4 + len(stories)
interactions = json.loads((REP / 'working-with-ai/stories.json').read_text())
changes = json.loads((REP / 'roles/changes.json').read_text())['roles']
missions = json.loads((REP / 'roles/missions.json').read_text())['roles']
slugs = dict(BO='business-owner', VA='value-architect', PO='po', FIELD='field-users', EA='enterprise-architect', SA='solution-architect', SEC='security', PLAT='platform', DEV='development-qa', OPS='operations-sre')
labels = dict(BO='Business Owner', VA='Change Agent', PO='Product Owner', FIELD='Field staff / Users', EA='Enterprise Architect', SA='Solution / System Architect', SEC='Security / Risk Owner', PLAT='Platform Team', DEV='Development / QA', OPS='Operations / SRE')
status = dict(visual_prototype='Picture story available', working_concept='Working concept', validation_proposal='Proposed check · not run')
css = '''*{box-sizing:border-box}body{margin:0;background:#f3f7f4;color:#163d34;font:17px/1.55 system-ui,sans-serif}a{color:#235bc4}a:focus-visible,summary:focus-visible{outline:3px solid #2863dc;outline-offset:5px}header,main,footer{max-width:1200px;margin:auto;padding:24px 30px}header,footer{display:flex;justify-content:space-between;gap:20px;font-size:14px}header{border-bottom:1px solid #d5e2d9}.brand{font-weight:750;letter-spacing:.08em}main{padding-top:40px}h1{font-size:clamp(36px,5.5vw,68px);line-height:1.08;letter-spacing:-.045em;max-width:950px;margin:18px 0 24px}h2{font-size:28px;line-height:1.2}h3{font-size:23px;line-height:1.25;margin:14px 0}.subtitle{font-size:21px;max-width:850px;color:#526e5e}.eyebrow,.meta{font-size:13px;letter-spacing:.04em;color:#526e5e}.eyebrow{text-transform:uppercase;color:#2863dc}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin:24px 0 40px}.card{display:block;background:white;border:1px solid #d0e0d5;border-radius:20px;padding:24px;color:inherit;text-decoration:none}.card:hover{border-color:#2863dc}.card p{color:#526e5e}.card .open{color:#235bc4;font-weight:650;font-size:15px}.badge{display:inline-block;border-radius:20px;background:#e7f0e9;padding:5px 11px;font-size:13px;margin:0 8px 8px 0}.ai{background:#edf2fc;border-radius:12px;padding:18px;color:#234b9d}.human{background:#e7f0e9;border-radius:12px;padding:18px}.flow{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:30px 0}.flow h2{font-size:22px;margin-top:0}.handoff{padding:24px;border-left:4px solid #165d47;background:white;margin:24px 0}.handoff h2{margin:0 0 10px;font-size:22px}details{border-top:1px solid #d5e2d9;margin:24px 0;padding-top:20px}summary{cursor:pointer;font-weight:650}li{margin:10px 0}nav{font-size:15px}.rolelinks{display:flex;flex-wrap:wrap;gap:10px}.rolelinks a{padding:8px 14px;background:white;border:1px solid #d0e0d5;border-radius:20px;text-decoration:none}.button{display:inline-block;background:#165d47;color:white;padding:12px 20px;border-radius:12px;text-decoration:none}.note{color:#61776b;font-size:14px}.mark{display:grid;place-items:center;width:46px;height:46px;background:#e7f0e9;border-radius:14px;font-weight:750;color:#165d47}footer{border-top:1px solid #d5e2d9;margin-top:30px}@media(max-width:650px){header,main,footer{padding:20px}.grid,.flow{grid-template-columns:1fr}.card{padding:20px}h1{font-size:40px}.subtitle{font-size:19px}header{flex-wrap:wrap}}'''
(REP/'catalog/catalog.css').write_text(css+'\n')
def page(title,body,depth=1):
    prefix='../' if depth else ''
    credit = 'A personal exploration · Intended benefits, not measured outcomes' if depth else 'Text &amp; diagrams © Sachiko Kijima · <a rel="license" href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} — What if we worked like this?</title><link rel="stylesheet" href="{prefix}catalog/catalog.css"></head><body><header><span class="brand">AI-NATIVE SDLC</span><a href="{prefix}index.html">All roles</a></header><main>{body}</main><footer><span>{credit}</span><a href="{prefix}../README.md">Explore the repository</a><a href="{prefix}roles/catalog-navigation.md">Sources &amp; scope</a></footer></body></html>'''
def card(c):
    return f'''<a class="card" href="../catalog/{c['id'].lower()}.html"><span class="meta">{c['id']} · {esc(c['stage'])}</span><h3>{esc(c['title'])}</h3><span class="badge">{status[c['status']]}</span><p>{esc(c['goal'])}</p><span class="open">Explore this use case →</span></a>'''
def mission_section(key):
    record = missions[key]
    items = ''.join(f'<li id="{m["id"]}"><span class="mission-number" aria-hidden="true">0{i+1}</span><h3>{esc(m["title"])}</h3><p>{esc(m["description"])}</p></li>' for i,m in enumerate(record['missions']))
    return '<section class="role-missions" aria-labelledby="mission-heading"><h2 id="mission-heading">Your mission</h2><p class="mission-framing">'+esc(record['framing'])+'</p><ol class="mission-grid">'+items+'</ol><p class="mission-note">Role purposes in this exploration · Responsibilities and authority vary by organization.</p></section>'

def featured_story(key):
    story = stories_by_role.get(key)
    if story:
        content=f'<div class="featured-story"><p class="eyebrow">Role story · 6 frames</p><h3>{esc(story["title"])}</h3><p>{esc(story["goal"])}</p><a class="button" href="../role-stories/{story["slug"]}.html">Open the role story →</a></div>'
    else:
        content='<p class="coverage-note">A dedicated story following the PO through decisions and handoffs is still to come.</p>'
    return '<section aria-labelledby="flow-heading"><h2 id="flow-heading">Your role in the flow</h2><p>Who you work with, what you decide and what moves to the next person.</p>'+content+'</section>'

def ai_section(key):
    shift=changes[key]
    content='<div class="role-change"><p class="eyebrow">What could change in your work</p><h3>'+esc(shift['headline'])+'</h3><dl>'+''.join('<div><dt>'+label+'</dt><dd>'+esc(shift[field])+'</dd></div>' for field,label in [('constraint','Where effort goes'),('change','What AI can change'),('human_focus','Where people focus next')])+'</dl><p class="role-change-note">A possible shift to explore; your starting point may differ.</p></div>'

    if key == 'PO':
        content+='<p>What do you want to achieve? Choose a situation to see how AI can help you move toward an outcome.</p>'
    cards=[]
    for interaction in interactions:
        if key not in interaction['roles']:
            continue
        left=key
        right='/'.join(r for r in interaction['roles'] if r!=key) if len(interaction['roles'])>1 else 'Goal'
        story_url='../'+str((REP/'working-with-ai'/interaction.get('output',interaction['slug']+'.html')).resolve().relative_to(REP))
        preview=f'<svg viewBox="0 0 300 110" aria-hidden="true"><g fill="none" stroke="#79a18b" stroke-width="3"><path d="M55 55H130M170 55h75"/><circle cx="55" cy="55" r="24"/><circle cx="150" cy="55" r="24"/><circle cx="245" cy="55" r="24"/></g><text x="55" y="61" text-anchor="middle" fill="#165d47" font-size="15">{left}</text><text x="150" y="61" text-anchor="middle" fill="#2863dc" font-size="15">AI</text><text x="245" y="61" text-anchor="middle" fill="#165d47" font-size="15">{right}</text></svg>'
        cards.append(f'<a class="card interaction-card" href="{story_url}">{preview}<span class="meta">{interaction["id"]} · Shared story · {len(interaction["frames"])} frames</span><h3>{esc(interaction["cards"][key])}</h3><p>{esc(interaction["benefits"][key])}</p><span class="open">Explore the story →</span></a>')
    if cards:
        content+='<p>Shared scenes, with the benefits for each role side by side.</p><div class="grid">'+''.join(cards)+'</div>'
    if not content:
        content='<p class="coverage-note">Dedicated AI-interaction stories for this role are still to come. They will show the exchange with AI, your judgment and the intended benefit for your work.</p>'
    return '<section aria-labelledby="ai-heading"><h2 id="ai-heading">Working with AI</h2>'+content+'</section>'

for key,r in roles.items():
    purpose = 'Connect the purpose, people and learning needed to move change forward.' if key == 'VA' else r['purpose']
    body=f'<nav><a href="../index.html">All roles</a> / {esc(labels[key])}</nav><p class="eyebrow">Explore through your role</p><h1>{esc(labels[key])}</h1><p class="subtitle">{esc(purpose)}</p>'+mission_section(key)+featured_story(key)+ai_section(key)
    (REP/'roles'/f'{slugs[key]}.html').write_text(page(labels[key],body))
for c in cases.values():
    roleids=c['lead_role_views']+c['collaborating_role_views']
    links=''.join(f'<a href="../roles/{slugs[k]}.html">{esc(labels[k])}</a>' for k in roleids)
    picture=''
    if c['prototype']:
        url='../'+c['prototype'].removeprefix('04_representation/')
        picture=f'<p><a class="button" href="{url}">Open the picture story →</a></p><p class="note">A fictional illustration with a link back to its role overview.</p>'
    additional=[story for story in stories if story['case']==c['id'] and c['prototype'] != f"04_representation/role-stories/{story['slug']}.html"]
    if additional:
        picture += '<p>Another role perspective: ' + ' · '.join(f'<a href="../role-stories/{story["slug"]}.html">{esc(story["human"])}</a>' for story in additional) + '</p>'
    editorial= '<p class="note">This AI application is an editorial extension of the source proposal.</p>' if c['ai_support_basis'].startswith('editorial') else ''
    sources=''.join(f'<li><a href="../../{s["path"]}">{esc(s["id"])}</a></li>' for s in c['sources'])
    related=''.join(f'<li><a href="{x.lower()}.html">{esc(cases[x]["title"])}</a></li>' for x in c['related_cases'])
    side='<p class="note">Rejected-option sampling remains an optional Discovery side story; no fixed test-slot allocation is prescribed.</p>' if c['id']=='UC-019' else ''
    body=f'''<nav><a href="../index.html">All roles</a> / {c['id']}</nav><p class="eyebrow">{esc(c['stage'])} · {c['id']}</p><h1>{esc(c['title'])}</h1><span class="badge">{status[c['status']]}</span><p class="subtitle">{esc(c['goal'])}</p>{picture}<div class="flow"><section class="ai"><h2>AI can help</h2><p>{esc(c['ai_support'])}</p>{editorial}</section><section class="human"><h2>People decide</h2><p>{esc(c['human_judgment'])}</p></section></div><section class="handoff"><h2>What passes to the next person?</h2><p>{esc(c['handoff'])}</p></section><section><h2>In your organization</h2><p>{esc(c['organization_question'])}</p>{side}</section><section><h2>Explore through the people involved</h2><div class="rolelinks">{links}</div></section><details><summary>Related use cases</summary><ul>{related}</ul></details><details><summary>Sources and proposal status</summary><p>Catalog entries are working proposals. A picture story is a narrative prototype; a proposed check has not been run.</p><ul>{sources}</ul><a href="README.md#{c['id'].lower()}">Read the catalog record</a></details>'''
    (REP/'catalog'/f'{c["id"].lower()}.html').write_text(page(c['title'],body))
order=['PO','BO','VA','FIELD','EA','SA','SEC','PLAT','DEV','OPS']
# Editorial phase grouping of existing catalog stages, not new role assignments.
phase_groups = [
    ('discover', 'Frame & discover', ['Frame', 'Discover']),
    ('plan', 'Plan & agree', ['Plan', 'Agree']),
    ('design', 'Design', ['Design']),
    ('build', 'Build & verify', ['Build', 'Review', 'Verify']),
    ('deliver', 'Deliver', ['Deliver']),
    ('operate', 'Operate', ['Operate']),
    ('learn', 'Learn', ['Learn']),
    ('across', 'Across phases', ['Enable', 'Govern', 'Handoff check', 'Validation proposal']),
]
map_css = """.phase-overview{margin:48px 0 56px}.phase-overview h2{margin-bottom:10px}.phase-scroll{overflow:auto;border:1px solid #d0e0d5;border-radius:18px;background:white;margin-top:20px}.phase-table{border-collapse:separate;border-spacing:0;width:100%;min-width:1060px;table-layout:fixed;font-size:13px}.phase-table th,.phase-table td{padding:12px 8px;border-bottom:1px solid #e4ece6;vertical-align:top;text-align:center}.phase-table thead th{background:#e7f0e9;height:64px;vertical-align:middle}.phase-table th:first-child{width:190px;position:sticky;left:0;background:#f3f7f4;text-align:left;z-index:1}.phase-table th a{color:#163d34;text-decoration:none}.phase-table tbody tr:last-child>*{border-bottom:0}.phase-table td:last-child,.phase-table thead th:last-child{border-left:2px dashed #c4d6ca;background:#f5f7fc}.phase-table details{border:0;margin:0;padding:0}.phase-table summary{list-style:none;border-radius:9px;padding:8px 2px;color:#235bc4;background:#edf2fc;min-height:40px}.phase-table summary::-webkit-details-marker{display:none}.phase-table .leading summary{background:#dcece3;color:#165d47}.phase-table summary:hover{outline:2px solid currentColor}.phase-table details[open]{min-width:0}.phase-table ul{padding:0;list-style:none;text-align:left;overflow-wrap:anywhere}.phase-table li{padding:8px 0;border-bottom:1px solid #d5e2d9}.phase-table .empty{display:block;padding-top:8px;color:#92a59a}.phase-legend{display:flex;gap:18px;flex-wrap:wrap;font-size:14px;color:#526e5e}.phase-loop{border-bottom:2px solid #92b6a1;border-left:2px solid #92b6a1;border-radius:0 0 0 15px;padding:12px 20px;margin:0 20px;color:#165d47;font-size:15px}.phase-note{font-size:14px;color:#526e5e;max-width:900px}@media(max-width:650px){.phase-table th:first-child{width:150px}.phase-overview{margin:32px 0}.phase-loop{margin:0 8px}}"""
css += map_css
css += '.interaction-card svg{display:block;width:100%;height:110px;margin-bottom:12px}.interaction-card h3{font-size:23px}'
css += '.phase-mark{display:block;padding:8px;border-radius:9px;font-size:21px;color:#2863dc;background:#edf2fc}.phase-mark.leading{color:#165d47;background:#dcece3}.coverage-note{color:#61776b;padding:18px;border-left:3px solid #b8d2c3;background:#edf3ee;margin:20px 0 32px}.grid[aria-label="PO use cases"] a{background:white;border:1px solid #d0e0d5;border-radius:20px;overflow:hidden;color:inherit;text-decoration:none}.grid[aria-label="PO use cases"] .art{background:#edf4ef;padding:12px}.grid[aria-label="PO use cases"] svg{width:100%;height:140px;display:block}.grid[aria-label="PO use cases"] .copy{padding:22px}.grid[aria-label="PO use cases"] .meta{display:flex;justify-content:space-between}.grid[aria-label="PO use cases"] h3{font-size:23px}.capability{background:#edf2fc;padding:12px;border-radius:10px;color:#234b9d;font-size:16px}.capability strong{display:block}.together{font-size:14px}.open{color:#165d47;font-size:14px;font-weight:700}main>section{margin-bottom:32px}footer{flex-wrap:wrap}'
css += '.role-missions{margin:26px 0 32px}.role-missions h2{font-size:25px;margin:0 0 10px}.mission-framing{max-width:880px;color:#526e5e;font-size:18px}.mission-grid{list-style:none;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin:20px 0 12px}.mission-grid li{border-top:3px solid #8eb7a0;padding:14px 4px 0;margin:0}.mission-number{font-size:13px;color:#61776b}.mission-grid h3{font-size:20px;margin:6px 0 10px}.mission-grid p{font-size:16px;color:#526e5e;margin:0}.mission-note{font-size:13px;color:#61776b}@media(max-width:700px){.mission-grid{grid-template-columns:1fr;gap:20px}.mission-framing{font-size:17px}}'
css += '.featured-story{background:#e7f0e9;border:1px solid #b8d2c3;border-radius:20px;padding:24px;margin:28px 0 36px}.featured-story h2{margin:8px 0}.featured-story p{max-width:750px}'
css += """.landing h1{font-size:clamp(32px,4vw,48px);margin:12px 0}.landing>.subtitle{font-size:18px;margin:12px 0;max-width:900px}.landing .phase-overview{margin:28px 0 30px}.landing .phase-table th,.landing .phase-table td{padding:7px 8px}.landing .phase-table thead th{height:52px}.role-shortcuts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:18px 0 24px}.role-shortcut{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:48px;padding:12px 16px;border:1px solid #d0e0d5;border-radius:12px;background:white;color:#163d34;text-decoration:none;font-size:15px}.role-shortcut:hover{border-color:#2863dc;background:#edf2fc}.map-explanation{font-size:14px;color:#526e5e}.landing h2{font-size:25px}@media(max-width:800px){.role-shortcuts{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:480px){.role-shortcuts{grid-template-columns:1fr}.landing h1{font-size:34px}}"""
(REP/'catalog/catalog.css').write_text(css+'\n')

def phase_map():
    heading=''.join(f'<th scope="col">{esc(title)}</th>' for _,title,_ in phase_groups)
    rows=[]
    for key in order:
        cells=[]
        for phase,title,tokens in phase_groups:
            matching=[c for c in cases.values() if key in c['lead_role_views']+c['collaborating_role_views'] and set(c['stage'].split(' / ')) & set(tokens)]
            if not matching:
                cells.append('<td><span class="empty" aria-label="No case mapped">—</span></td>')
                continue
            lead=any(key in c['lead_role_views'] for c in matching)
            mark='●' if lead else '○'
            kind='Role focus included' if lead else 'Collaboration'
            cells.append(f'<td><span class="phase-mark {"leading" if lead else "collaborating"}" role="img" aria-label="{esc(kind)}">{mark}</span></td>')
        rows.append(f'<tr><th scope="row"><a href="roles/{slugs[key]}.html">{esc(labels[key])}</a></th>'+''.join(cells)+'</tr>')
    return '<section class="phase-overview" aria-labelledby="phase-heading"><p class="eyebrow">See the work across roles</p><h2 id="phase-heading">Who is involved, and when?</h2><p class="phase-note">Choose a role name to explore its mission and work. Roles overlap, and learning can change an earlier decision.</p><div class="phase-legend"><span>● Role focus included</span><span>○ Collaboration</span><span>— No case mapped yet</span></div><div class="phase-scroll" tabindex="0" role="region" aria-label="Role and phase map; scroll horizontally on smaller screens"><table class="phase-table"><thead><tr><th scope="col">Role / phase</th>'+heading+'</tr></thead><tbody>'+''.join(rows)+'</tbody></table></div><p class="phase-loop">↶ Learning returns to discovery, plans and design.</p><details class="map-explanation"><summary>How to read this map</summary><p>A view of this exploration, not a staffing plan. Activities can happen in parallel. Across phases includes enabling work, governance and proposed checks. Empty cells do not imply that a role is absent.</p></details></section>'

body='<p class="eyebrow">A personal exploration · In progress</p><h1>What if we worked like this?</h1><p class="subtitle">A personal exploration of AI-native software delivery—from the first idea to learning in production.</p><section aria-labelledby="overall-heading"><h2 id="overall-heading">Overall Idea</h2><p>Stay focused on outcomes. See how purpose, decisions and evidence connect across the work.</p><a href="overview/index.html">See the overall idea →</a></section>'+phase_map()+'<section aria-labelledby="about-heading"><h2 id="about-heading">About this exploration</h2><p class="note">An evolving personal exploration, not a prescribed framework or proven outcomes. Scenarios are fictional; benefits are intended. Responsibilities, decision authority and practical processes depend on your organization.</p><h3>Take it, try it, make it yours.</h3><p>Feel free to adapt these ideas to your own organization. If you try them, I’d love to hear what worked, what didn’t, and what you learned.</p><a href="https://github.com/skijima404/ai-native-operating-model/discussions">Share your feedback on GitHub ↗</a></section>'
(REP/'index.html').write_text(page('Choose your role','<div class="landing">'+body+'</div>',0))
print('Rendered three-part landing and role pages; retained repository catalog pages.')

with (REP/'catalog/catalog.css').open('a') as stylesheet:
    stylesheet.write("""
.role-change{border-left:4px solid #165d47;border-radius:0 14px 14px 0;background:#e8f1eb;padding:20px 24px;margin:20px 0}.role-change h3{font-size:24px;max-width:850px;margin:6px 0 16px}.role-change .eyebrow{color:#526e5e;margin:0}.role-change dl{margin:0}.role-change dl>div{display:grid;grid-template-columns:175px minmax(0,1fr);gap:16px;padding:10px 0;border-top:1px solid #ccded2}.role-change dt{font-size:13px;font-weight:700;color:#165d47}.role-change dd{font-size:15px;margin:0;max-width:780px}.role-change dl>div:nth-child(2) dt{color:#2863dc}.role-change-note{font-size:12px;color:#61776b;margin:12px 0 0}@media(max-width:650px){.role-change{padding:18px}.role-change dl>div{grid-template-columns:1fr;gap:4px}.role-change h3{font-size:22px}}
""")
