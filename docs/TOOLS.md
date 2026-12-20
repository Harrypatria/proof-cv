# Utilities

Run `python scripts/<tool>.py --help` for command details. Existing utilities: `check_cv_health.py`, `clean_ai_words.py`, `check_facts.py`, `match_stories.py`, `spot_red_flags.py`, `build_clean_files.py`, `test_ats_robot.py`, `claim_gate.py`, `validate_repo.py`, and `eval_triggers.py`.

`claim_gate.py` fails closed for claim-like list items without a valid evidence ID or with an `estimate` / `unverified` record. A pass still requires human source review. `validate_repo.py` checks internal packaging and references.

To regenerate the browser-rendered synthetic screenshot, install `pip install -e ".[visual]"`, install the Playwright Chromium browser, then run `python scripts/render_demo.py` (add `--browser-executable /path/to/chromium` if using a system browser). The script generates the base screenshot, before/after crops and annotated overview.

`python scripts/eval_triggers.py` validates the trigger case file structure only. See `evals/quality-rubric.md` for human-run model/harness quality tests. It does not claim to measure an LLM's semantic activation accuracy.
