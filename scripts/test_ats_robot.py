#!/usr/bin/env python3
"""Extract document text and report basic machine-readability signals."""
import argparse,re,json
from pathlib import Path
from common import read_text

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("file"); ap.add_argument("--expected",help="Optional approved plain-text source"); ap.add_argument("--json",dest="json_path"); a=ap.parse_args()
    text=read_text(a.file); expected=read_text(a.expected) if a.expected else ""
    checks={
      "text_extractable":bool(text.strip()),
      "reasonable_text_volume":len(text.strip())>=100,
      "contains_replacement_characters":"\ufffd" not in text,
      "contains_common_section_terms":bool(re.search(r"\b(experience|education|skills|research|projects)\b",text,re.I)),
      "expected_source_present":(not expected or all(token.lower() in text.lower() for token in re.findall(r"\b[A-Za-z]{5,}\b",expected)[:20]))
    }
    report={"file":a.file,"characters":len(text),"checks":checks,"sample":text[:2500],
            "interpretation":"This tests text extraction only. It does not emulate a named ATS or predict ranking."}
    for k,v in checks.items(): print(f"[{'PASS' if v else 'REVIEW'}] {k}")
    print("\n--- Extracted text sample ---\n"+text[:2500])
    if a.json_path: Path(a.json_path).write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__": main()
