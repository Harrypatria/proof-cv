import json
from pathlib import Path
import subprocess, sys
ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'scripts/claim_gate.py'

def record(confidence='document-supported', evidence_id='PROJ-001'):
    return {
        'id': evidence_id, 'category': 'project', 'claim': 'Built a reporting dashboard.',
        'date_or_range': '2025', 'role_and_scope': 'Individual contributor.',
        'actions': ['cleaned source data', 'created dashboard views'],
        'outcome': 'Improved report preparation; exact time saving not measured.',
        'source': 'DEMO-001', 'confidence': confidence,
        'confidentiality': 'synthetic demo', 'target_criteria': ['data analysis']
    }

def run(tmp_path, draft, records):
    d=tmp_path/'draft.md'; e=tmp_path/'evidence.json'
    d.write_text(draft,encoding='utf-8'); e.write_text(json.dumps(records),encoding='utf-8')
    return subprocess.run([sys.executable,str(SCRIPT),str(d),'--evidence',str(e)],capture_output=True,text=True)

def test_supported_tag_passes_but_requires_human_review(tmp_path):
    r=run(tmp_path,'- Built a reporting dashboard. [EVIDENCE:PROJ-001]',[record()])
    assert r.returncode==0
    assert 'HUMAN REVIEW REQUIRED' in r.stdout

def test_missing_tag_fails_closed(tmp_path):
    r=run(tmp_path,'- Improved operational reporting.',[record()])
    assert r.returncode==1
    assert 'no evidence tag' in r.stdout

def test_unverified_record_fails_closed(tmp_path):
    r=run(tmp_path,'- Improved reporting. [EVIDENCE:PROJ-001]',[record('unverified')])
    assert r.returncode==1
    assert 'not eligible' in r.stdout

def test_unknown_id_fails_closed(tmp_path):
    r=run(tmp_path,'- Improved reporting. [EVIDENCE:PROJ-099]',[record('user-confirmed')])
    assert r.returncode==1
    assert 'unknown evidence ID' in r.stdout

def test_duplicate_ids_rejected(tmp_path):
    r=run(tmp_path,'- Improved reporting. [EVIDENCE:PROJ-001]',[record(),record()])
    assert r.returncode==2
    assert 'Duplicate evidence IDs' in r.stderr


def test_repository_demo_fixture_passes_gate():
    r=subprocess.run([sys.executable,str(SCRIPT),str(ROOT/'examples/draft-example.md'),'--evidence',str(ROOT/'examples/evidence-supported-demo.json')],capture_output=True,text=True)
    assert r.returncode==0, r.stdout+r.stderr
    assert 'HUMAN REVIEW REQUIRED' in r.stdout

def test_empty_or_paragraph_only_draft_fails_closed(tmp_path):
    r=run(tmp_path,'This is a paragraph with an unsupported achievement.',[record()])
    assert r.returncode==1
    assert 'nothing was checked' in r.stdout
