from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from common import read_text
def test_read_text(tmp_path):
    p=tmp_path/"sample.md"; p.write_text("# Test\nHello",encoding="utf-8")
    assert "Hello" in read_text(p)
