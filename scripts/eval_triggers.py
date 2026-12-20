#!/usr/bin/env python3
"""Lightweight deterministic trigger-set integrity check (not an LLM benchmark)."""
import json
from pathlib import Path
p=Path(__file__).resolve().parents[1]/"evals"/"trigger-cases.json"
data=json.loads(p.read_text())
assert data["positive"] and data["negative"]
assert not (set(data["positive"]) & set(data["negative"]))
print(f"[PASS] {len(data['positive'])} positive and {len(data['negative'])} negative trigger cases loaded.")
print("Note: semantic activation quality requires evaluation in each target agent harness.")
