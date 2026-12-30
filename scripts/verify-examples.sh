#!/usr/bin/env bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1

# Compiles and executes all 12 standalone Blood 0.0.28 examples in an isolated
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
    toolchain: "0.0.28"
    members: ["pkg/*", "examples"]
    grants: [
        Grant { source: .Blood, via: ["http", "schedule"], caps: [.Clock] }
        Grant { source: .Blood, via: ["http", "tls"], caps: [.Fs] }
        Grant { source: .Blood, via: ["http", "tls.io"], caps: [.Fs, .Net] }
        Grant { source: .Blood, via: ["tui", "terminal"], caps: [.Env], allow_ffi: true }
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
run_and_assert "i18n_examples.dataprovider_mf2_bidi.main" "html: [release:V1.0.0] <bdi>יוסי</bdi> shipped Dec 28, 2026, 3:30"
run_and_assert "i18n_examples.units_collation_casing_segments.main" "casing: tr=İSTANBUL/ığdır el=οδος nl=IJsland de=STRASSE"
run_and_assert "i18n_examples.http_middleware.main" "prefix: /greet|LocaleSource.UrlPrefix|lang=\"de\" dir=\"ltr\"|Hallo, Ada!"
run_and_assert "i18n_examples.zoned_datetime.main" "mf2_zoned: Deploy window: July 15, 2026, 12:30:00 Eastern Daylight Time"
run_and_assert "i18n_examples.i18n_gen_tms.main" "gen_keys: 2 has_hero_saved=true"
run_and_assert "i18n_examples.ui_tui_rich_text.main" "tui_ansi: osc8=true js=false"

# Verify docs/GUIDE.md CLI flags against cldrgen.py --help and compile/execute key cookbook snippets + 37-locale Baked vs Blob(core.bdat) differential check!
python3 -B - "$ROOT/docs/GUIDE.md" "$ROOT/tools/cldrgen/cldrgen.py" <<'PY'
import pathlib, re, subprocess, sys

guide = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
help_out = subprocess.check_output([sys.executable, "-B", sys.argv[2], "--help"], text=True)
valid_flags = set(re.findall(r"--[a-z][a-z0-9-]*", help_out))
for line in guide.splitlines():
    if "cldrgen.py" in line:
        for flag in re.findall(r"--[a-z][a-z0-9-]*", line):
            if flag not in valid_flags:
                sys.exit(f"error: docs/GUIDE.md cites unknown cldrgen.py flag `{flag}` (valid: {sorted(valid_flags)})")
print("ok: docs/GUIDE.md CLI flags verified against cldrgen.py --help")
PY

BDAT_CORE="${VERIFY_BDAT_CORE:-$TMP_DIR/cldr48-core.bdat}"
BDAT_FULL="${VERIFY_BDAT_FULL:-$TMP_DIR/cldr48-full.bdat}"
BDAT_SUBSET="$TMP_DIR/cldr48-subset.bdat"
if [[ ! -f "$BDAT_CORE" ]]; then
  python3 -B "$ROOT/tools/cldrgen/cldrgen.py" --profile core --out-bdat "$BDAT_CORE" >/dev/null
fi
if [[ ! -f "$BDAT_FULL" ]]; then
  python3 -B "$ROOT/tools/cldrgen/cldrgen.py" --profile full --out-bdat "$BDAT_FULL" >/dev/null
fi
python3 -B "$ROOT/tools/cldrgen/cldrgen.py" --locales en,es,fr,de,ja,ar --out-bdat "$BDAT_SUBSET" >/dev/null
cat > "$TMP_DIR/examples/99_guide_and_bdat_diff.blood" <<EOF
namespace i18n_examples.guide_and_bdat_diff

pub fn main() fails { i18n.Error, std.Malformed, std.Overflow, std.os.Errno, std.sys.IoError } {
    provide { std.sys.SystemFs, std.sys.Random.Live, std.sys.SystemStdio } {
    let en = i18n.Locale.parse("en-US")?
    let de = i18n.Locale.parse("de-DE")?
    let ar = i18n.Locale.parse("ar-SA")?

    // 1. Live compile + run proof of docs/GUIDE.md cookbook snippets:
    let key = std.crypto.SipKey.random()?
    let cat = i18n.Catalog.with_budget(en, key, 2_097_152u64)
    cat.merge_json(de, r#"{"hello":"Hallo"}"#)?
    let _compiled = cat.compile_with_sip_key(key)?

    let amt = i18n.parse_decimal(de, "1.234.567,89")?
    let _indian = i18n.format_decimal(i18n.Locale.parse("en-IN")?, amt, i18n.NumberOptions.fixed(2u8))

    let d1 = std.time.date(2026i32, 12u8, 24u8)?
    let d2 = std.time.date(2026i32, 12u8, 29u8)?
    let _drng = i18n.format_date_range(de, d1, d2, .YMMMd)

    let parts = i18n.format_mf2_parts(ar, r#"مرحبا {#bold}بالعالم{/bold}"#, [])?
    let .Ok(_rich) = i18n.ui.parts_to_rich_doc(ar, parts.view_of()) else { return () }

    // 2. Live 37-locale DataProvider.Baked vs DataProvider.Blob(cldr48-core.bdat) differential verification:
    let raw = std.bytes.Bytes.from_vec(std.sys.Fs.read("$BDAT_CORE")?)
    let blob = i18n.BlobProvider.from_bytes(move raw)?
    let tags = [
        "en", "es", "fr", "de", "it", "pt", "nl", "ru", "uk", "pl",
        "cs", "sk", "sl", "lt", "sv", "da", "nb", "fi", "ro", "hu", "el",
        "tr", "ar", "he", "fa", "ur", "hi", "bn", "mr", "cy", "th", "vi",
        "id", "zh", "zh-Hant", "ja", "ko",
    ]
    let matched = 0u64
    for tag in tags {
        let loc = i18n.Locale.parse(tag)?
        let (b_sym, b_mon, b_wd, b_am, b_tsep, b_rng, b_sk, b_cur, b_cmp) = provide { i18n.DataProvider.Baked } {
            (
                i18n.DataProvider.number_symbols(loc),
                i18n.DataProvider.month_name(loc, std.time.Month(1u8), false, .Format),
                i18n.DataProvider.weekday_name(loc, std.time.Weekday.Mon, false, .Format),
                i18n.DataProvider.day_period_name(loc, .Am),
                i18n.DataProvider.time_separator(loc),
                i18n.DataProvider.range_pattern(loc),
                i18n.DataProvider.date_skeleton_pattern(loc, .YMMMd),
                i18n.DataProvider.default_currency(loc),
                i18n.DataProvider.format_compact(loc, 1250000i64),
            )
        }
        let (p_sym, p_mon, p_wd, p_am, p_tsep, p_rng, p_sk, p_cur, p_cmp) = provide { i18n.DataProvider.Blob(blob) } {
            (
                i18n.DataProvider.number_symbols(loc),
                i18n.DataProvider.month_name(loc, std.time.Month(1u8), false, .Format),
                i18n.DataProvider.weekday_name(loc, std.time.Weekday.Mon, false, .Format),
                i18n.DataProvider.day_period_name(loc, .Am),
                i18n.DataProvider.time_separator(loc),
                i18n.DataProvider.range_pattern(loc),
                i18n.DataProvider.date_skeleton_pattern(loc, .YMMMd),
                i18n.DataProvider.default_currency(loc),
                i18n.DataProvider.format_compact(loc, 1250000i64),
            )
        }
        if b_sym != p_sym {
            std.sys.Stdio.eprintln("mismatch sym tag=\$tag baked=\$b_sym blob=\$p_sym")
            assert b_sym == p_sym
        }
        if b_mon != p_mon { std.sys.Stdio.eprintln("mismatch mon tag=\$tag baked=\$b_mon blob=\$p_mon"); assert b_mon == p_mon }
        if b_wd != p_wd { std.sys.Stdio.eprintln("mismatch wd tag=\$tag baked=\$b_wd blob=\$p_wd"); assert b_wd == p_wd }
        if b_am != p_am { std.sys.Stdio.eprintln("mismatch am tag=\$tag baked=\$b_am blob=\$p_am"); assert b_am == p_am }
        if b_tsep != p_tsep { std.sys.Stdio.eprintln("mismatch tsep tag=\$tag baked=\$b_tsep blob=\$p_tsep"); assert b_tsep == p_tsep }
        if b_rng != p_rng { std.sys.Stdio.eprintln("mismatch rng tag=\$tag baked=\$b_rng blob=\$p_rng"); assert b_rng == p_rng }
        if b_sk != p_sk { std.sys.Stdio.eprintln("mismatch sk tag=\$tag baked=\$b_sk blob=\$p_sk"); assert b_sk == p_sk }
        if b_cur != p_cur { std.sys.Stdio.eprintln("mismatch cur tag=\$tag baked=\$b_cur blob=\$p_cur"); assert b_cur == p_cur }
        if b_cmp != p_cmp { std.sys.Stdio.eprintln("mismatch cmp tag=\$tag baked=\$b_cmp blob=\$p_cmp"); assert b_cmp == p_cmp }
        matched = matched + 1u64
    }

    // 3. Live full-world cldr48-full.bdat verification across 12 non-core global locales:
    let raw_full = std.bytes.Bytes.from_vec(std.sys.Fs.read("$BDAT_FULL")?)
    let full_blob = i18n.BlobProvider.from_bytes(move raw_full)?
    let global_checks = [
        ("sw", "Januari", "Jumatatu"),
        ("am", "ጃንዋሪ", "ሰኞ"),
        ("is", "janúar", "mánudagur"),
        ("eu", "urtarrila", "astelehena"),
        ("ga", "Eanáir", "Dé Luain"),
        ("af", "Januarie", "Maandag"),
        ("ka", "იანვარი", "ორშაბათი"),
        ("km", "មករា", "ច័ន្ទ"),
        ("lo", "ມັງກອນ", "ວັນຈັນ"),
        ("mn", "нэгдүгээр сар", "даваа"),
        ("ne", "जनवरी", "सोमबार"),
        ("si", "දුරුතු", "සඳුදා"),
    ]
    let full_ok = 0u64
    provide { i18n.DataProvider.Blob(full_blob) } {
        assert i18n.DataProvider.cldr_version() == i18n.CLDR_VERSION
        for (gtag, want_jan, want_mon) in global_checks {
            let gloc = i18n.Locale.parse(gtag)?
            let jan = i18n.DataProvider.month_name(gloc, std.time.Month(1u8), false, .Format)
            let mon = i18n.DataProvider.weekday_name(gloc, std.time.Weekday.Mon, false, .Format)
            assert jan == want_jan
            assert mon == want_mon
            if gtag == "ne" {
                let nsym = i18n.DataProvider.number_symbols(gloc)
                assert nsym.numbering_system == .Deva
            }
            full_ok = full_ok + 1u64
        }
    }

    // 4. Live custom --locales en,es,fr,de,ja,ar subset .bdat pack verification:
    let raw_sub = std.bytes.Bytes.from_vec(std.sys.Fs.read("$BDAT_SUBSET")?)
    let sub_blob = i18n.BlobProvider.from_bytes(move raw_sub)?
    let sub_tags = ["en", "es", "fr", "de", "ja", "ar"]
    let sub_ok = 0u64
    for stag in sub_tags {
        let sloc = i18n.Locale.parse(stag)?
        let (bs, bm) = provide { i18n.DataProvider.Baked } {
            (i18n.DataProvider.number_symbols(sloc), i18n.DataProvider.month_name(sloc, std.time.Month(1u8), false, .Format))
        }
        let (ps, pm) = provide { i18n.DataProvider.Blob(sub_blob) } {
            (i18n.DataProvider.number_symbols(sloc), i18n.DataProvider.month_name(sloc, std.time.Month(1u8), false, .Format))
        }
        assert bs == ps && bm == pm
        sub_ok = sub_ok + 1u64
    }
    provide { i18n.DataProvider.Blob(sub_blob) } {
        // Core locale absent from subset falls back cleanly to baked core; non-core falls back to English root
        let pl_loc = i18n.Locale.parse("pl")?
        assert i18n.DataProvider.month_name(pl_loc, std.time.Month(1u8), false, .Format) == "stycznia"
        let sw_loc = i18n.Locale.parse("sw")?
        assert i18n.DataProvider.month_name(sw_loc, std.time.Month(1u8), false, .Format) == "January"
    }

    std.sys.Stdio.write_out("guide_bdat_diff: ok core=\$matched full=\$full_ok subset=\$sub_ok\n")?
    }
}
EOF
(cd "$TMP_DIR" && blood check --frozen)
run_and_assert "i18n_examples.guide_and_bdat_diff.main" "guide_bdat_diff: ok core=37 full=12 subset=6"

echo "ok: all 12 blood-i18n examples, docs/GUIDE.md snippets, 37-locale core.bdat, 12-locale global full.bdat, and 6-locale subset.bdat verified cleanly"
