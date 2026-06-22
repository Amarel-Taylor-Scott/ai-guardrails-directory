# Contributing

This is a curated directory of public **LLM guardrails & safety tooling**.
Listings are pointers to upstream repos/homepages/model cards (name, org,
category, license) — no third-party code is vendored.

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Tool(...)` with the correct category, the
   `open_source` flag, the EXACT license (or `"Proprietary"` / a community license
   like `"Llama Community License"` for open-weight models), a short note, and the
   canonical link. Omit anything you can't verify.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the project / model card.

## Quality bar

- Keep the focus on **safety/security guardrails** (validation, PII, injection
  defense, red-teaming, safety models, moderation).
- Record the EXACT license; open-weight models carry community licenses that are
  not OSI open source — mark them accordingly (`open_source = False`).
- `python main.py generate` must leave `README.md` unchanged in CI.
