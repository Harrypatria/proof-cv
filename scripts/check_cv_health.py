#!/usr/bin/env python3
"""Inspect a CV/resume for extraction, structure and privacy warning signals."""
import argparse, re
from pathlib import Path
from common import read_text

SENSITIVE = {
    "government identifier": r"\b(?:national identity|identity card|passport)\s*(?:no\.?|number|#)\s*[:\-]?\s*[A-Z0-9\-]{5,}",
    "possible long numeric identifier": r"\b\d{9,}\b",
    "full street address marker": r"\b(?:street|st\.|road|rd\.|avenue|ave\.|postcode|postal code)\b",
}
HEADINGS = {"experience","work experience","employment","education","skills","projects","publications","research experience","certifications"}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file")
    ap.add_argument("--json", dest="json_path")
    args=ap.parse_args()
    p=Path(args.file)
    text=read_text(p)
    findings=[]
    if not text.strip():
        findings.append(("critical","No extractable text","The file may be scanned, image-only, protected or unreadable."))
    lines=[x.strip() for x in text.splitlines() if x.strip()]
    found={x.lower().strip(":") for x in lines}
    if not (found & HEADINGS):
        findings.append(("medium","No common section heading detected","Check heading wording and extraction."))
    if len(re.findall(r"[\u25a0-\u25ff\u2600-\u27bf]", text)):
        findings.append(("medium","Decorative symbols detected","Confirm symbols do not replace meaningful labels."))
    for label, pattern in SENSITIVE.items():
        if re.search(pattern,text,re.I):
            findings.append(("high" if label != "full street address marker" else "medium",f"Possible {label}","Review whether this information is necessary; do not expose identifiers."))
    if p.suffix.lower()==".pdf" and len(text.strip())<80:
        findings.append(("high","Very little PDF text extracted","Inspect pages visually; this may be a scanned PDF."))
    if re.search(r"\b(?:skill level|proficiency)\s*[:\-]?\s*(?:[★☆]{2,}|[█▓▒░]{2,})",text,re.I):
        findings.append(("low","Possible visual skill rating","Replace decorative ratings with evidence-based proficiency descriptions if useful."))
    report={"file":str(p),"characters_extracted":len(text),"nonempty_lines":len(lines),"findings":[{"severity":s,"issue":i,"detail":d} for s,i,d in findings],
            "limitations":["Automated text checks cannot reliably identify all layout defects.","No ATS compatibility guarantee is possible from this test."]}
    print(f"CV health: {'needs review' if findings else 'no automated warning found'}")
    for f in report["findings"]: print(f"[{f['severity'].upper()}] {f['issue']}: {f['detail']}")
    print(f"Extracted {len(text)} characters across {len(lines)} non-empty lines.")
    if args.json_path: Path(args.json_path).write_text(__import__('json').dumps(report,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__": main()
