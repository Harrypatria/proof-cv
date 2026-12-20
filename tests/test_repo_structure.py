from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
def test_skill_entry_exists():
    assert (ROOT/"skills/proof-cv/SKILL.md").is_file()
def test_harness_files_exist():
    for p in ["AGENTS.md","GEMINI.md","gemini-extension.json",".claude-plugin/plugin.json",".codex-plugin/plugin.json",".cursor-plugin/plugin.json",".opencode/README.md","setup.sh"]:
        assert (ROOT/p).is_file(), p
def test_manifests_are_valid_json():
    assert json.loads((ROOT/"plugin.json").read_text())["name"] == "proof-cv"
    for p in ROOT.glob(".*-plugin/plugin.json"):
        data=json.loads(p.read_text())
        assert data["name"] == "proof-cv"
def test_claude_manifest_points_to_skill_directory():
    manifest=json.loads((ROOT/".claude-plugin/plugin.json").read_text())
    for item in manifest["skills"]:
        assert (ROOT/item/"SKILL.md").is_file()

def test_portable_plugin_points_to_skills_directory():
    manifest=json.loads((ROOT/"plugin.json").read_text())
    assert (ROOT/"skills/proof-cv/SKILL.md").is_file()

def test_portable_plugin_matches_vendored_official_schema():
    import jsonschema
    manifest=json.loads((ROOT/"plugin.json").read_text())
    schema=json.loads((ROOT/"schemas/agent-plugin.schema.json").read_text())
    jsonschema.validate(manifest,schema)

def test_skill_frontmatter():
    t=(ROOT/"skills/proof-cv/SKILL.md").read_text()
    assert t.startswith("---\nname: proof-cv")

def test_templates_and_case_study_exist():
    assert len(list((ROOT/'templates').glob('*.md'))) >= 10
    assert (ROOT/'examples/case-studies/reporting-dashboard.md').is_file()
    assert (ROOT/'docs/images/proof-cv-before-after-annotated.png').is_file()

def test_all_plugin_names_use_short_slug():
    for p in ROOT.glob('.*-plugin/plugin.json'):
        assert json.loads(p.read_text())['name']=='proof-cv'

def test_validator_passes():
    import subprocess, sys
    r=subprocess.run([sys.executable,str(ROOT/'scripts/validate_repo.py')],capture_output=True,text=True)
    assert r.returncode==0, r.stdout+r.stderr

def test_portable_skill_contains_templates_and_examples():
    for template in (ROOT/'templates').iterdir():
        if template.is_file():
            assert (ROOT/'skills/proof-cv/templates'/template.name).read_bytes()==template.read_bytes()
    assert len(list((ROOT/'skills/proof-cv/examples').glob('*.md'))) >= 4

def test_root_and_portable_skill_are_synchronised():
    assert (ROOT/'SKILL.md').read_bytes()==(ROOT/'skills/proof-cv/SKILL.md').read_bytes()
    for source in (ROOT/'subskills').glob('*.md'):
        assert (ROOT/'skills/proof-cv/subskills'/source.name).read_bytes()==source.read_bytes()

def test_skill_has_negative_trigger_boundaries_and_schema_aligned_confidence():
    text=(ROOT/'skills/proof-cv/SKILL.md').read_text()
    assert 'translation-only requests' in text
    assert '`document-supported`, `user-confirmed`, `estimate`, and `unverified`' in text
    assert 'Never invent applicant evidence' in text
