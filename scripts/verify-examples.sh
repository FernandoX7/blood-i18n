#!/usr/bin/env bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1

# Compiles and executes all 8 standalone Blood 0.0.26 examples in an isolated
# temporary workspace so the root `i18n` library keeps `caps: []` with zero stdio.

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP_DIR="$(mktemp -d "${TMPDIR:-/tmp}/blood-i18n-examples.XXXXXX")"
trap 'rm -rf "$TMP_DIR"' EXIT

mkdir -p "$TMP_DIR/i18n" "$TMP_DIR/examples"
python3 -B - "$ROOT" "$TMP_DIR/i18n" <<'PY'
import pathlib, shutil, sys

root = pathlib.Path(sys.argv[1])
dst = pathlib.Path(sys.argv[2])
skip_dirs = {"tests", "examples", "tools", ".git", ".blood", "dist"}
for src in sorted(root.rglob("*.blood")):
    rel = src.relative_to(root)
    if rel.as_posix() == "package.blood" or any(part in skip_dirs for part in rel.parts):
        continue
    out = dst / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, out)
PY
grep -v '^[[:space:]]*toolchain:' "$ROOT/package.blood" > "$TMP_DIR/i18n/package.blood"
cp "$ROOT/package.lock" "$TMP_DIR/package.lock"

cp "$ROOT/examples"/*.blood "$TMP_DIR/examples/"
python3 -B - "$ROOT/examples/package.blood" "$TMP_DIR/examples/package.blood" <<'PY'
import pathlib, sys

src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
lines = [line for line in src.splitlines() if not line.lstrip().startswith("toolchain:")]
out = "\n".join(lines).replace('source: .Path { path: ".." }', 'source: .Path { path: "../i18n" }') + "\n"
pathlib.Path(sys.argv[2]).write_text(out, encoding="utf-8")
PY

cat > "$TMP_DIR/workspace.blood" <<'EOF'
Workspace {
    toolchain: "0.0.26"
    members: ["i18n", "examples"]
}
EOF

run_and_assert() {
  local entry="$1"
  local expected="$2"
  local out
  out="$(cd "$TMP_DIR" && blood run --frozen "$entry")"
  if [[ -z "$out" ]]; then
    echo "error: $entry produced empty stdout" >&2
    exit 1
  fi
  if ! printf '%s\n' "$out" | grep -Fq "$expected"; then
    echo "error: $entry output missing expected substring: $expected" >&2
    printf '%s\n' "$out" >&2
    exit 1
  fi
  printf 'ok: %s\n' "$entry"
}

(cd "$TMP_DIR" && blood check --frozen)

run_and_assert "i18n_examples.quickstart.main" "msg: Hallo Ada, 1.234 Dateien gespeichert!"
run_and_assert "i18n_examples.http_negotiation.main" "lookup: zh-Hans"
run_and_assert "i18n_examples.mf2_rich_text.main" 'html: She saved <a href="https://blood-lang.org/docs" target="_blank" rel="noopener noreferrer">3 files</a>'
run_and_assert "i18n_examples.numbers_currency_dates.main" "indian: 12,34,567.89"
run_and_assert "i18n_examples.json_catalog_audit.main" "clean_is_clean: true"
run_and_assert "i18n_examples.localizer_service_pseudo.main" "ar_xb: [ar-XB|rtl] [!! adA rof <strong>selif 3</strong> evaS !!]"
run_and_assert "i18n_examples.dataprovider_mf2_bidi.main" "html: [release:V0.4.1] <bdi>יוסי</bdi> shipped Dec 28, 2026, 3:30"
run_and_assert "i18n_examples.units_collation_casing_segments.main" "casing: tr=İSTANBUL/ığdır el=οδος nl=IJsland de=STRASSE"

echo "ok: all 8 blood-i18n examples checked and executed cleanly"
