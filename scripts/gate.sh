#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "==> [1/7] File-size modularity (<= 650 hard, <= 500 soft), em-dash, and local-path hygiene"
python3 - <<'PY'
import pathlib
import sys

root = pathlib.Path.cwd()
errors = []
warnings = []
em_dash = "\u2014"
home_prefixes = [chr(47) + "Users" + chr(47), chr(47) + "home" + chr(47)]

exts = {".blood", ".py", ".sh", ".md", ".yml", ".yaml"}
for p in sorted(root.rglob("*")):
    if not p.is_file():
        continue
    rel = p.relative_to(root)
    if any(part in {".git", ".blood", "dist"} for part in rel.parts):
        continue
    if p.suffix not in exts:
        continue
    text = p.read_text(encoding="utf-8")
    lines = text.splitlines()
    if p.suffix in {".blood", ".py", ".sh"}:
        if len(lines) > 650:
            errors.append(f"{rel}: {len(lines)} lines exceeds 650-line hard limit")
        elif len(lines) > 500:
            warnings.append(f"{rel}: {len(lines)} lines exceeds 500-line soft target")
    if em_dash in text:
        errors.append(f"{rel}: contains forbidden em dash (U+2014)")
    for prefix in home_prefixes:
        if prefix in text:
            errors.append(f"{rel}: contains local home path prefix {prefix!r}")

for w in warnings:
    print(f"warn: {w}")
if errors:
    for e in errors:
        print(f"error: {e}", file=sys.stderr)
    sys.exit(1)
print("ok: hygiene checks passed")
PY

for s in scripts/*.sh; do
  bash -n "$s"
done

echo "==> [2/7] blood check"
blood check

echo "==> [3/7] blood lint --dead"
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

echo "==> [4/7] blood test (dev + VM fuzz seeds)"
blood test

echo "==> [5/7] blood test --release --guard"
blood test --release --guard --skip-tag fuzz

echo "==> [6/7] Verify zero FFI / caps: [] manifest contract"
python3 - <<'PY'
import pathlib, sys
manifest = pathlib.Path("package.blood").read_text(encoding="utf-8")
if "caps: []" not in manifest:
    sys.exit("error: package.blood must declare caps: []")
if "allow_ffi" in manifest or "ffi:" in manifest:
    sys.exit("error: package.blood must remain pure Blood with zero FFI")
print("ok: pure Blood caps: [] manifest verified")
PY

echo "==> [7/7] Mechanical zero-import wasm32-unknown-unknown verification"
./scripts/verify-wasm.sh

echo "All gates passed."
