#!/usr/bin/env bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1

# Compiles and executes all 12 standalone Blood 0.0.26 examples in an isolated
# temporary workspace so core `i18n` keeps `caps: []` with zero stdio.

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP_DIR="$(mktemp -d "${TMPDIR:-/tmp}/blood-i18n-examples.XXXXXX")"
trap 'rm -rf "$TMP_DIR"' EXIT

mkdir -p "$TMP_DIR/pkg" "$TMP_DIR/examples"
python3 -B - "$ROOT" "$TMP_DIR/pkg" <<'PY'
import pathlib, shutil, sys

root = pathlib.Path(sys.argv[1])
dst_pkg = pathlib.Path(sys.argv[2])
skip_dirs = {"tests", ".git", ".blood", "dist"}
for member in ("i18n", "i18n_time", "i18n_http", "i18n_ui", "i18n_tui"):
    src_root = root / "pkg" / member
    dst_root = dst_pkg / member
    dst_root.mkdir(parents=True, exist_ok=True)
    for src in sorted(src_root.rglob("*.blood")):
        rel = src.relative_to(src_root)
        if rel.as_posix() == "package.blood" or any(part in skip_dirs for part in rel.parts):
            continue
        out = dst_root / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, out)
    manifest = src_root / "package.blood"
    lines = [ln for ln in manifest.read_text(encoding="utf-8").splitlines() if not ln.lstrip().startswith("toolchain:")]
    (dst_root / "package.blood").write_text("\n".join(lines) + "\n", encoding="utf-8")
PY
cp "$ROOT/package.lock" "$TMP_DIR/package.lock"

cp "$ROOT/examples"/*.blood "$TMP_DIR/examples/"
python3 -B - "$ROOT/examples/package.blood" "$TMP_DIR/examples/package.blood" <<'PY'
import pathlib, re, sys

src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
lines = [line for line in src.splitlines() if not line.lstrip().startswith("toolchain:")]
text = "\n".join(lines) + "\n"
m = re.search(r"\n[ \t]*grants\s*:\s*\[", text)
if m:
    depth, i, n = 0, m.end() - 1, len(text)
    while i < n:
        if text[i] == "[":
            depth += 1
        elif text[i] == "]":
            depth -= 1
            if depth == 0:
                text = text[: m.start()] + text[i + 1 :]
                break
        i += 1
pathlib.Path(sys.argv[2]).write_text(text, encoding="utf-8")
PY

cat > "$TMP_DIR/workspace.blood" <<'EOF'
Workspace {
    toolchain: "0.0.26"
    members: ["pkg/*", "examples"]
    grants: [
        Grant { via: ["http", "schedule"], caps: [.Clock] }
        Grant { via: ["http", "tls"], caps: [.Fs] }
        Grant { via: ["http", "tls.io"], caps: [.Fs, .Net] }
        Grant { via: ["tui", "terminal"], caps: [.Env], allow_ffi: true }
    ]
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

(cd "$TMP_DIR" && blood pkg lock --offline >/dev/null && blood check --frozen)

run_and_assert "i18n_examples.quickstart.main" "msg: Hallo Ada, 1.234 Dateien gespeichert!"
run_and_assert "i18n_examples.http_negotiation.main" "lookup: zh-Hans"
run_and_assert "i18n_examples.mf2_rich_text.main" 'html: She saved <a href="https://blood-lang.org/docs" target="_blank" rel="noopener noreferrer">3 files</a>'
run_and_assert "i18n_examples.numbers_currency_dates.main" "indian: 12,34,567.89"
run_and_assert "i18n_examples.json_catalog_audit.main" "clean_is_clean: true"
run_and_assert "i18n_examples.localizer_service_pseudo.main" "ar_xb: [ar-XB|rtl] [!! adA rof <strong>selif 3</strong> evaS !!]"
run_and_assert "i18n_examples.dataprovider_mf2_bidi.main" "html: [release:V0.4.1] <bdi>יוסי</bdi> shipped Dec 28, 2026, 3:30"
run_and_assert "i18n_examples.units_collation_casing_segments.main" "casing: tr=İSTANBUL/ığdır el=οδος nl=IJsland de=STRASSE"
run_and_assert "i18n_examples.http_middleware.main" "prefix: /greet|LocaleSource.UrlPrefix|lang=\"de\" dir=\"ltr\"|Hallo, Ada!"
run_and_assert "i18n_examples.zoned_datetime.main" "mf2_zoned: Deploy window: July 15, 2026, 12:30:00 Eastern Daylight Time"
run_and_assert "i18n_examples.i18n_gen_tms.main" "gen_keys: 2 has_hero_saved=true"
run_and_assert "i18n_examples.ui_tui_rich_text.main" "tui_ansi: osc8=true js=false"

echo "ok: all 12 blood-i18n examples checked and executed cleanly"
