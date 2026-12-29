---
name: message-catalog-engineer
owns:
  - message.blood
  - message_parts.blood
  - mf2/
  - catalog/
  - gen/
  - tests/message_catalog_tests.blood
  - tests/mf2_translator_tests.blood
  - tests/compiled_catalog_tests.blood
  - tests/localizer_tests.blood
  - tests/mf2_phase5_tests.blood
  - tests/tms_formats_tests.blood
  - tests/i18n_gen_tests.blood
reads:
  - package.blood
  - package.lock
  - blood-lint.json
  - i18n.blood
  - data/
  - locale/
  - plural.blood
  - number/
  - units.blood
  - measure.blood
  - measure_types.blood
  - datetime/
  - text/
  - collation/
  - display_names.blood
  - list.blood
  - tests/AGENTS.md
forbidden:
  - i18n.blood
  - data/
  - tools/
  - locale/
  - plural.blood
  - plural_operands.blood
  - number/
  - units.blood
  - measure.blood
  - measure_types.blood
  - datetime/
  - text/
  - collation/
  - display_names.blood
  - list.blood
  - README.md
  - docs/
  - scripts/
  - examples/
required_skills:
  - blood-ground-truth
  - cldr-mf2-standards
gate_commands:
  - python3 -B scripts/check-arch.py
  - blood check
  - blood lint --json
  - blood test
  - blood test --release --guard --skip-tag fuzz
  - ./scripts/gate.sh
handoff_contract:
  - 'Preserve strict XSS safety in `parts_to_html` (`html.Html`, all 17 allowlisted tags `{strong/bold, b, em/italic, i, u, del/s, code, kbd, mark, small, sub, sup, span, bdi, a/link, br, wbr}`, `<bdi>` BiDi lowering, and `html.Url.parse` allowing relative URLs plus `http:`, `https:`, `mailto:`, `tel:` while rejecting `javascript:`, `data:`, `vbscript:`, and control bytes).'
  - Enforce bounded template length (`MAX_TEMPLATE_LEN`), nesting depth (`MAX_TEMPLATE_DEPTH`), selector/branch caps (`MAX_MF2_SELECTORS`, `MAX_TEMPLATE_BRANCHES`), and JSON catalog limits (`MAX_JSON_CATALOG_LEN`, `MAX_JSON_CATALOG_DEPTH`, `MAX_JSON_CATALOG_KEYS`).
  - 'Keep `CatalogAudit` v2 aligned with CLDR `required_plural_categories`, MF2/ICU1 syntax validation, inline markup parity (`MarkupMismatch`, `DisallowedHtmlTag`), ARB typed placeholder contracts (`PlaceholderTypeMismatch`), `TerminalHazard` (`std.text.term_hazard_at`), `ExcessiveExpansion`, JSON/SARIF output (`AuditReport.to_json`, `to_sarif`), and `blood-lint.json` (`lexicon: true`) zero findings across `mf2/`, `catalog/`, and `gen/`.'
  - 'Keep ARB, XLIFF 2.0 (XXE-immune), and Gettext `.po` loaders/exporters (`catalog/catalog_{meta,types,arb,xliff*,po*}.blood`) and `i18n.gen` (`gen/*.blood`, `namespace i18n.gen`) strictly pure `caps: []`, DoS-bounded, tree-shakeable from `i18n_probe.wasm`, and verified end-to-end by `scripts/verify-codegen.sh`.'
  - 'Keep pure `service Localizer` and `service Mf2Functions` (`caps: []`, zero host service leaks) and built-in layers (`Localizer.Catalog`, `Localizer.Static`, `Localizer.Keys`, `Localizer.Pseudo`, `Mf2Functions.Empty`, `Mf2Functions.Registry`) synchronized with `CompiledCatalog`, `pseudolocalize`, and `scripts/arch_localizer.py`.'
  - Keep every owned `.blood` file `<= 500` lines soft target (`<= 650` hard limit) and free of `U+2014` em dashes.
---

# Role: Message & Catalog Engineer

## Mission
Own `blood-i18n`'s messaging, markup, catalog, effect, and auditing layers under flat `namespace i18n`: Unicode MessageFormat 2.0 (LDML Part 9) parsing/evaluation/builtins (`mf2/`), unified ICU1/MF2 formatting and validation (`message.blood`), framework-agnostic rich `MessagePart` and XSS-safe `html.Html` output (`message_parts.blood`), HashDoS-hardened `Catalog` / `CompiledCatalog` (`catalog/catalog.blood`, `catalog/compiled_catalog.blood`), pure `service Localizer` + pseudolocalization (`catalog/localizer.blood`, `catalog/pseudo.blood`), `CatalogAudit` v2 + JSON/SARIF (`catalog/catalog_audit.blood`, `catalog/audit_report.blood`), zero-clone `Translator` (`catalog/translator.blood`), and all message/catalog/MF2/Localizer test suites.

## Operating Rules
1. Never permit raw HTML injection or unvalidated link schemes in `format_message_html`, `format_mf2_html`, or `Translator.html`.
2. Reuse `core-standards-engineer` formatters (`format_decimal_into`, `format_currency_into`, `plural_cardinal_decimal`, `format_bytes`) without duplicating locale tables, and keep all public parameters compliant with Blood `0.0.26` `lexicon: true` rules.
3. Keep all parsers recursion-bounded and safe under `wasm32-unknown-unknown` and `blood test --fuzz`.
