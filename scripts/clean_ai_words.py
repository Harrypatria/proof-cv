#!/usr/bin/env python3
"""Flag generic or repetitive wording; suggestions are prompts for human review, not bans."""
import argparse, re
from pathlib import Path
from collections import Counter
from common import read_text

PHRASES = {
"results-driven":"Replace with a concrete result or remove.",
"passionate about":"Explain the specific interest or evidence.",
"team player":"Describe the collaboration and your contribution.",
"cutting-edge":"Name the technology or explain what is new.",
"leverage":"Consider a more direct verb such as use, apply or build.",
"synergy":"Explain the actual relationship or outcome.",
"dynamic environment":"Describe the real pace, complexity or change.",
"meticulous":"Show the quality-control behaviour or outcome.",
"pivotal":"Explain why the event materially mattered.",
"orchestrated":"Use a precise verb such as coordinated, planned or led if accurate.",
"delve into":"Use examined, analysed or investigated where appropriate.",
"tapestry":"Usually replace with a concrete description."
}
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("file"); ap.add_argument("--json",dest="json_path"); a=ap.parse_args()
    text=read_text(a.file); lower=text.lower(); findings=[]
    for phrase,suggestion in PHRASES.items():
        count=lower.count(phrase)
        if count: findings.append({"phrase":phrase,"count":count,"suggestion":suggestion})
    sentences=[s.strip() for s in re.split(r"(?<=[.!?])\s+",text) if len(s.split())>5]
    starts=[re.sub(r"[^a-z]","",s.lower().split()[0]) for s in sentences if s.split()]
    repeated={k:v for k,v in Counter(starts).items() if v>=3}
    report={"file":a.file,"phrase_flags":findings,"repeated_sentence_starts":repeated,
            "note":"Flags are editorial prompts. Do not replace a word mechanically if it is accurate and natural."}
    print(f"Phrase flags: {len(findings)}")
    for f in findings: print(f"- {f['phrase']} ({f['count']}): {f['suggestion']}")
    if repeated: print("Repeated sentence starts:",repeated)
    if a.json_path: Path(a.json_path).write_text(__import__('json').dumps(report,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__": main()
