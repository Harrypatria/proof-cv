<p align="center">
  <img src="./assets/proof-cv-cognitive-hud.svg" alt="Proof CV - AI Agent Banner" width="100%" />
</p>

<p align="center">
  <img src="./assets/proof-cv-demo.webp" alt="Proof CV demo: turning a generic CV bullet into a specific, source-linked sentence" width="100%" />
</p>

<p align="center">
  <em>Proof CV turning a generic CV bullet into a specific, source-linked sentence.</em>
  &nbsp;·&nbsp;
  <a href="https://github.com/Harrypatria/proof-cv/releases/download/v2.1.5/proof-cv-demo1.webm">Watch the full-quality WebM with audio (47 MB)</a>
</p>

**Make every claim earn its place.** Evidence-first CV, résumé and application engineering for human readers, not AI-detector theatre.

📦 **On npm:** [`npm install proof-cv`](https://www.npmjs.com/package/proof-cv) · 📚 **Docs and demo:** [the annotated worked example below](#see-the-difference) · ⭐ **If this is useful, star the repo** so others can find it.

[![Tests](https://github.com/Harrypatria/proof-cv/actions/workflows/tests.yml/badge.svg)](https://github.com/Harrypatria/proof-cv/actions/workflows/tests.yml)
[![npm version](https://img.shields.io/npm/v/proof-cv.svg?logo=npm&label=npm)](https://www.npmjs.com/package/proof-cv)
[![npm downloads](https://img.shields.io/npm/dm/proof-cv.svg?logo=npm)](https://www.npmjs.com/package/proof-cv)
[![GitHub release](https://img.shields.io/github/v/release/Harrypatria/proof-cv?logo=github)](https://github.com/Harrypatria/proof-cv/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue?logo=python&logoColor=white)](pyproject.toml)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Last commit](https://img.shields.io/github/last-commit/Harrypatria/proof-cv?logo=git)](https://github.com/Harrypatria/proof-cv/commits/main)
[![Repo size](https://img.shields.io/github/repo-size/Harrypatria/proof-cv)](https://github.com/Harrypatria/proof-cv)

Proof CV is a portable agent skill system for building credible career and academic applications. It helps turn real experience into specific, traceable writing, then checks factual consistency, document readability and unresolved risks. It does not invent achievements, promise ATS success or claim to make AI-written text undetectable.

> **If you have ever looked at a polished CV bullet and thought “that could describe anyone”, start here.** Proof CV asks what actually happened, what you personally did, what changed, and what evidence supports the sentence.

## Contents

- [See the difference](#see-the-difference), the annotated before-and-after
- [Why Proof CV](#why-proof-cv)
- [Quick start](#quick-start), install from npm or source
- [The workflow](#the-workflow) and the [14 specialist subskills](#14-specialist-subskills)
- [Templates and examples](#templates-and-examples)
- [Validation](#validation-do-not-trust-a-green-check-blindly)
- [Agent harnesses](#agent-harnesses) (Claude, Codex, Cursor, Gemini, OpenCode)
- [Privacy and safety](#privacy-and-safety) · [Contributing](#contributing) · [License](#license-and-attribution)

## See the difference

The following browser-rendered example uses a **synthetic training scenario**. It is not a real applicant, employer or performance record. The values exist only to demonstrate how the skill and subskills work together.

**Before-and-after the agent skill**, red callouts mark the three weak spots the subskills surface, green callouts mark the specific gains that replace them:

![Annotated before-and-after browser screenshot with red callouts on missing ownership, method and outcome in the Before card, and green callouts on specific scope and the linked evidence record in the After card](docs/images/proof-cv-before-after-annotated.png)

What the annotation highlights:

- **Red / Before Proof CV**, Subskill 07 flags *vague ownership*, *untestable method* and *unmeasured outcome*: the three failure modes Proof CV refuses to paper over with nicer adjectives.
- **Green / After Proof CV**, Subskills 03, 04 and 08 together produce a sentence whose scope, numbers and time window a reader can check, backed by an evidence record (`PROJ-001`) a reviewer can request.

The full side-by-side demo page is also available as a single screenshot: [docs/images/proof-cv-before-after.png](docs/images/proof-cv-before-after.png).

[Open the worked example and claim audit](examples/case-studies/reporting-dashboard.md) · [View the HTML source used to render the screenshot](docs/demo/preview.html)

### What changed, and why

| Before | After |
|---|---|
| “Results-driven professional who leveraged innovative data solutions to streamline operations and drive efficiency.” | “Built three dashboard views for a four-person operations team, consolidating six weekly spreadsheets and reducing report preparation from 90 to 35 minutes, according to the team's 2025 time log.” |
| Generic adjectives; no scope, action or measurable outcome. | Specific output, context, method and an explicitly identified source. |
| No traceable evidence. | `[EVIDENCE:PROJ-001]` links the sentence to a structured record. |

The stronger sentence is only justified because the synthetic example supplies those details. If a real applicant cannot verify a number, the number must be qualified, removed or left out. A better sentence is not permission to invent a better story.

## Why Proof CV

Most application generators optimise for polished-sounding prose. Proof CV optimises for **proof**: the context, the applicant's actual contribution, the method, the outcome and the source. It separates drafting from verification and final approval.

### Operating safeguards

- No invented employers, degrees, dates, metrics, responsibilities, publications, awards or eligibility.
- Material claims should map to an evidence record or remain explicitly unresolved.
- “Led”, “owned”, “managed”, “coordinated”, “contributed” and “supported” are not interchangeable.
- Estimates are labelled; unverified and disputed claims are not silently upgraded.
- No AI-detector evasion, fake quirks or deliberate errors.
- ATS checks test text extraction and structure only; they do not predict ranking or selection.
- No application is submitted, sent, signed or accepted by the agent.
- Global by default: local CV conventions, grading systems, legal rules and immigration requirements must be checked against current primary sources.

## Quick start

### Option A1, add as a Claude Code marketplace (in-app)

In Claude Code, open **Settings -> Plugins -> Add marketplace** and paste:

```
https://github.com/Harrypatria/proof-cv
```

Claude Code reads [.claude-plugin/marketplace.json](.claude-plugin/marketplace.json), lists `proof-cv` as the available plugin and installs it on confirmation.

### Option A, install from npm (fastest)

```bash
npm install proof-cv
```

The package ships the skill files (`SKILL.md`, 14 subskills, 12 templates, schemas, examples, docs, and the portable plugin manifests under `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `.opencode/`). Point your agent's skill loader at `node_modules/proof-cv/SKILL.md`, or copy the folder into your project's own skill location.

Smoke test:

```bash
node -e "console.log(require.resolve('proof-cv/SKILL.md'))"
```

### Option B, install from source with the setup script

```bash
git clone https://github.com/Harrypatria/proof-cv.git
cd proof-cv
./setup.sh
```

On Windows PowerShell:

```powershell
./setup.ps1
```

The installer places the skill in `.agents/skills/proof-cv/` and `.claude/skills/proof-cv/`. In the source repository it uses relative symlinks; for another project it copies the portable skill. It is idempotent for an unchanged installation and refuses to overwrite a different existing skill or user-owned `AGENTS.md` / `GEMINI.md` files.

### Install into another project

```bash
bash /path/to/proof-cv/setup.sh --target /path/to/your-project
```

### Use it with an agent

See [agent-specific installation and validation steps](docs/INSTALLATION.md). Ask naturally, for example:

- “Review this CV against the attached job description. Identify unsupported claims before rewriting anything.”
- “Help me build an evidence ledger for this academic CV. Ask only for missing details.”
- “Rewrite these experience bullets without exaggerating my role or inventing metrics.”
- “Check consistency between my CV, cover letter and application answers.”
- “Prepare interview stories from my verified evidence and flag gaps.”

The master skill routes to the relevant specialist module instead of loading all modules at once.

## The workflow

```text
INTAKE
  ↓
TARGET DECODING ──→ criteria / eligibility / instructions
  ↓
EVIDENCE LEDGER ──→ source IDs / confidence / confidentiality
  ↓
DRAFTING ──→ CV / résumé / letter / statement / answers
  ↓
NATURAL-VOICE EDIT ──→ specificity without factual inflation
  ↓
QUALITY FIREWALL ──→ fact / consistency / risk / readability checks
  ↓
HUMAN APPROVAL ──→ unresolved assumptions and final content review
  ↓
DOCUMENT BUILD + EXTRACTION QA
  ↓
HANDOFF ──→ applicant submits
```

## 14 specialist subskills

Each subskill is directly callable as a slash command from any Claude harness that installs this plugin. Type `/` and the plugin prefix to see them in the menu:

| # | Slash command | What it produces |
|---:|---|---|
| 01 | `/proof-cv:proof-cv-health-check` | Diagnostic report and prioritised fixes |
| 02 | `/proof-cv:proof-cv-opportunity-decoder` | Requirements and criteria-to-evidence matrix |
| 03 | `/proof-cv:proof-cv-evidence-finder` | Evidence ledger and targeted follow-up questions |
| 04 | `/proof-cv:proof-cv-resume-writer` | Targeted, evidence-linked CV or academic CV |
| 05 | `/proof-cv:proof-cv-letter-writer` | Role or programme-specific cover letter or statement |
| 06 | `/proof-cv:proof-cv-application-helper` | Form answers and outreach drafts |
| 07 | `/proof-cv:proof-cv-natural-voice` | Specific, credible prose without generic filler |
| 08 | `/proof-cv:proof-cv-fact-verifier` | Claim audit with confidence labels |
| 09 | `/proof-cv:proof-cv-consistency-audit` | Discrepancy report across application documents |
| 10 | `/proof-cv:proof-cv-risk-review` | Evidence gaps and risk register |
| 11 | `/proof-cv:proof-cv-document-builder` | Approved DOCX or PDF files |
| 12 | `/proof-cv:proof-cv-ats-readability` | Text extraction and structure report |
| 13 | `/proof-cv:proof-cv-interview-practice` | Evidence-backed answer bank and mock interview |
| 14 | `/proof-cv:proof-cv-tracker` | Application status tracking and offer comparison |

The `proof-cv-` prefix on every command means typing `proof-cv` in the slash menu surfaces the whole family at once, so you can scan the list and pick a subskill by name without remembering the plugin's namespace.

The full workflow is still available as `/proof-cv:proof-cv`, which chains the subskills end-to-end from a blank start. Call individual subskills when you already know which stage you are in; call the main workflow when you want it to route for you.

## Templates and examples

Start with a template, then tailor it to the exact opportunity. Templates are scaffolds, not evidence.

| Template | Purpose |
|---|---|
| [Master profile](templates/01-master-profile.md) | Reusable source of truth for the applicant |
| [Evidence ledger CSV](templates/02-evidence-ledger.csv) | Claims, sources and confidence labels |
| [Target criteria matrix](templates/03-target-criteria-matrix.md) | Match exact requirements to evidence |
| [CV experience bullets](templates/04-cv-experience-bullets.md) | Draft evidence-linked bullets |
| [Academic CV](templates/05-academic-cv.md) | Research and academic structure |
| [Cover letter](templates/06-cover-letter.md) | Targeted letter |
| [Personal statement](templates/07-personal-statement.md) | Admissions/funding statement |
| [Interview story bank](templates/08-interview-story-bank.md) | STAR, CAR and research narratives |
| [Reference request](templates/09-reference-request-email.md) | Respectful referee outreach |
| [Application tracker](templates/10-application-tracker.csv) | Opportunity pipeline |
| [Offer comparison](templates/11-offer-comparison.md) | Compare written offer terms |
| [Evidence gap log](templates/12-evidence-gap-log.md) | Blockers, uncertainties and next actions |

More worked examples:

- [Generic-to-evidence-linked CV bullet](examples/case-studies/reporting-dashboard.md), before/after, source mapping and module trace.
- [Evidence record example](examples/evidence-example.json), structured example marked unverified.
- [Evidence-gate demo](examples/draft-example.md) with [synthetic supported evidence](examples/evidence-supported-demo.json), runnable traceability-gate example.
- [Application plan example](examples/sample-application-plan.md), staged application planning.
- [Academic research profile](examples/case-studies/academic-research-profile.md), accurate authorship, methods and output status.
- [Career transition](examples/case-studies/career-transition.md), present transferable evidence without inventing new job experience.
- [Selection-criteria answer](examples/case-studies/selection-criteria-answer.md), precise ownership language and a focused example.
- [Application record fixture](examples/application-record-example.json), schema-valid, fictional tracker record.

## Validation: do not trust a green check blindly

Run the local checks:

```bash
python scripts/eval_triggers.py
python scripts/validate_repo.py
pytest -q
```

For draft traceability, add evidence markers to claim bullets and run the fail-closed gate:

```bash
python scripts/claim_gate.py examples/draft-example.md --evidence examples/evidence-supported-demo.json --json claim-report.json
```

A passing traceability gate means that every non-empty bullet or numbered list item reference known records with an allowed confidence label. It does **not** establish that a source is authentic or supports the exact wording. Human review of the original source, contribution, calculations, dates and confidentiality remains mandatory.

The included checks have explicit limits:

- Trigger fixtures are structural regression cases; they do not measure live model activation.
- Repository validation checks local packaging and references, not external marketplace acceptance.
- Fact checks use deterministic patterns/string matching, not semantic proof.
- ATS checks inspect extracted text and structure; they do not emulate every ATS or predict ranking.
- No score estimates the probability of a job, admission, funding or interview outcome.

See [Validation and safety boundaries](docs/VALIDATION.md) for the full explanation, [human evaluation rubric](evals/quality-rubric.md) for model/harness tests, and [Tools](docs/TOOLS.md) for command details.

## Agent harnesses

| Harness | Included integration path | Validation status |
|---|---|---|
| Claude Code | `.claude-plugin/plugin.json`, `skills/` | Manifest and skill paths validated locally; run `claude plugin validate .` for host validation |
| OpenAI Agent Plugins / Codex | `plugin.json`, `.codex-plugin/`, `.agents/skills/` | Portable manifest and compatibility overlay parse; live client not tested |
| Cursor | `.cursor-plugin/plugin.json`, `skills/` | Manifest JSON and skill path checked; live client not tested |
| Gemini CLI | `gemini-extension.json`, `GEMINI.md`, `skills/` | Manifest JSON and context path checked; live CLI not tested |
| OpenCode | `.opencode/`, `AGENTS.md`, `skills/` | Portable skill guidance only; not an executable OpenCode plugin |
| Other Agent Skills-compatible agents | `skills/proof-cv/SKILL.md` | Portable skill entry point; host discovery varies |

Platform packaging conventions evolve. Treat these as integration paths, not vendor certification. Validate against each platform's current schema and install in a clean test environment before marketplace publication.

## Repository structure

```text
.
├── SKILL.md                         # root entry point
├── skills/proof-cv/                 # portable skill package
│   ├── SKILL.md
│   ├── subskills/                   # 14 specialist modules
│   └── references/                  # evidence model and style guide
├── subskills/                       # source modules
├── templates/                       # 12 reusable templates
├── examples/                        # schema fixtures and four worked case studies
├── scripts/                         # checks, gates and installers
├── schemas/                         # evidence, application and plugin JSON schemas
├── evals/                           # positive/negative trigger fixtures
├── docs/                            # validation, installation, method, state, compatibility
├── docs/images/                     # annotated browser screenshot
├── .github/workflows/               # Python CI matrix
├── AGENTS.md GEMINI.md              # agent guidance
└── setup.sh setup.ps1               # installers
```

## Development

Python 3.10+:

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows: .venv\Scripts\Activate.ps1
pip install -e '.[test]'
python scripts/eval_triggers.py
python scripts/validate_repo.py
pytest -q
```

Optional document dependencies:

```bash
pip install -e '.[docs]'
```

## Privacy and safety

Do not commit a completed profile, private contact details, identity numbers, financial information, passwords, health information or confidential employer data. Use anonymised evidence where possible. Review `.gitignore` and `git status` before pushing. Proof CV does not provide legal, immigration, recruitment or admissions determinations; verify current rules with primary sources.

## Contributing

Issues and pull requests are welcome. Please include reproducible examples, avoid real personal data, preserve evidence provenance, and add regression tests when changing scripts or safety behaviour. See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## License and attribution

MIT. Proof CV is an independent project. It adapts publicly documented ideas around composable skills, staged workflows and multi-harness packaging; it does not vendor external code or imply affiliation or endorsement. See [METHOD.md](docs/METHOD.md) for the adaptation boundary.

---

If this approach is useful, **fork the repository**, adapt the templates to your context, and **star it** so others can find it. Contributions that improve evidence quality, accessibility and safe validation are especially welcome.
