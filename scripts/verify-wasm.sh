#!/usr/bin/env bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1

# Compiles BOTH full interactive AND minimal core-only `wasm32-unknown-unknown` cdylib
# probes against `blood-i18n` (`caps: []`, zero FFI in the library itself), mechanically
# verifies 0 host imports, enforces both WASM byte-size budgets via a pure-Python WASM
# binary section parser + Node.js WebAssembly instantiation (fail-closed when CI=true),
# and writes a `$GITHUB_STEP_SUMMARY` table when running in GitHub Actions.

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
WASM_MAX_BYTES="${WASM_MAX_BYTES:-360000}"
WASM_BASELINE_BYTES=338190
WASM_MINIMAL_MAX_BYTES="${WASM_MINIMAL_MAX_BYTES:-90000}"
WASM_MINIMAL_BASELINE_BYTES=76261

locate_wasm_ld() {
  if [[ -n "${BLOOD_WASM_LD:-}" && -x "${BLOOD_WASM_LD}" ]]; then
    printf '%s\n' "${BLOOD_WASM_LD}"
    return 0
  fi
  for cand in wasm-ld wasm-ld-19 wasm-ld-18 wasm-ld-17; do
    if command -v "$cand" >/dev/null 2>&1; then
      command -v "$cand"
      return 0
    fi
  done
  for cand in /opt/homebrew/opt/lld/bin/wasm-ld /usr/local/opt/lld/bin/wasm-ld /usr/bin/wasm-ld-19 /usr/bin/wasm-ld; do
    if [[ -x "$cand" ]]; then
      printf '%s\n' "$cand"
      return 0
    fi
  done
  if [[ -d "${HOME}/.rustup/toolchains" ]]; then
    local found
    found="$(find "${HOME}/.rustup/toolchains" -maxdepth 8 -name wasm-ld -type f -perm -111 2>/dev/null | sort | tail -n 1 || true)"
    if [[ -n "$found" ]]; then
      printf '%s\n' "$found"
      return 0
    fi
  fi
  return 1
}

WASM_LD="$(locate_wasm_ld || true)"
if [[ -z "$WASM_LD" ]]; then
  echo "error: could not locate wasm-ld (install lld or set BLOOD_WASM_LD)" >&2
  exit 1
fi

TMP_DIR="$(mktemp -d "${TMPDIR:-/tmp}/blood-i18n-wasm.XXXXXX")"
trap 'rm -rf "$TMP_DIR"' EXIT

mkdir -p "$TMP_DIR/i18n" "$TMP_DIR/probe" "$TMP_DIR/core_probe"
python3 -B - "$ROOT/pkg/i18n" "$TMP_DIR/i18n" <<'PY'
import pathlib, shutil, sys

root = pathlib.Path(sys.argv[1])
dst = pathlib.Path(sys.argv[2])
skip_dirs = {"tests", ".git", ".blood", "dist"}
for src in sorted(root.rglob("*.blood")):
    rel = src.relative_to(root)
    if rel.as_posix() == "package.blood" or any(part in skip_dirs for part in rel.parts):
        continue
    out = dst / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, out)
PY
grep -v '^[[:space:]]*toolchain:' "$ROOT/pkg/i18n/package.blood" > "$TMP_DIR/i18n/package.blood"
cp "$ROOT/package.lock" "$TMP_DIR/package.lock"

cat > "$TMP_DIR/workspace.blood" <<'EOF'
Workspace {
    toolchain: "0.0.28"
    members: ["i18n", "probe", "core_probe"]
}
EOF

cat > "$TMP_DIR/probe/package.blood" <<'EOF'
Package {
    name: "i18n_wasm_probe"
    version: "1.2.1"
    caps: []
    deps: [
        Dep { name: "i18n", source: .Path { path: "../i18n" } }
        Dep { name: "decimal", source: .Blood }
        Dep { name: "html", source: .Blood }
    ]
    ffi: Ffi {
        symbols: ["i18n_wasm_smoke"]
    }
}
EOF

cat > "$TMP_DIR/core_probe/package.blood" <<'EOF'
Package {
    name: "i18n_core_wasm_probe"
    version: "1.2.1"
    caps: []
    deps: [
        Dep { name: "i18n", source: .Path { path: "../i18n" } }
        Dep { name: "decimal", source: .Blood }
    ]
    ffi: Ffi {
        symbols: ["i18n_core_smoke"]
    }
}
EOF

(cd "$TMP_DIR" && blood pkg lock --offline >/dev/null)

cat > "$TMP_DIR/probe/probe.blood" <<'EOF'
namespace i18n_wasm_probe

@export("i18n_wasm_smoke")
pub fn i18n_wasm_smoke() -> u32 {
    let .Some(ar) = (try i18n.Locale.parse("ar-SA")).ok() else { return 1u32 }
    if !ar.is_rtl() { return 2u32 }
    if i18n.plural_cardinal_i64(ar, 5i64) != .Few { return 3u32 }

    let .Some(de) = (try i18n.Locale.parse("de-DE")).ok() else { return 4u32 }
    let .Some(parsed) = (try i18n.parse_decimal(de, "1.234,56")).ok() else { return 5u32 }
    if i18n.format_decimal(de, parsed, i18n.NumberOptions.fixed(2u8)) != "1.234,56" { return 6u32 }

    let json = r#"{"msg":{"cta":".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#
    let .Some(en) = (try i18n.Locale.parse("en-US")).ok() else { return 7u32 }
    let .Some(cat) = (try i18n.Catalog.from_json(en, en, json)).ok() else { return 8u32 }
    let .Some(en_hc) = (try i18n.Locale.parse("en-US-u-hc-h23")).ok() else { return 18u32 }
    let .Some(compiled) = (try cat.compile()).ok() else { return 19u32 }
    let tr = i18n.Translator.from_compiled(en_hc, compiled)
    let .Some(rendered) = (try tr.html("msg.cta", [i18n.arg_i64("n", 3i64)])).ok() else { return 9u32 }
    if rendered.as_str() != "Save <strong>3 files</strong>" { return 10u32 }
    let out = std.bytes.Bytes.with_capacity(64u64)
    if (try tr.html_into("msg.cta", [i18n.arg_i64("n", 3i64)], mut out)).is_err() { return 20u32 }
    if (try out.to_str()).ok() != .Some("Save <strong>3 files</strong>") { return 21u32 }
    out.clear()
    let tod = std.time.TimeOfDay { hour: 15u8, minute: 5u8, second: 0u8, nano: 0u32 }
    tr.time_into(tod, .Short, .Auto, mut out)
    if (try out.to_str()).ok() != .Some("15:05") { return 22u32 }
    out.clear()
    let .Some(dt_date) = (try std.time.date(2026i32, 12u8, 26u8)).ok() else { return 23u32 }
    tr.datetime_into(std.time.DateTime { date: dt_date, time: tod }, .Medium, .Short, mut out)
    if (try out.to_str()).ok() != .Some("Dec 26, 2026, 15:05") { return 24u32 }

    let loc_ok = provide { i18n.Localizer.Catalog(en_hc, compiled) } {
        out.clear()
        if (try i18n.Localizer.html_into("msg.cta", [i18n.arg_i64("n", 3i64)], mut out)).is_err() {
            false
        } else {
            (try out.to_str()).ok() == .Some("Save <strong>3 files</strong>") && !i18n.Localizer.is_rtl()
        }
    }
    if !loc_ok { return 25u32 }

    let .Some(pt_br) = (try i18n.Locale.parse("pt-BR")).ok() else { return 11u32 }
    if i18n.endonym(pt_br) != "Português (Brasil)" { return 12u32 }
    if tr.relative(-1i64, .Day, .Auto) != "yesterday" { return 13u32 }

    let .Some(pl) = (try i18n.Locale.parse("pl-PL")).ok() else { return 14u32 }
    if i18n.month_name(pl, std.time.Month(1u8), false) != "styczeń" { return 15u32 }
    if i18n.month_name_with(pl, std.time.Month(1u8), false, .Format) != "stycznia" { return 16u32 }
    if i18n.format_compact(ar, 1_200i64) != "١٫٢\u{00A0}ألف" { return 17u32 }
    let .Some(ar_base) = (try i18n.Locale.parse("ar")).ok() else { return 26u32 }
    if i18n.format_compact(ar_base, 3_000i64) != "3\u{00A0}آلاف" { return 27u32 }
    let prov_ok = provide { i18n.DataProvider.Baked } {
        i18n.DataProvider.plural_range(ar_base, .Zero, .One) == .Zero
            && i18n.DataProvider.cldr_version() == i18n.CLDR_VERSION
    }
    if !prov_ok { return 28u32 }
    let bad_blob = std.bytes.Bytes.new()
    if (try i18n.BlobProvider.from_bytes(move bad_blob)).is_ok() { return 29u32 }

    if i18n.TextDirection.detect("مرحبا") != .Some(.Rtl) { return 30u32 }
    if i18n.TextDirection.detect("12345") != .None { return 31u32 }
    let .Some(bidi_msg) = (try i18n.CompiledMessage.compile(r#"Hello {$u}!"#)).ok() else { return 32u32 }
    if bidi_msg.format_html(en, [i18n.arg_str("u", "أحمد")]).as_str() != "Hello <bdi>أحمد</bdi>!" { return 33u32 }
    let .Some(dt_msg) = (try i18n.CompiledMessage.compile(r#"{$d :date dateStyle=short}"#)).ok() else { return 34u32 }
    if dt_msg.format(en, [i18n.arg_date("d", dt_date)]) != "12/26/2026" { return 35u32 }

    let loc_prov_ok = provide { i18n.DataProvider.Baked, i18n.Mf2Functions.Empty, i18n.Localizer.CatalogWithProviders(en, compiled) } {
        (try i18n.Localizer.t("msg.cta", [i18n.arg_i64("n", 3i64)])).ok() == .Some("Save 3 files")
            && i18n.Localizer.date(dt_date, .Short) == "12/26/2026"
    }
    if !loc_prov_ok { return 36u32 }

    0x18100200u32
}
EOF

cat > "$TMP_DIR/core_probe/probe.blood" <<'EOF'
namespace i18n_core_wasm_probe

@export("i18n_core_smoke")
pub fn i18n_core_smoke() -> u32 {
    let .Some(ar) = (try i18n.Locale.parse("ar-SA")).ok() else { return 1u32 }
    if !ar.is_rtl() { return 2u32 }
    if i18n.plural_cardinal_i64(ar, 5i64) != .Few { return 3u32 }
    let .Some(de) = (try i18n.Locale.parse("de-DE")).ok() else { return 4u32 }
    let .Some(parsed) = (try i18n.parse_decimal(de, "1.234,56")).ok() else { return 5u32 }
    if i18n.format_decimal(de, parsed, i18n.NumberOptions.fixed(2u8)) != "1.234,56" { return 6u32 }
    let .Some(en) = (try i18n.Locale.parse("en-US")).ok() else { return 7u32 }
    if i18n.format_currency_minor(en, 1999i64, .USD, i18n.CurrencyOptions.default()) != "$19.99" { return 8u32 }
    let .Some(d) = (try std.time.date(2026i32, 12u8, 28u8)).ok() else { return 9u32 }
    if i18n.format_date(en, d, .Medium) != "Dec 28, 2026" { return 10u32 }
    0x18100100u32
}
EOF

OUT_WASM="$TMP_DIR/i18n_probe.wasm"
OUT_CORE_WASM="$TMP_DIR/i18n_core_probe.wasm"
(
  cd "$TMP_DIR"
  BLOOD_WASM_LD="$WASM_LD" blood build i18n_wasm_probe \
    --target wasm32-unknown-unknown --emit cdylib --release --opt z --lto full --frozen -o "$OUT_WASM"
  BLOOD_WASM_LD="$WASM_LD" blood build i18n_core_wasm_probe \
    --target wasm32-unknown-unknown --emit cdylib --release --opt z --lto full --frozen -o "$OUT_CORE_WASM"
)

python3 -B - "$OUT_WASM" "$WASM_MAX_BYTES" "$WASM_BASELINE_BYTES" "$OUT_CORE_WASM" "$WASM_MINIMAL_MAX_BYTES" "$WASM_MINIMAL_BASELINE_BYTES" <<'PY'
import os, pathlib, sys

def verify_wasm(path_str: str, label: str, max_bytes: int, baseline: int) -> tuple[int, int, int]:
    data = pathlib.Path(path_str).read_bytes()
    if max_bytes <= 0:
        sys.exit(f"error: {label} budget must be positive, got {max_bytes}")
    if len(data) < 8 or data[:4] != b"\x00asm":
        sys.exit(f"error: {label} output is not a valid WebAssembly binary")
    def read_uleb(buf, pos):
        val = shift = 0
        while pos < len(buf):
            b = buf[pos]; pos += 1
            val |= (b & 0x7F) << shift
            if (b & 0x80) == 0:
                return val, pos
            shift += 7
        sys.exit(f"error: truncated LEB128 in {label}")
    pos, imports_count = 8, 0
    while pos < len(data):
        sec_id = data[pos]; pos += 1
        sec_len, pos = read_uleb(data, pos)
        sec_end = pos + sec_len
        if sec_end > len(data):
            sys.exit(f"error: truncated WebAssembly section in {label}")
        if sec_id == 2:
            imports_count, _ = read_uleb(data, pos)
        pos = sec_end
    if imports_count != 0:
        sys.exit(f"error: expected 0 WebAssembly host imports in {label}, found {imports_count}")
    delta = len(data) - baseline
    sign = "+" if delta >= 0 else ""
    if len(data) > max_bytes:
        sys.exit(
            f"error: {label} {len(data):,} bytes exceeds budget {max_bytes:,} "
            f"(delta vs baseline: {sign}{delta:,} B)"
        )
    print(
        f"ok: {label} verified ({len(data):,} bytes / {max_bytes:,} B budget, "
        f"delta vs baseline: {sign}{delta:,} B, 0 host imports)"
    )
    return len(data), max_bytes, delta

full_sz, full_max, full_d = verify_wasm(sys.argv[1], "full wasm32 binary", int(sys.argv[2]), int(sys.argv[3]))
core_sz, core_max, core_d = verify_wasm(sys.argv[4], "minimal core wasm32 binary", int(sys.argv[5]), int(sys.argv[6]))

summary = os.environ.get("GITHUB_STEP_SUMMARY", "").strip()
if summary:
    with open(summary, "a", encoding="utf-8") as fh:
        fh.write("\n### WebAssembly (`wasm32-unknown-unknown`) Size Budget\n\n")
        fh.write("| Probe | Size (bytes) | Budget (bytes) | Headroom | Host Imports |\n")
        fh.write("|---|---:|---:|---:|---:|\n")
        fh.write(f"| Full Interactive (`i18n_probe.wasm`) | `{full_sz:,}` | `{full_max:,}` | `{full_max - full_sz:,}` B | `0` |\n")
        fh.write(f"| Minimal Core (`i18n_core_probe.wasm`) | `{core_sz:,}` | `{core_max:,}` | `{core_max - core_sz:,}` B | `0` |\n")
PY

if command -v node >/dev/null 2>&1; then
  node - "$OUT_WASM" "$OUT_CORE_WASM" <<'NODE'
const fs = require("fs");
for (const [path, fnName, want] of [
  [process.argv[2], "i18n_wasm_smoke", 0x18100200],
  [process.argv[3], "i18n_core_smoke", 0x18100100],
]) {
  const raw = fs.readFileSync(path);
  const mod = new WebAssembly.Module(raw);
  const imports = WebAssembly.Module.imports(mod);
  if (imports.length !== 0) {
    console.error(`error: expected 0 WASM host imports in ${fnName}, found:`, imports);
    process.exit(1);
  }
  const inst = new WebAssembly.Instance(mod, {});
  if (typeof inst.exports.__wasm_call_ctors === "function") {
    inst.exports.__wasm_call_ctors();
  }
  const res = inst.exports[fnName]() >>> 0;
  if (res !== want) {
    console.error(`error: ${fnName}() returned 0x${res.toString(16)} (expected 0x${want.toString(16)})`);
    process.exit(1);
  }
  console.log(`ok: Node.js WebAssembly.Instance executed ${fnName}() cleanly (0 imports, pass=0x${want.toString(16)})`);
}
NODE
elif [[ -n "${CI:-}" ]]; then
  echo "error: node is required in CI to execute WebAssembly smoke verification" >&2
  exit 1
fi
