---
name: message-catalog-engineer
owns:
  - message.blood
  - message_parts.blood
  - mf2.blood
  - mf2_builtins.blood
  - mf2_eval.blood
  - catalog.blood
  - catalog_audit.blood
  - translator.blood
  - tests/message_catalog_tests.blood
  - tests/mf2_translator_tests.blood
reads:
  - package.blood
  - package.lock
  - i18n.blood
  - locale.blood
  - plural.blood
  - number.blood
  - currency.blood
  - units.blood
  - datetime.blood
  - relative_time.blood
  - display_names.blood
  - list.blood
  - tests/AGENTS.md
forbidden:
  - i18n.blood
  - locale.blood
  - locale_tables.blood
  - locale_data.blood
  - negotiate.blood
  - plural.blood
  - plural_operands.blood
  - number.blood
  - number_parse.blood
  - currency.blood
  - units.blood
  - datetime.blood
  - datetime_data.blood
  - relative_time.blood
  - display_names.blood
  - display_names_data.blood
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
  - blood test
  - blood test --release --guard --skip-tag fuzz
  - ./scripts/gate.sh
handoff_contract:
  - 'Preserve strict XSS safety in `parts_to_html` (`html.Html`, all 16 allowlisted tags `{strong/bold, b, em/italic, i, u, del/s, code, kbd, mark, small, sub, sup, span, a/link, br, wbr}`, and `html.Url.parse` allowing relative URLs plus `http:`, `https:`, `mailto:`, `tel:` while rejecting `javascript:`, `data:`, `vbscript:`, and control bytes).'
  - Enforce bounded template length (`MAX_TEMPLATE_LEN`), nesting depth (`MAX_TEMPLATE_DEPTH`), selector/branch caps (`MAX_MF2_SELECTORS`, `MAX_TEMPLATE_BRANCHES`), and JSON catalog limits (`MAX_JSON_CATALOG_LEN`, `MAX_JSON_CATALOG_DEPTH`, `MAX_JSON_CATALOG_KEYS`).
  - Keep `CatalogAudit` aligned with CLDR `required_plural_categories` and MF2/ICU1 syntax validation.
  - Keep every owned `.blood` file `<= 500` lines soft target (`<= 650` hard limit) and free of `U+2014` em dashes.
---

# Role: Message & Catalog Engineer

## Mission
Own `blood-i18n`'s messaging, markup, catalog, and auditing layers: Unicode MessageFormat 2.0 (LDML Part 9) parsing/evaluation/builtins (`mf2*.blood`), unified ICU1/MF2 formatting and validation (`message.blood`), framework-agnostic rich `MessagePart` and XSS-safe `html.Html` output (`message_parts.blood`), multi-locale `Catalog` and bounded `std.json.Cursor` JSON loading (`catalog.blood`), CLDR plural and placeholder completeness auditing (`catalog_audit.blood`), ergonomic `Translator` (`translator.blood`), and both message/catalog/MF2 test suites.

## Operating Rules
1. Never permit raw HTML injection or unvalidated link schemes in `format_message_html`, `format_mf2_html`, or `Translator.html`.
2. Reuse `core-standards-engineer` formatters (`format_decimal_into`, `format_currency_into`, `plural_cardinal_decimal`, `format_bytes`) without duplicating locale tables.
3. Keep all parsers recursion-bounded and safe under `wasm32-unknown-unknown` and `blood test --fuzz`.
