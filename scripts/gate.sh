#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "==> [1/8] Harness drift, ownership, modularity, hygiene & shell syntax"
python3 scripts/check-harness.py
for f in scripts/*.sh .githooks/*; do
  bash -n "$f"
done

echo "==> [2/8] blood check"
blood check

echo "==> [3/8] blood lint --dead"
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
  --entry i18n.bench_catalog_from_json

echo "==> [4/8] blood test (dev + VM fuzz seeds)"
blood test

echo "==> [5/8] blood test --release --guard"
blood test --release --guard --skip-tag fuzz

echo "==> [6/8] Verify zero FFI / caps: [] manifest contract"
python3 - <<'PY'
import pathlib, sys
manifest = pathlib.Path("package.blood").read_text(encoding="utf-8")
if "caps: []" not in manifest:
    sys.exit("error: package.blood must declare caps: []")
if "allow_ffi" in manifest or "ffi:" in manifest:
    sys.exit("error: package.blood must remain pure Blood with zero FFI")
print("ok: pure Blood caps: [] manifest verified")
PY

echo "==> [7/8] Standalone runnable examples verification"
./scripts/verify-examples.sh

echo "==> [8/8] Mechanical zero-import wasm32-unknown-unknown verification"
./scripts/verify-wasm.sh

echo "All 8 verification stages passed."
