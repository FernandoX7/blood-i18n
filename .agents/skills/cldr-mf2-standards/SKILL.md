---
name: cldr-mf2-standards
description: "Verify BCP 47 locales, RFC 9110/4647 negotiation, CLDR v48 6-form plurals, ar/he/fa/ur symbols, Format vs Standalone months, exact decimal.Decimal/ISO 4217 formatting, Unicode MF2 (LDML Part 9), XSS-safe allowlisted HTML, and CatalogAudit parity."
---

# CLDR, RFC, ISO & MessageFormat 2.0 Verification Playbook

## 1. Locale, Negotiation & Plural Standards

- **BCP 47 / RFC 5646 (`locale/locale.blood`, `locale/locale_tables.blood`, `data/cldr_locale.blood`):** Preserve strict canonicalization, CLDR v48 deprecated subtag/script/region aliasing, Chinese implied script rules, CLDR likely subtags, 37-script RTL directionality (`Locale.direction()`, `Locale.is_rtl()`), and `MAX_LOCALE_TAG_LEN` / `MAX_VARIANT_COUNT` caps.
- **RFC 9110 / RFC 4647 (`locale/negotiate.blood`):** Keep exact integer `q` thousandths (`0..=1000`), `;q=0` exclusions, script/region affinity, and `MAX_ACCEPT_LANGUAGE_LEN` / `MAX_ACCEPT_LANGUAGE_ITEMS` caps.
- **CLDR v48 Plurals (`plural.blood`, `plural_operands.blood`, `data/cldr_plurals.blood`):** Verify all 6 categories (`Zero`, `One`, `Two`, `Few`, `Many`, `Other`) on exact `PluralOperands` (`i, v, w, f, t, c`) across all ~224 cardinal, ~108 ordinal, and ~91 `plural_range` rules, keeping `required_plural_categories` synchronized with the rule evaluators.

## 2. Exact Numeric, Currency, Unit, Date, Display & DataProvider Standards

- **Numbers & Parsing (`number/number.blood`, `number/number_parse.blood`, `locale/locale_data.blood`, `data/cldr_numbers.blood`):**
  - Build all formatting and parsing on exact `decimal.Decimal` and `std.i64.unsigned_abs` with zero float drift; verify Western `3,3` vs Indian `3,2` grouping and `MAX_NUMBER_PARSE_LEN`.
  - Keep CLDR v48 numbering systems (`latn`, `arab`, `arabext`, `deva`, `beng`) wired to `-u-nu-*` and `parse_decimal` digit normalization, locale-specific Unicode minus (`U+2212`), and pluralized compact patterns for `ar`/`he`/`fa`/`ur` and all core locales.
- **Currencies & Units (`number/currency.blood`, `data/cldr_currencies.blood`, `units.blood`):** Preserve all 166 active ISO 4217 currencies (0/2/3/4 minor-unit precision) + 255 region defaults, `Standard` vs `Accounting` negative styles, SI/IEC byte tiers, and `\u{00A0}` non-breaking space glue.
- **Dates, Relative Time, Lists & DisplayNames (`datetime/datetime*.blood`, `datetime/relative_time.blood`, `list.blood`, `display_names.blood`, `data/cldr_dates.blood`, `data/cldr_display.blood`):**
  - Keep proleptic Gregorian calendar math on `std.time`, distinguishing `MonthForm.Format`/`CalendarForm.Format` from `Standalone` across months, weekdays, quarters, plus `era_name` and `day_period_name`.
  - Preserve CLDR-pluralized `RelativeStyle.Always` / `Auto`, CLDR `Conjunction`/`Disjunction`/`Unit` lists (including Hebrew conjunction hyphenation), and `Intl.DisplayNames` (`language_name`, `script_name`, `region_name`, `currency_name`).
- **Pure `service DataProvider` (`data/provider.blood`, `data/blob.blood`):** Keep `DataProvider.Baked` and zero-copy `DataProvider.Blob` (`BlobProvider.from_bytes` with `MAX_DATA_BLOB_BYTES` and FNV-1a checksum) strictly `caps: []` with zero host service leaks.

## 3. Unicode MessageFormat 2.0 (LDML Part 9), Rich Markup & CatalogAudit

- **MF2 Semantics (`mf2/mf2.blood`, `mf2/mf2_eval.blood`, `mf2/mf2_builtins.blood`):**
  - Enforce exact lowercase plural selector keys (`zero`, `one`, `two`, `few`, `many`, `other`).
  - Reject forward-referenced and self-referential `.input`/`.local` declarations.
  - Keep `:compact`, `:percent input=ratio`, `:currency`, and `:bytes` selector plural operands aligned with formatted output.
  - Enforce `MAX_TEMPLATE_LEN`, `MAX_TEMPLATE_DEPTH`, `MAX_TEMPLATE_BRANCHES`, `MAX_MF2_DECLS`, and `MAX_MF2_SELECTORS`.
- **XSS-Safe Rich Markup (`message_parts.blood`, `message.blood`):**
  - Allow only the 17 allowlisted tags (`strong/bold`, `b`, `em/italic`, `i`, `u`, `del/s`, `code`, `kbd`, `mark`, `small`, `sub`, `sup`, `span`, `bdi`, `a/link`, `br`, `wbr`).
  - Validate every anchor `href` through `html.Url.parse` (allowing relative URLs plus `http:`, `https:`, `mailto:`, `tel:` while stripping `javascript:`, `data:`, `vbscript:`, and control bytes).
  - Always enforce `rel="noopener noreferrer"` on `target="_blank"` links and escape text/attributes via `html`.
- **Catalog, Effects & Audit (`catalog/catalog.blood`, `catalog/compiled_catalog.blood`, `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood`):**
  - Enforce `MAX_JSON_CATALOG_LEN`, `MAX_JSON_CATALOG_DEPTH`, `MAX_JSON_CATALOG_KEYS`, and `MAX_CATALOG_MAP_BYTES` (`std.SecureMap` + `capacity_bytes`) with atomic failure on malformed JSON.
  - Keep pure `service Localizer` (`Localizer.Catalog`, `Localizer.Static`, `Localizer.Keys`, `Localizer.Pseudo` for `en-XA`/`ar-XB`) strictly `caps: []` with zero host service leaks and XSS-safe `html`/`html_into`.
  - Keep `CatalogAudit` v2 aligned with `required_plural_categories` (`MissingPluralBranch`), `MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard` (`std.text.term_hazard_at`), optional `ExcessiveExpansion`, placeholder parity, ICU1/MF2 syntax, and `AuditReport.to_json()` / `to_sarif()` (`2.1.0`).

## 4. Required Verification

Run after any standards or parser change:

```sh
python3 -B scripts/check-arch.py
blood lint --json
blood test
blood test --release --guard --skip-tag fuzz
blood test --fuzz 10s --tag fuzz
```
