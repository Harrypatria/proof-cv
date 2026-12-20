from pathlib import Path
import subprocess, tempfile
ROOT=Path(__file__).resolve().parents[1]

def test_setup_installs_skill_into_clean_target():
    with tempfile.TemporaryDirectory() as td:
        target=Path(td)/'project'; target.mkdir()
        r=subprocess.run(['bash',str(ROOT/'setup.sh'),'--target',str(target)],capture_output=True,text=True)
        assert r.returncode==0, r.stdout+r.stderr
        assert (target/'.agents/skills/proof-cv/SKILL.md').is_file()
        assert (target/'.claude/skills/proof-cv/SKILL.md').is_file()

def test_setup_refuses_existing_skill_directory():
    with tempfile.TemporaryDirectory() as td:
        target=Path(td)/'project'; (target/'.agents/skills/proof-cv').mkdir(parents=True)
        r=subprocess.run(['bash',str(ROOT/'setup.sh'),'--target',str(target)],capture_output=True,text=True)
        assert r.returncode!=0
        assert 'Refusing to overwrite' in r.stderr

def test_setup_is_idempotent_for_its_own_installation():
    with tempfile.TemporaryDirectory() as td:
        target=Path(td)/'project'; target.mkdir()
        cmd=['bash',str(ROOT/'setup.sh'),'--target',str(target)]
        first=subprocess.run(cmd,capture_output=True,text=True)
        second=subprocess.run(cmd,capture_output=True,text=True)
        assert first.returncode==0, first.stderr
        assert second.returncode==0, second.stderr
        assert 'Already installed' in second.stdout

def test_setup_refuses_foreign_symlink(tmp_path):
    target=tmp_path/'project'; target.mkdir()
    foreign=tmp_path/'foreign'; foreign.mkdir()
    dest=target/'.agents/skills/proof-cv'; dest.parent.mkdir(parents=True)
    dest.symlink_to(foreign,target_is_directory=True)
    r=subprocess.run(['bash',str(ROOT/'setup.sh'),'--target',str(target)],capture_output=True,text=True)
    assert r.returncode==3
    assert 'Refusing to replace an existing symlink' in r.stderr
