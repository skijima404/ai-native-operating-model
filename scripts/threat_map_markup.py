"""Static, accessible scene markup for the fictional threat-model story."""
from html import escape

def render_threat_map(story):
    frame = story['frames'][0]
    def risks(start, end):
        return ''.join(f'<article class="risk-card" id="risk-{i}" {"hidden" if not frame["risk_statuses"][i] else ""}><span class="risk-kind">{escape(story["risks"][i][2])}</span><strong>{escape(story["risks"][i][1])}</strong><span class="risk-status" id="risk-status-{i}">{escape(frame["risk_statuses"][i])}</span></article>' for i in range(start,end))
    return f'''<div class="threat-map" id="threat-map">
<p class="protect"><span>PROTECT</span> Identity · Confidentiality and integrity · Authorized allocation · Availability</p>
<section class="catalog-match" id="catalog-match" hidden aria-label="Catalog to design matching"><p class="catalog-label">Threat Modeling Assistant · review Skills + Attack Case Catalog</p><div class="catalog-columns"><article><span>REFERENCE CASE</span><strong id="catalog-case"></strong></article><article><span>CONDITIONS × THIS DESIGN</span><strong id="catalog-condition"></strong></article><article><span>REVIEW RESULT / NEXT CHECK</span><strong id="catalog-result"></strong></article></div><small>Illustrative catalog content · No live retrieval or confirmed finding</small></section>
<div class="risk-orbit" aria-label="Risk questions around the flow">{risks(0,4)}</div>
<div class="system-flow" aria-label="The same system boundaries in every frame">
<article><svg viewBox="0 0 80 64" aria-hidden="true"><rect x="18" y="4" width="44" height="55" rx="5"/><path d="M27 19h26M27 30h26M27 41l7 7 18-15"/></svg><strong>Sign in / request</strong><span>User client</span><p class="safeguard" id="guard-0" hidden>Stronger authentication + session protection</p></article>
<span class="flow-arrow" aria-hidden="true">→</span>
<article><svg viewBox="0 0 80 64" aria-hidden="true"><rect x="8" y="12" width="64" height="42" rx="5"/><path d="m8 14 32 24 32-24"/></svg><strong>Allocation API</strong><span>Identity + authorization boundary</span><p class="safeguard" id="guard-1" hidden>Validate TLS peers + enforce object permissions</p></article>
<span class="flow-arrow" aria-hidden="true">→</span>
<article><svg viewBox="0 0 80 64" aria-hidden="true"><rect x="22" y="9" width="36" height="32" rx="4"/><path d="M8 49h20l12 8 14-8h18M32 9V3h16v6"/></svg><strong>Allocation service</strong><span>Service trust boundary</span><p class="safeguard" id="guard-2" hidden>Validate request freshness + prevent replay</p></article></div>
<div class="risk-orbit" aria-label="Further risk questions">{risks(4,8)}</div>
<div class="impact-chain" id="impact-chain" hidden><span class="chain-caption">POSSIBLE BUSINESS CONSEQUENCE</span><div><strong>Stolen session</strong><span aria-hidden="true">→</span><strong>Unauthorized allocation</strong><span aria-hidden="true">→</span><strong>No equipment for emergency</strong></div></div>
<div class="residual-risk" id="residual-risk" hidden><strong>Still to decide</strong><span>Service identity, injection and availability: still under review</span><small>Test attack paths · Check recovery routes · Risk Owner decides</small></div>
<p class="map-legend" id="map-legend">Human first model · Initial concerns, not a complete risk inventory</p>
</div>'''
