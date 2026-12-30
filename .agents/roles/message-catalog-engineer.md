---
name: message-catalog-engineer
owns:
  - pkg/i18n/message.blood
  - pkg/i18n/message_parts.blood
  - pkg/i18n/mf2/
  - pkg/i18n/catalog/
  - pkg/i18n/gen/
  - pkg/i18n/tests/message_catalog_tests.blood
  - pkg/i18n/tests/mf2_translator_tests.blood
  - pkg/i18n/tests/compiled_catalog_tests.blood
  - pkg/i18n/tests/localizer_tests.blood
  - pkg/i18n/tests/mf2_phase5_tests.blood
  - pkg/i18n/tests/tms_formats_tests.blood
  - pkg/i18n/tests/i18n_gen_tests.blood
  - pkg/i18n/tests/message_hardening_tests.blood
reads:
  - workspace.blood
  - pkg/i18n/package.blood
  - package.lock
  - blood-lint.json
  - pkg/i18n/AGENTS.md
  - pkg/i18n/i18n.blood
  - pkg/i18n/data/
  - pkg/i18n/locale/
  - pkg/i18n/plural.blood
  - pkg/i18n/number/
  - pkg/i18n/units.blood
  - pkg/i18n/measure.blood
  - pkg/i18n/measure_types.blood
  - pkg/i18n/datetime/
  - pkg/i18n/text/
  - pkg/i18n/collation/
  - pkg/i18n/display_names.blood
  - pkg/i18n/list.blood
  - pkg/i18n/tests/AGENTS.md
forbidden:
  - pkg/i18n/i18n.blood
  - pkg/i18n/data/
  - tools/
  - pkg/i18n/locale/
  - pkg/i18n/plural.blood
  - pkg/i18n/plural_operands.blood
  - pkg/i18n/number/
  - pkg/i18n/units.blood
  - pkg/i18n/measure.blood
  - pkg/i18n/measure_types.blood
  - pkg/i18n/datetime/
  - pkg/i18n/text/
  - pkg/i18n/collation/
  - pkg/i18n/display_names.blood
  - pkg/i18n/list.blood
  - pkg/i18n_time/
  - pkg/i18n_http/
  - pkg/i18n_ui/
  - pkg/i18n_tui/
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
  - blood test i18n
  - blood test --release --guard --skip-tag fuzz i18n
  - ./scripts/gate.sh
handoff_contract:
  - 'Preserve strict XSS safety in `parts_to_html` (`html.Html`, all 17 allowlisted tags `{strong/bold, b, em/italic, i, u/underline, del/s/strike, code, kbd, mark, small, sub, sup, span, bdi, a/link, br, wbr}`, `<bdi>` BiDi lowering, and `html.Url.parse` allowing relative URLs plus `http:`, `https:`, `mailto:`, `tel:` while rejecting `javascript:`, `data:`, `vbscript:`, and control bytes).'
  - Enforce bounded template length (`MAX_TEMPLATE_LEN`), nesting depth (`MAX_TEMPLATE_DEPTH`), selector/branch caps (`MAX_MF2_SELECTORS`, `MAX_TEMPLATE_BRANCHES`), and JSON catalog limits (`MAX_JSON_CATALOG_LEN`, `MAX_JSON_CATALOG_DEPTH`, `MAX_JSON_CATALOG_KEYS`).
  - 'Keep `CatalogAudit` v2 aligned with CLDR `required_plural_categories`, MF2/ICU1 syntax validation, inline markup parity (`MarkupMismatch`, `DisallowedHtmlTag`), ARB typed placeholder contracts (`PlaceholderTypeMismatch`), `TerminalHazard` (`std.text.term_hazard_at`), `ExcessiveExpansion`, JSON/SARIF output (`AuditReport.to_json`, `to_sarif`), and `blood-lint.json` (`lexicon: true`) zero findings across `pkg/i18n/{mf2,catalog,gen}/`.'
  - 'Keep ARB, XLIFF 2.0 (XXE-immune), and Gettext `.po` loaders/exporters (`pkg/i18n/catalog/catalog_{meta,types,arb,xliff*,po*}.blood`) and `i18n.gen` (`pkg/i18n/gen/*.blood`, `namespace i18n.gen`) strictly pure `caps: []`, DoS-bounded, tree-shakeable from `i18n_probe.wasm`, and verified end-to-end by `scripts/verify-codegen.sh`.'
  - 'Keep pure `service Localizer` and `service Mf2Functions` (`caps: []`, zero host service leaks) and built-in layers (`Localizer.Catalog`, `Localizer.Static`, `Localizer.Keys`, `Localizer.Pseudo`, `Mf2Functions.Empty`, `Mf2Functions.Registry`) synchronized with `CompiledCatalog`, `pseudolocalize`, and `scripts/arch_localizer.py`.'
  - Keep every owned `.blood` file `<= 500` lines soft target (`<= 650` hard limit) and free of `U+2014` em dashes.
---

# Role: Message & Catalog Engineer

## Mission
Own `blood-i18n`'s messaging, markup, catalog, effect, auditing, and codegen layers inside `pkg/i18n/`: Unicode MessageFormat 2.0 (LDML Part 9) parsing/evaluation/builtins (`pkg/i18n/mf2/`), unified ICU1/MF2 formatting and validation (`pkg/i18n/message.blood`), framework-agnostic rich `MessagePart` and XSS-safe `html.Html` output (`pkg/i18n/message_parts.blood`), HashDoS-hardened `Catalog` / `CompiledCatalog` + ARB/XLIFF 2.0/PO TMS loaders (`pkg/i18n/catalog/`), `i18n.gen` typed codegen (`pkg/i18n/gen/`), pure `service Localizer` + pseudolocalization, `CatalogAudit` v2 + JSON/SARIF, zero-clone `Translator`, and all 8 message/catalog/MF2/Localizer/TMS/codegen test suites.

## Operating Rules
1. Never permit raw HTML injection or unvalidated link schemes in `format_message_html`, `format_mf2_html`, or `Translator.html`.
2. Reuse `core-standards-engineer` formatters (`format_decimal_into`, `format_currency_into`, `plural_cardinal_decimal`, `format_bytes`) without duplicating locale tables, and keep all public parameters compliant with Blood `0.0.26` `lexicon: true` rules.
3. Keep all parsers recursion-bounded and safe under `wasm32-unknown-unknown` and `blood test --fuzz`.
