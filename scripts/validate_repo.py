#!/usr/bin/env python3
"""Validate Proof CV repository structure, manifests, references and demo assets."""
from __future__ import annotations
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SLUG = "proof-cv"


def check(condition: bool, message: str, errors: list[str]) -> None:
    print(f"[{'PASS' if condition else 'FAIL'}] {message}")
    if not condition: errors.append(message)


def main() -> int:
    errors: list[str] = []
    skill = ROOT / "skills" / SLUG / "SKILL.md"
    check((ROOT / "README.md").is_file(), "README exists", errors)
    check(skill.is_file(), "standard skill entry exists", errors)
    check(all((ROOT / f"docs/images/proof-cv-{name}.png").is_file() for name in ("before", "after", "before-after-annotated")), "Playwright before/after and annotated screenshots exist", errors)
    skill_text = skill.read_text(encoding="utf-8") if skill.exists() else ""
    subskill_files = sorted((ROOT / "subskills").glob("[0-9][0-9]-*.md"))
    check(len(subskill_files) == 14, "14 source subskills are present", errors)
    check(all((ROOT / "skills/proof-cv/subskills" / p.name).is_file() and (ROOT / "skills/proof-cv/subskills" / p.name).read_bytes() == p.read_bytes() for p in subskill_files), "portable skill package contains current copies of every subskill", errors)
    check(all(p.name in skill_text for p in subskill_files), "master skill routes to all 14 subskills", errors)
    check((ROOT / "SKILL.md").read_bytes() == skill.read_bytes(), "root and portable master skills are identical", errors)
    template_files = [p for p in (ROOT / "templates").iterdir() if p.is_file()]
    packaged_templates = ROOT / "skills/proof-cv/templates"
    check(all((packaged_templates / p.name).is_file() and (packaged_templates / p.name).read_bytes() == p.read_bytes() for p in template_files), "portable skill package includes current templates", errors)
    check(len(list((ROOT / "skills/proof-cv/examples").glob("*.md"))) >= 3, "portable skill package includes worked synthetic examples", errors)
    check(len(list((ROOT / "examples/case-studies").glob("*.md"))) >= 4, "four worked case studies exist", errors)
    templates = list((ROOT / "templates").glob("*"))
    check(len([p for p in templates if p.is_file() and p.name != "README.md"]) >= 10, "at least 10 practical templates exist", errors)
    if skill.exists():
        text = skill.read_text(encoding="utf-8")
        check(text.startswith(f"---\nname: {SLUG}\n"), "skill frontmatter name matches slug", errors)
    stale = []
    for p in ROOT.rglob("*"):
        if not p.is_file() or any(x in p.parts for x in (".git", "__pycache__", ".pytest_cache")): continue
        try: content = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError): continue
        old_slug = "proof-cv" + "-anti-ai-slop"
        old_name = "Proof CV" + " Anti-AI Slop"
        if old_slug in content or old_name in content: stale.append(str(p.relative_to(ROOT)))
    check(not stale, "no stale long project slug/name references", errors)
    manifests = [ROOT / "plugin.json", *ROOT.glob(".*-plugin/plugin.json")]
    valid = True
    for p in manifests:
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
            if data.get("name") != SLUG: valid = False
            if p.name == "plugin.json" and p.parent == ROOT:
                if data.get("$schema") != "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json": valid = False
                try:
                    import jsonschema
                    schema = json.loads((ROOT / "schemas/agent-plugin.schema.json").read_text(encoding="utf-8"))
                    jsonschema.validate(data, schema)
                except ImportError:
                    valid = valid and all(k in data for k in ("$schema", "name", "version", "description", "author"))
                except Exception:
                    valid = False
        except Exception: valid = False
    check(bool(manifests) and valid, "portable and host-specific plugin descriptors parse and use proof-cv", errors)
    claude = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    claude_paths_ok = all(path.startswith("./") and (ROOT / path / "SKILL.md").is_file() for path in claude.get("skills", []))
    check(claude_paths_ok, "Claude plugin skill paths are valid directories containing SKILL.md", errors)
    cursor = json.loads((ROOT / ".cursor-plugin/plugin.json").read_text(encoding="utf-8"))
    cursor_paths_ok = all(path.startswith("./") and (ROOT / path / "SKILL.md").is_file() for path in cursor.get("skills", []))
    check(cursor_paths_ok and isinstance(cursor.get("author"), dict) and bool(cursor["author"].get("name")), "Cursor skill paths and author metadata are present", errors)
    gemini = json.loads((ROOT / "gemini-extension.json").read_text(encoding="utf-8"))
    check((ROOT / gemini.get("contextFileName", "GEMINI.md")).is_file(), "Gemini extension context file exists", errors)
    schemas_ok = True
    for p in (ROOT / "schemas").glob("*.json"):
        try: json.loads(p.read_text(encoding="utf-8"))
        except Exception: schemas_ok = False
    check(schemas_ok, "JSON schemas parse", errors)
    try:
        import jsonschema
        manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        plugin_schema = json.loads((ROOT / "schemas/agent-plugin.schema.json").read_text(encoding="utf-8"))
        jsonschema.validate(manifest, plugin_schema)
        evidence_schema = json.loads((ROOT / "schemas/evidence-record.schema.json").read_text(encoding="utf-8"))
        application_schema = json.loads((ROOT / "schemas/application-record.schema.json").read_text(encoding="utf-8"))
        jsonschema.validate(json.loads((ROOT / "examples/evidence-example.json").read_text(encoding="utf-8")), evidence_schema)
        jsonschema.validate(json.loads((ROOT / "examples/evidence-supported-demo.json").read_text(encoding="utf-8")), evidence_schema)
        jsonschema.validate(json.loads((ROOT / "examples/application-record-example.json").read_text(encoding="utf-8")), application_schema)
        plugin_ok = True
    except ImportError:
        plugin_ok = False
    except Exception:
        plugin_ok = False
    check(plugin_ok, "portable plugin, evidence and application examples validate against JSON schemas", errors)
    link_errors = []
    markdown_link = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    for md in ROOT.rglob("*.md"):
        if any(part in md.parts for part in (".git", "__pycache__", ".pytest_cache")): continue
        try: body = md.read_text(encoding="utf-8")
        except OSError: continue
        for target in markdown_link.findall(body):
            local = target.split("#", 1)[0].split("?", 1)[0]
            if not local or local.startswith(("http://", "https://", "mailto:")): continue
            if not (md.parent / local).resolve().exists(): link_errors.append(f"{md.relative_to(ROOT)} -> {target}")
    check(not link_errors, "all relative Markdown links and image paths resolve", errors)
    cases = json.loads((ROOT / "evals/trigger-cases.json").read_text(encoding="utf-8"))
    check(bool(cases.get("positive")) and bool(cases.get("negative")) and len(cases["positive"]) >= 8 and len(cases["negative"]) >= 8, "trigger evaluation has at least 8 positive and 8 negative cases", errors)
    print(f"\nValidation: {len(errors)} failure(s)")
    return 1 if errors else 0

if __name__ == "__main__": raise SystemExit(main())
