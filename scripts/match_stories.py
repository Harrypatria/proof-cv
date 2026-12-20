#!/usr/bin/env python3
"""Compare repeated date, grade and metric tokens across application documents."""
import argparse,re,json
from pathlib import Path
from collections import defaultdict
from common import read_text

PATTERNS={"year":r"\b(?:19|20)\d{2}\b","percentage":r"\b\d+(?:\.\d+)?\s*%\b","gpa":r"\b(?:GPA|CGPA)\s*[:\-]?\s*\d+(?:\.\d+)?\b"}
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("files",nargs="+"); ap.add_argument("--json",dest="json_path"); a=ap.parse_args()
    docs={Path(f).name:read_text(f) for f in a.files}; tokens=defaultdict(dict)
    for name,txt in docs.items():
        for kind,pat in PATTERNS.items(): tokens[kind][name]=sorted(set(re.findall(pat,txt,re.I)))
    warnings=[]
    for kind,bydoc in tokens.items():
        nonempty=[(n,v) for n,v in bydoc.items() if v]
        if len(nonempty)>1:
            union={tuple(v) for _,v in nonempty}
            if len(union)>1: warnings.append({"type":kind,"values":bydoc,"note":"Different documents contain different values; this may be valid, but verify context."})
    report={"documents":list(docs),"comparisons":dict(tokens),"warnings":warnings}
    print(f"Compared {len(docs)} documents; {len(warnings)} token-pattern differences need human review.")
    for w in warnings: print(f"[REVIEW] {w['type']}: {w['values']}")
    if a.json_path: Path(a.json_path).write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__": main()
