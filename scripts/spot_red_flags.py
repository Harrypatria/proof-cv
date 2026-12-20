#!/usr/bin/env python3
"""Find review prompts such as unsupported skills, date gaps and possible sensitive data."""
import argparse,re,json
from pathlib import Path
from common import read_text

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--profile",required=True); ap.add_argument("--draft"); ap.add_argument("--json",dest="json_path"); a=ap.parse_args()
    profile=read_text(a.profile); draft=read_text(a.draft) if a.draft else ""
    findings=[]
    if draft:
        for term in ["passport number","national identity number","social security number","bank account"]:
            if term in draft.lower(): findings.append({"severity":"high","issue":"Possible sensitive-data reference","detail":f"Review occurrence of '{term}'."})
        skills_section=re.search(r"(?is)(?:^|\n)#+\s*(?:core\s+)?skills\b(.*?)(?=\n#+\s|\Z)",draft)
        if skills_section:
            for skill in re.findall(r"(?m)^\s*[-*]\s*([^,\n;]+)",skills_section.group(1)):
                if skill.strip() and skill.strip().lower() not in profile.lower():
                    findings.append({"severity":"medium","issue":"Skill not found by exact profile text match","detail":skill.strip()})
    years=sorted(set(int(x) for x in re.findall(r"\b(?:19|20)\d{2}\b",profile)))
    if len(years)>1:
        for x,y in zip(years,years[1:]):
            if y-x>3: findings.append({"severity":"low","issue":"Potential chronology gap","detail":f"Year tokens {x} and {y} are more than three years apart; this may be normal and needs context."})
    report={"findings":findings,"limitations":["Automated checks cannot determine whether a gap is problematic.","Exact text matching may miss valid paraphrases or synonyms."]}
    print(f"Review prompts: {len(findings)}")
    for f in findings: print(f"[{f['severity'].upper()}] {f['issue']}: {f['detail']}")
    if a.json_path: Path(a.json_path).write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__": main()
