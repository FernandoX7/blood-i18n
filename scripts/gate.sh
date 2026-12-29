#!/usr/bin/env bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "==> [1/8] Harness drift, arch boundaries, sensor tests, CLDR determinism, hygiene & shell syntax"
python3 -B scripts/check-harness.py
python3 -B scripts/check-arch.py
python3 -B scripts/test-sensors.py
python3 -B tools/cldrgen/cldrgen.py --check
python3 -B tools/conformancegen/conformancegen.py --check
for f in scripts/*.sh .githooks/*; do
  bash -n "$f"
done

echo "==> [2/8] blood check"
blood check

echo "==> [3/8] blood lint --dead + lexicon zero-findings check"
blood lint --dead \
  --entry i18n.bench_locale_parse \
  --entry i18n.bench_negotiate_lookup \
  --entry i18n.bench_plural_cardinal \
  --entry i18n.bench_format_number_indian \
  --entry i18n.bench_format_currency_decimal \
  --entry i18n.bench_format_message_plural_html \
  --entry i18n.bench_plural_arabic_slovenian \
  --entry i18n.bench_parse_decimal_de \
  --entry i18n.bench_mf2_match_markup \
  --entry i18n.bench_catalog_from_json \
  --entry i18n.bench_compiled_message_plural_html \
  --entry i18n.bench_compiled_mf2_match_markup \
  --entry i18n.bench_compiled_catalog_format_into \
  --entry i18n.bench_translator_from_compiled \
  --entry i18n.bench_localizer_catalog_html_into \
  --entry i18n.bench_parse_decimal_arab \
  --entry i18n.bench_data_provider_baked \
  --entry i18n.bench_text_direction_detect \
  --entry i18n.bench_compiled_mf2_datetime_bidi \
  --entry i18n.bench_format_measure_into \
  --entry i18n.bench_format_duration_into \
  --entry i18n.bench_format_ranges_into \
  --entry i18n.bench_format_date_skeleton_into \
  --entry i18n.bench_collator_ascii_simd \
  --entry i18n.bench_collator_unicode_sort_key_into \
  --entry i18n.bench_case_map_locale_into \
  --entry i18n.bench_segmenter_word_sentence \
  --entry i18n.bench_catalog_from_arb \
  --entry i18n.bench_catalog_from_xliff_po \
  --entry i18n.bench_i18n_gen_codegen
python3 -B - <<'PY'
import json, subprocess, sys

res = subprocess.run(["blood", "lint", "--json"], capture_output=True, text=True, check=False)
data = None
if res.stdout.strip():
    try:
        data = json.loads(res.stdout)
    except json.JSONDecodeError as exc:
        sys.exit(f"error: blood lint --json produced invalid JSON (exit {res.returncode}): {exc}")
if isinstance(data, dict):
    findings = data.get("findings")
    count = data.get("count")
    if isinstance(findings, list):
        for item in findings:
            span = item.get("span", {}) if isinstance(item, dict) else {}
            print(
                f"{span.get('file', '?')}:{span.get('line', '?')}: [{item.get('rule')}] {item.get('message')}",
                file=sys.stderr,
            )
    if res.returncode != 0 or count != 0 or findings != []:
        sys.exit(f"error: blood lint (lexicon: true) failed (exit {res.returncode}, count={count!r})")
elif res.returncode != 0:
    detail = res.stderr.strip() or res.stdout.strip()
    sys.exit(f"error: blood lint --json exited {res.returncode}: {detail}")
else:
    sys.exit("error: blood lint --json returned unexpected empty or non-object payload")
print("ok: blood lint (lexicon: true) reported 0 findings")
PY

echo "==> [4/8] blood test (dev + VM fuzz seeds)"
blood test

echo "==> [5/8] blood test --release --guard"
blood test --release --guard --skip-tag fuzz

echo "==> [6/8] Verify zero FFI / caps: [] manifest contract"
python3 -B - <<'PY'
import pathlib, re, sys
sys.path.insert(0, "scripts")
from blood_lexer import strip_blood_comments_only
manifest = strip_blood_comments_only(pathlib.Path("package.blood").read_text(encoding="utf-8"))
caps = [m.group(1).strip() for m in re.finditer(r"\bcaps\s*:\s*\[([^\]]*)\]", manifest)]
if not caps or any(c != "" for c in caps):
    sys.exit("error: package.blood must declare only caps: []")
if re.search(r"\b(?:test_caps\s*:\s*\[\s*[^\s\]]|grants\s*:|ffi\s*:|allow_ffi\b|allow_callbacks\b)", manifest):
    sys.exit("error: package.blood must remain pure Blood with zero grants/FFI")
print("ok: pure Blood caps: [] manifest verified")
PY

echo "==> [7/8] Standalone runnable examples & i18n.gen golden codegen verification"
./scripts/verify-examples.sh
./scripts/verify-codegen.sh

echo "==> [8/8] Mechanical zero-import wasm32-unknown-unknown & size-budget verification"
./scripts/verify-wasm.sh

echo "All 8 verification stages passed."
