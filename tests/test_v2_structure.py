import json,unittest,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'scripts'))
from check_docs import check
from package_platforms import build_all

class ModeAndLanguageRules(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.functions=json.loads((R/'skills/message-writer/config/functions.json').read_text())['functions']
        cls.locals=json.loads((R/'skills/message-writer/config/function-localizations.json').read_text())

    def test_exactly_eleven_unique_canonical_modes(self):
        self.assertEqual(11,len(self.functions))
        self.assertEqual(11,len({f['id'] for f in self.functions}))
        self.assertEqual(11,len({f['name_en'] for f in self.functions}))

    def test_original_plus_ten_names(self):
        names={f['name_en'] for f in self.functions}
        self.assertEqual(names,{'Rewrite','Smart Reply','Smart Compose','Recipient Awareness','Personal Writing Style','Platform Profiles','Meaning Lock','Advanced Multilingual Writing','Advanced Tone Control','Multi-Message Processing','Automated Quality Tests'})

    def test_complete_localizations(self):
        for lang in ('ar','ru','zh-CN','es','fr','pt-BR','hi','bn','id'):
            with self.subTest(lang=lang):
                self.assertEqual({x['id'] for x in self.functions},set(self.locals[lang]))
                for tr in self.locals[lang].values():
                    self.assertTrue(tr['name'].strip())
                    self.assertGreater(len(tr['description']),35)

    def test_workflow_independent_languages_and_mode_lifecycle(self):
        s=(R/'skills/message-writer/SKILL.md').read_text()
        for item in ['instruction_language','output_language','Language Preferences','Choose a Function','Active Writing Mode','11','config/functions.json']:
            self.assertIn(item,s)
        self.assertIn('not a question to answer',s)
        self.assertIn('Agent',s)
        self.assertIn('recommended input guidance',s)
        self.assertIn('English Name - Translated Name',(R/'skills/message-writer/references/ui-and-localization.md').read_text())

    def test_four_mandatory_language_examples(self):
        s=(R/'skills/message-writer/references/onboarding.md').read_text()
        for phrase in ('Instruction Arabic / Output English','Instruction English / Output Russian','Instruction Russian / Output English','Instruction Arabic / Output Arabic'):
            self.assertIn(phrase,s)

    def test_manual_control_not_pasted_instruction(self):
        s=(R/'skills/message-writer/references/session-protocol-v2.md').read_text()
        self.assertIn('quoted',s) if 'quoted' in s else self.assertIn('new commands',s) if 'new commands' in s else self.assertIn('not a control command',s)

    def test_mode_specs(self):
        f=(R/'skills/message-writer/references/function-behavior.md').read_text()
        for entry in self.functions:self.assertIn('## '+entry['name_en']+'\n',f)
        self.assertIn('**not** an outgoing text writer',f)

    def test_docs_synced(self):
        self.assertEqual(10,check()['languages'])

    def test_version_synced(self):
        v=(R/'VERSION').read_text().strip()
        m=json.loads((R/'plugin.json').read_text())
        self.assertEqual('2.0.4',v)
        self.assertEqual(v,m['version'])
        self.assertEqual('https://github.com/Abdulrahman3M/AI-Message-Writer',m['homepage'])
        self.assertEqual(m['homepage'],m['repository'])
        self.assertEqual(m['homepage'],m['extensions']['com.openai']['interface']['websiteURL'])
        interface=m['extensions']['com.openai']['interface']
        self.assertEqual('./assets/plugin-icon.png',interface['logo'])
        self.assertEqual(interface['logo'],interface['composerIcon'])
        agent_meta=(R/'skills/message-writer/agents/openai.yaml').read_text()
        self.assertIn('icon_small: "./assets/icon.png"',agent_meta)
        self.assertIn('icon_large: "./assets/icon.png"',agent_meta)
        self.assertTrue((R/'assets/plugin-icon.png').is_file())
        self.assertTrue((R/'skills/message-writer/assets/icon.png').is_file())
        self.assertIn('PowerShell', (R/'README.md').read_text())
        self.assertTrue((R/'docs/packaging-and-installation.md').is_file())
        self.assertTrue((R/'docs/ar/packaging-and-installation.md').is_file())
        self.assertIn('v'+v,(R/'README.md').read_text())
        self.assertIn('<h1 align="center">AI Message Writer v'+v+'</h1>',(R/'README.md').read_text())

    def test_official_image(self):
        self.assertTrue((R/'assets/official-project-image.png').is_file())
        self.assertTrue((R/'README.md').read_text().startswith('<p align="center">'))

    def test_archive_construction(self):
        self.assertEqual(3,len(build_all()))

    def test_plugin_icons_are_packaged(self):
        import zipfile
        archive=R/'dist'/f'AI-Message-Writer-ChatGPT-v{(R/"VERSION").read_text().strip()}.zip'
        with zipfile.ZipFile(archive) as z:
            names=set(z.namelist())
            self.assertIn('ai-message-writer/assets/plugin-icon.png',names)
            self.assertIn('ai-message-writer/skills/message-writer/assets/icon.png',names)

if __name__=='__main__':unittest.main()
