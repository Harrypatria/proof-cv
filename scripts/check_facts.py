#!/usr/bin/env python3
"""Flag numbers, dates and named claims in a draft that should be checked against a profile."""
import argparse, re
from pathlib import Path
from common import read_text

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("draft"); ap.add_argument("--profile",required=True); ap.add_argument("--json",dest="json_path")
    a=ap.parse_args(); draft=read_text(a.draft); profile=read_text(a.profile)
    patterns={"number_or_metric":r"\b\d+(?:[.,]\d+)?\s*(?:%|percent|years?|months?|people|users|clients|students|employees|hours?|days?)?\b",
              "date_like":r"\b(?:19|20)\d{2}(?:[-/]\d{1,2})?(?:[-/]\d{1,2})?\b",
              "grade_like":r"\b(?:GPA|grade|score|CGPA)\s*[:\-]?\s*\d+(?:\.\d+)?\b"}
    claims=[]
    for kind,pat in patterns.items():
        for m in re.finditer(pat,draft,re.I):
            value=m.group(0)
            claims.append({"type":kind,"value":value,"present_in_profile":value.lower() in profile.lower()})
    missing=[x for x in claims if not x["present_in_profile"]]
    report={"draft":a.draft,"profile":a.profile,"claims":claims,"flags":missing,
            "warning":"String matching is not semantic fact verification. Review every claim against the underlying evidence."}
    print(f"Detected {len(claims)} number/date/grade expressions; {len(missing)} are not exact string matches in the profile.")
    for x in missing: print(f"[CHECK] {x['type']}: {x['value']}")
    if a.json_path: Path(a.json_path).write_text(__import__('json').dumps(report,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__": main()
