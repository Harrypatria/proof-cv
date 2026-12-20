from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from build_clean_files import parse_blocks
def test_parse_blocks():
    blocks=parse_blocks("# Title\n\n## Section\n- item\n1. step\nText")
    assert ("h1","Title") in blocks
    assert ("bullet","item") in blocks
    assert ("number","step") in blocks
