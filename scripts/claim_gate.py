#!/usr/bin/env python3
"""Fail-closed gate for explicitly evidence-tagged draft claims.

This is a traceability check, not a semantic truth detector. It verifies that
claim lines reference known evidence IDs and that the referenced records are
not marked estimate/unverified. A human must still inspect the underlying source.
"""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path
from typing import Any
from common import read_text

TAG = re.compile(r"\[EVIDENCE:([A-Z]+-[0-9]{3,})\]")
ALLOWED = {"document-supported", "user-confirmed"}


def load_records(path: Path) -> list[dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        records = [data]
    elif isinstance(data, list):
        records = data
    else:
        raise ValueError("Evidence file must contain one record or a JSON array of records.")
    schema_path = Path(__file__).resolve().parents[1] / "schemas" / "evidence-record.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    for i, item in enumerate(records):
        if not isinstance(item, dict) or not isinstance(item.get("id"), str):
            raise ValueError(f"Evidence record {i} must be an object with a string id.")
        try:
            import jsonschema
            jsonschema.validate(item, schema)
        except ImportError:
            if not re.fullmatch(r"(?:EXP|EDU|PROJ|RES|PUB|AWD|SKL|VOL)-[0-9]{3,}", item["id"]):
                raise ValueError(f"Evidence record {i} has an invalid ID format.")
            if item.get("confidence") not in {"document-supported", "user-confirmed", "estimate", "unverified"}:
                raise ValueError(f"Evidence record {i} has an invalid confidence value.")
            if not item.get("claim") or item.get("category") not in {"experience", "education", "project", "research", "publication", "award", "skill", "volunteering"}:
                raise ValueError(f"Evidence record {i} is missing a valid claim/category.")
        except Exception as exc:
            raise ValueError(f"Evidence record {i} failed schema validation: {exc}") from exc
    ids = [x["id"] for x in records]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate evidence IDs found.")
    return records


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("draft", type=Path)
    ap.add_argument("--evidence", required=True, type=Path, help="JSON evidence record or array")
    ap.add_argument("--json", dest="json_path", type=Path)
    args = ap.parse_args()
    draft = read_text(args.draft)
    records = load_records(args.evidence)
    by_id = {r["id"]: r for r in records}
    lines = []
    for number, line in enumerate(draft.splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith(("#", ">", "<!--")):
            continue
        if stripped.startswith(("- ", "* ")) or re.match(r"^\d+[.)]\s", stripped):
            tags = TAG.findall(stripped)
            if not tags:
                lines.append({"line": number, "status": "fail", "reason": "claim-like list item has no evidence tag"})
                continue
            for evidence_id in tags:
                record = by_id.get(evidence_id)
                if record is None:
                    lines.append({"line": number, "evidence_id": evidence_id, "status": "fail", "reason": "unknown evidence ID"})
                elif record.get("confidence") not in ALLOWED:
                    lines.append({"line": number, "evidence_id": evidence_id, "status": "fail", "reason": f"confidence '{record.get('confidence')}' is not eligible for final use"})
                else:
                    lines.append({"line": number, "evidence_id": evidence_id, "status": "review", "reason": "traceable record found; human must inspect source and wording"})
    fails = [x for x in lines if x["status"] == "fail"]
    if not lines:
        fails.append({"line": None, "status": "fail", "reason": "no bullet or numbered list items found; nothing was checked"})
    report = {
        "draft": str(args.draft), "evidence": str(args.evidence),
        "passed": not fails, "claim_lines_checked": len(lines), "failures": fails,
        "results": lines,
        "limitations": [
            "Evidence tags prove only that a record was referenced, not that the source is authentic or supports the exact wording.",
            "Human review of the original source, ownership, dates, calculations and confidentiality is mandatory.",
            "Unmarked prose outside list items is not classified automatically; review the complete document."
        ]
    }
    print(f"Claim traceability gate: {'PASS WITH HUMAN REVIEW REQUIRED' if not fails else 'FAIL'}")
    print(f"Claim-like list items checked: {len(lines)}; failures: {len(fails)}")
    for item in lines:
        print(f"[{'FAIL' if item['status']=='fail' else 'REVIEW'}] line {item['line']}: {item['reason']}")
    if not lines:
        print("[FAIL] no bullet or numbered list items found; nothing was checked")
    if args.json_path:
        args.json_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return 1 if fails else 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        raise SystemExit(2)
