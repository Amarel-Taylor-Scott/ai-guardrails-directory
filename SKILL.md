---
name: ai-guardrails-directory
description: Curated, machine-readable directory and pure-stdlib CLI for discovering, filtering, and exporting LLM guardrails, prompt-injection detectors, claim-consistency auditors, red-teaming scanners, safety classifiers, and moderation APIs.
---

# ai-guardrails-directory

Query, filter, export, and regenerate a curated catalog of LLM guardrails, prompt-injection defenses, claim-consistency and policy contradiction verifiers, PII tools, red-teaming scanners, and safety models using a zero-dependency Python 3.10+ CLI (`guard-dir`).

## Guardrails

- Keep runtime code strictly pure-stdlib with zero third-party dependencies and zero vendored upstream code.
- Record verified SPDX licenses for open-source safety tools (`open_source=True`), community model licenses for open-weight models (`open_source=False`), and `"Proprietary"` for hosted platforms.
- Regenerate `README.md` via `python3 main.py generate` whenever `data.py` or `report.py` changes so `README.md` matches `report.generate()`.
- Use continuous `0-100` Analog Confidence, Signal Strength, and Contention terminology when describing epistemic verification and policy contradiction systems.

## CLI Workflow

1. List all guardrail and safety tools or filter by category/source model:
   `python3 main.py list` or `python3 main.py list --category injection_defense`
2. Search across names, organizations, notes, and tags:
   `python3 main.py search contradiction`
3. Export machine-readable JSON or CSV snapshots:
   `python3 main.py export --format json > guardrails.json`
4. Regenerate `README.md` and run unit tests:
   `python3 main.py generate && python3 -m pytest -q`
