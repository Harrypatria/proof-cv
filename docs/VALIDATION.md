# Validation and safety boundaries

Proof CV uses multiple checks because no single automated check can establish that an application is true, persuasive, legally compliant or successful.

## Local validation

```bash
python scripts/eval_triggers.py
python scripts/validate_repo.py
pytest -q
```

The trigger evaluator checks that the positive/negative prompt fixtures are structurally valid. It does **not** execute a model or measure whether a specific harness activated the skill. The repository validator checks internal files and metadata. Unit tests check deterministic utilities and selected safety behaviours.

## Evidence traceability gate

Every non-empty bullet or numbered list item is treated as a claim and must carry an explicit evidence marker:

```markdown
- Built a weekly reporting dashboard. [EVIDENCE:PROJ-001]
```

Run:

```bash
python scripts/claim_gate.py examples/draft-example.md --evidence examples/evidence-supported-demo.json --json claim-report.json
```

The gate fails when a bullet or numbered list item has no marker, the ID is unknown, or its record is marked `estimate` / `unverified`. A passing result is **not a factual certification**. It only confirms that the draft references an eligible record. The reviewer must inspect the original source and confirm exact wording, applicant ownership, dates, calculations, confidentiality and relevance. The gate cannot semantically prove that evidence supports a claim.

## Document QA boundaries

- `check_cv_health.py` and `test_ats_robot.py` inspect extracted text and simple structure signals. They do not emulate a named ATS, guarantee parsing, predict ranking or assess selection probability.
- `check_facts.py` uses string matching to flag numbers, dates and grade-like expressions. A match is not proof; a non-match is not necessarily false.
- `clean_ai_words.py` flags common generic wording; it does not identify AI authorship or make text “undetectable”.
- `match_stories.py` supports evidence/criterion matching; relevance still requires human judgement.
- No score is an employability, admissions, scholarship or hiring probability.

## Human approval and external actions

The agent must not submit an application, send an email, sign a declaration, accept an offer, contact a referee or modify an external account without explicit user direction and final confirmation. The user owns all claims and final submission decisions.

## Privacy

Use anonymised or synthetic fixtures. Keep real profile files, identity documents, private contact details, salary details, health information and confidential employer material out of the public repository. Check `.gitignore` and `git status` before committing.

## Harness validation

Metadata and bootstrap instructions are included for several agent ecosystems, but each vendor can change its packaging and discovery conventions. CI validates repository files, not live marketplace installation. Before publishing a marketplace package, validate it against the vendor's current schema and install it in a clean test environment. The README's harness table describes intended integration paths, not a certification badge.


## Plugin manifest validation

The portable root `plugin.json` is checked against the vendored Agent Plugins 1.0.0 schema snapshot in `schemas/agent-plugin.schema.json`. Refresh that schema from the official source before a future release. Claude's manifest path and skill directory are checked locally; the authoritative host command is `claude plugin validate .`, which requires Claude Code installed. Gemini CLI and Cursor live installations are not available in this test environment, so their manifests receive static JSON/path checks only.

## Model and harness evaluations

Use [the quality rubric](../evals/quality-rubric.md) to test direct and indirect triggers, incomplete inputs, conflicting evidence, negative triggers, and approval boundaries in each target host. Record actual host/model versions and observed outputs. Do not label a fixture parse as an activation benchmark.
