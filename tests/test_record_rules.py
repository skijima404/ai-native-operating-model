"""Validation-only fixtures; never used as production content."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from record_rules import validate_record, validate_replacements

class RulesTest(unittest.TestCase):
    def episode(self, **changes):
        return dict(type='hypothesis_episode', status='proposed', knowledge_basis=['practitioner_experience'], relations=[], approach='not_selected', result='not_tested', disposition='not_decided', **changes)

    def test_experience_is_not_validation(self):
        validate_record(self.episode())

    def test_inconclusive_can_close(self):
        m=self.episode();m.update(approach='research',result='inconclusive',disposition='stop_for_current_scope');validate_record(m)

    def test_analysis_cannot_be_accepted(self):
        m=self.episode();m['status']='accepted'
        with self.assertRaises(ValueError): validate_record(m)

    def test_result_requires_approach(self):
        m=self.episode();m['result']='supports'
        with self.assertRaises(ValueError): validate_record(m)

    def test_support_requires_explanation(self):
        m=self.episode();m['relations']=[dict(type='supports',target='other')]
        with self.assertRaises(ValueError): validate_record(m)
        m['relation_notes']={'other':'Bounded observed result, not a universal claim.'};validate_record(m)

    def test_replacement_is_reciprocal(self):
        nodes={'new':dict(status='proposed',relations=[dict(type='supersedes',target='old')]),'old':dict(status='superseded',relations=[])}
        with self.assertRaises(ValueError): validate_replacements(nodes)
        nodes['old']['relations']=[dict(type='superseded_by',target='new')];validate_replacements(nodes)

if __name__ == '__main__': unittest.main()
