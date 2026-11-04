"""Offline policy and fixture checks; these do not execute or evaluate an LLM."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SessionGuardPolicy(unittest.TestCase):
    def test_normative_guard_and_lifecycle_are_present(self):
        skill = (ROOT / 'skills/message-writer/SKILL.md').read_text(encoding='utf-8')
        protocol = (ROOT / 'skills/message-writer/references/session-protocol-v2.md').read_text(encoding='utf-8')
        for term in ('classify before acting', 'CONTROL', 'PAYLOAD', 'do not answer', 'Automated Quality Tests'):
            self.assertIn(term, skill)
        for term in ('Direct pause / resume', 'Direct function change', 'Direct reset', 'Direct stop / supported plugin handoff', 'No cross-chat persistence', 'host confirms'):
            self.assertIn(term, protocol)

    def test_fixture_contracts(self):
        cases = json.loads((ROOT / 'tests/session_guard_fixtures.json').read_text(encoding='utf-8'))
        self.assertGreaterEqual(len(cases), 15)
        self.assertEqual({'PAYLOAD', 'CONTROL'}, {x['classification'] for x in cases})
        for case in cases:
            with self.subTest(case=case['id']):
                self.assertTrue(case['message'])
                if case['classification'] == 'PAYLOAD':
                    self.assertEqual('unchanged', case['transition'])
                    self.assertEqual(0, case['unrelated_actions'])
        reproduction = next(x for x in cases if x['id'] == 'arabic_reproduction')
        for literal in ('Git', 'FIRG', 'Shared Project'):
            self.assertIn(literal, reproduction['message'])
        self.assertEqual('rewrite_only', reproduction['contract'])

    def test_dependent_control_guidance_defers_to_canonical_protocol(self):
        for path in ('references/session-protocol.md', 'templates/Control-Commands.md'):
            with self.subTest(path=path):
                content = (ROOT / 'skills/message-writer' / path).read_text(encoding='utf-8')
                self.assertIn('session-protocol-v2.md', content)
                self.assertIn('host', content.lower())
                self.assertIn('confirmed', content.lower())

    def test_arabic_session_guidance_stays_inside_rtl_container(self):
        text = (ROOT / 'docs/ar/README.md').read_text(encoding='utf-8')
        self.assertLess(text.index('في الجلسة النشطة'), text.rindex('</div>'))


if __name__ == '__main__':
    unittest.main()
