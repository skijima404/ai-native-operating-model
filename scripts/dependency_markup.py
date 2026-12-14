"""Fictional dependency graph with persistent layout and explicit status text."""
from html import escape as e

def render_dependencies(story):
    positions=[(20,175),(305,35),(305,310),(590,20),(590,330),(590,175),(20,355)]
    edges=[]
    for i,(a,b) in enumerate(story['graph_edges']):
        ax,ay=positions[a];bx,by=positions[b]
        edges.append(f'<path id="dep-edge-{i}" class="dep-edge" d="M{ax+220} {ay+43} C{ax+255} {ay+43} {bx-40} {by+43} {bx} {by+43}" marker-end="url(#dep-arrow)"/>')
    nodes=[]
    for i,((title,owner),(x,y)) in enumerate(zip(story['graph_nodes'],positions)):
        status=story['frames'][0]['dependency_statuses'][i]
        nodes.append(f'<g id="dep-node-{i}" class="dep-node {"changed" if i==0 else ""}" transform="translate({x} {y})"><rect width="220" height="86" rx="12"/><text x="12" y="25" class="dep-title">{e(title)}</text><text x="12" y="46" class="dep-owner">{e(owner)}</text><text x="12" y="70" id="dep-status-{i}" class="dep-status">{e(status)}</text></g>')
    return f'''<div class="dependency-map"><p class="dependency-change">Proposed event change: <code>allocationRef</code> → <code>decisionId</code></p><div class="graph-scroll" tabindex="0" role="region" aria-label="Dependency diagram; scroll horizontally on narrow screens"><svg viewBox="0 0 835 460" role="img" aria-labelledby="dep-title dep-description"><title id="dep-title">Potential propagation of one event contract change</title><desc id="dep-description">Arrows follow possible downstream impact, not network traffic. Notification consumers include a staff application and an owner-unknown legacy consumer. A reporting adapter feeds an audit report. Identity has no dependency shown in this example. Current statuses are repeated below.</desc><defs><marker id="dep-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#859c90"/></marker></defs>{''.join(edges)}{''.join(nodes)}</svg></div><p class="dependency-legend">Blue: candidate / verify · Green: checked path · Orange: unresolved · Gray: not examined or no change shown</p><p id="dependency-summary" class="dependency-summary" aria-live="polite">Allocation event: Changed. Other nodes: Not examined.</p><div class="dependency-contacts" id="dependency-contacts" hidden><article><strong>Messaging team</strong><span>Check old/new event handling.</span></article><article><strong>Frontend team</strong><span>Check the displayed decision ID.</span></article><article><strong>Platform contact</strong><span>Find the legacy consumer’s owner.</span></article></div><p class="dependency-note">Illustrative dependencies · Reachability is a review candidate, not proof of impact · Missing links remain possible</p></div>'''
