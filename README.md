# OHQS Schema Validator & Linter Web Studio (`instabids/ohqs-validator-studio`)

Zero-dependency, zero-cookie, **100% client-side** browser validator and linter for developers and AI coding agents working with **Open Home Quote Standard (OHQS v1.10.0)** JSON forms, 5-module trade packs, and municipal `.gov` city overlays.

Maintained openly by **InstaBids Labs, Inc.** ([instabids.ai](https://instabids.ai)).

- **Live Interactive Validator Studio (GitHub Pages):** [instabids.github.io/ohqs-validator-studio](https://instabids.github.io/ohqs-validator-studio/)
- **Live Scope Checklists Hub on `instabids.ai`:** [instabids.ai/us/scope-checklists](https://instabids.ai/us/scope-checklists)
- **Live Coverage Matrix on `instabids.ai`:** [instabids.ai/us/scope-checklists/coverage](https://instabids.ai/us/scope-checklists/coverage)
- **GitHub Action CI Validator (`@v1`):** [instabids/ohqs-validate-action](https://github.com/instabids/ohqs-validate-action)
- **Upstream OHQS v1.10.0 Standard:** [instabids/open-home-quote-standard](https://github.com/instabids/open-home-quote-standard)

## Features & Boundaries

- **1-Click OHQS v1.10.0 Sample Loaders:** Load any of the **59 bilingual trade forms**, **57 live 5-module trade packs**, or **71 flagship `.gov` city overlays across 45 U.S. states + DC / 57 cities** — or paste your own custom JSON payload (or load an intentional invalid fixture to inspect failure diagnostics).
- **Structural, RFC 0001 & Hygiene Checks:** Validates `pack_id`/`.job_mode` alignment, unique IDs, strictly ascending `order`, bilingual `{ en, es }` strings across `choice` / `text` / `measurement` / `yes_no` answers, parent-before-child `when` branching (with live interactive branching simulator), official `.gov` overlay URLs, `capture_sha256s`, verbatim public disclaimers, zero dollar prices, and zero email/phone PII patterns.
- **Exports & CI Wiring:** Download a structured JSON validation report or copy a ready-to-paste `instabids/ohqs-validate-action@v1` GitHub Actions workflow.
- **Zero Cookies, Zero Browser Storage, Zero Telemetry:** Everything runs locally in browser memory.

## Validation

```bash
python3 tests/validate_validator_studio.py
```

## Licenses

- **Studio HTML/CSS/JS Code & Validation Script:** [MIT License](LICENSE)
- **Bundled OHQS v1.10.0 Sample Snapshots:** [CC BY 4.0](DATA-LICENSE.md)
