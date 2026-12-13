"""Validate the lightweight PEK graph and local navigation."""
import subprocess
import sys
from graphlib import TopologicalSorter
from notes import ROOT, RAW, TOKEN, index, read
import re
from record_rules import validate_record, validate_replacements

def require(ok, message):
    if not ok:
        raise SystemExit(message)

layers = {
    'raw_note': ('01_working/raw-notes', 'RN', None),
    'storyline': ('01_working/storylines', 'ST', None),
    'observation': ('02_analysis/observations', 'OBS', 'raw_note'),
    'hypothesis_episode': ('02_analysis/hypothesis-episodes', 'HYP', 'observation'),
    'pattern': ('02_analysis/patterns', 'PAT', 'hypothesis_episode'),
    'artifact': ('03_artifacts', 'ART', 'pattern'),
    'representation': ('04_representation', 'REP', 'artifact'),
}
nodes = {}
for folder in ('01_working','02_analysis','03_artifacts','04_representation'):
    for p in (ROOT / folder).rglob('*.md'):
        if p.name == 'README.md' and p.parent != ROOT/'04_representation' and not p.read_text().startswith('---\n'):
            continue
        if p == ROOT/'04_representation/references.md':
            continue
        require(p.read_text().startswith('---\n'), f'Missing metadata: {p}')
        m, body = read(p)
        k, kind = m['id'], m['type']
        path, prefix, parent = layers[kind]
        require(ROOT/path in p.parents and body.strip(), p)
        require(k not in nodes and re.fullmatch(prefix+'-'+TOKEN,k), f'Invalid or duplicate ID: {k}')
        require(isinstance(m['tags'],list) and m['tags'] and all(re.fullmatch(TOKEN,t) for t in m['tags']), k)
        require(isinstance(m['relations'],list), k)
        if prefix in ('RN','OBS','HYP','PAT'):
            require(p.stem == k and re.fullmatch(prefix+r'-\d{8}-\d{6}-'+TOKEN,k), p)
        if prefix == 'RN':
            from datetime import datetime
            dt = datetime.fromisoformat(str(m['created_at']))
            require(dt.tzinfo and k.startswith(f'RN-{dt:%Y%m%d-%H%M%S}-'), k)
        else:
            require(m.get('status'), k)
        if prefix == 'REP':
            entry = (p.parent/m['entry']).resolve()
            require(ROOT/folder in entry.parents and entry.is_file(), k)
        try:
            validate_record(m)
        except ValueError as error:
            raise SystemExit(f"{k}: {error}") from error
        nodes[k] = m

graph = TopologicalSorter()
for k,m in nodes.items():
    kind = m['type']
    parent = layers[kind][2]
    role = {'artifact':'adopted_from','representation':'renders'}.get(kind,'derived_from')
    sources = set()
    for link in m['relations']:
        r,t = link['type'],link['target']
        require(t in nodes and t != k, f'{k}: invalid target {t}')
        require(r in 'derived_from adopted_from renders corrects supersedes superseded_by references supports challenges'.split(), k)
        if r in ('renders','adopted_from'):
            require(role == r, k)
        if r in ('derived_from','adopted_from','renders','supersedes'):
            graph.add(k,t)
        if r == role:
            sources.add(t)
    if parent:
        require(sources, f'{k}: missing {role}')
        types = {nodes[t]['type'] for t in sources}
        require(parent in types or m.get('skip_reason'), f'{k}: explain skipped step')
    if kind == 'pattern' and len([t for t in sources if nodes[t]['type']=='hypothesis_episode']) < 2:
        require(m['status'] in ('proposed','superseded','rejected'), k)
    if kind == 'artifact':
        require(all(m.get(x) for x in ('decision','scope','limits','revisit')), k)
        require(types <= {'observation','hypothesis_episode','pattern'}, k)
    if kind == 'representation':
        require(all(nodes[t]['type']=='artifact' and nodes[t]['status']=='accepted' for t in sources), k)
validate_replacements(nodes)
graph.prepare()
require((RAW/'README.md').read_text()==index(), 'Refresh the note index with python3 scripts/notes.py')
subprocess.run([sys.executable,str(ROOT/'scripts/check_links.py')],check=True)
print(f'Validated {len(nodes)} records.')
