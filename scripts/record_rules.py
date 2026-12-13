"""Structural promotion rules; these do not verify meaning or evidence quality."""
from datetime import date

BASES = set('recorded_statement practitioner_experience case_recollection external_research direct_observation explicit_validation reasoned_synthesis'.split())
ANALYSIS = {'observation', 'hypothesis_episode', 'pattern'}

def validate_record(m):
    kind = m['type']
    states = {
        'storyline': {'draft', 'proposed', 'rejected', 'superseded'},
        'artifact': {'draft', 'accepted', 'rejected', 'superseded'},
        'representation': {'prototype', 'draft', 'accepted', 'rejected', 'superseded'},
    }
    if kind in ANALYSIS:
        states[kind] = {'draft', 'proposed', 'rejected', 'superseded'}
        basis = m.get('knowledge_basis')
        if not isinstance(basis, list) or not basis or any(x not in BASES for x in basis):
            raise ValueError('Analysis requires supported knowledge_basis values')
    if kind in states and m.get('status') not in states[kind]:
        raise ValueError('Invalid lifecycle status')
    if kind == 'hypothesis_episode':
        for field, allowed in {
            'approach': {'not_selected', 'experiment', 'research', 'interview'},
            'result': {'not_tested', 'supports', 'challenges', 'inconclusive'},
            'disposition': {'not_decided', 'proceed', 'revise', 'validate_further', 'stop_for_current_scope'},
        }.items():
            if m.get(field) not in allowed:
                raise ValueError('Invalid or missing ' + field)
        if m['result'] != 'not_tested' and m['approach'] == 'not_selected':
            raise ValueError('Completed learning requires an approach')
    if m.get('status') in {'rejected', 'superseded'}:
        if not m.get('change_reason'):
            raise ValueError('State change requires a reason')
        date.fromisoformat(str(m.get('changed_at')))
    for relation in m['relations']:
        if relation['type'] in {'supports', 'challenges', 'corrects', 'supersedes'}:
            note = m.get('relation_notes', {}).get(relation['target'])
            if not isinstance(note, str) or not note.strip():
                raise ValueError('Relation requires a scoped explanation')

def validate_replacements(nodes):
    for key, node in nodes.items():
        for relation in node['relations']:
            role, target = relation['type'], relation['target']
            if role not in {'supersedes', 'superseded_by'}:
                continue
            inverse = 'superseded_by' if role == 'supersedes' else 'supersedes'
            if {'type': inverse, 'target': key} not in nodes[target]['relations']:
                raise ValueError('Replacement links must be reciprocal')
            old = nodes[target] if role == 'supersedes' else node
            if old.get('status') != 'superseded':
                raise ValueError('Replaced record must be superseded')
        if node.get('status') == 'superseded' and not any(r['type'] == 'superseded_by' for r in node['relations']):
            raise ValueError('Superseded record requires successor')
