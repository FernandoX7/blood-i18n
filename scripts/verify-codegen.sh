#!/usr/bin/env bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1

# End-to-end golden proof for `i18n.gen`:
# 1. Generates Blood modules from multi-format ARB, JSON, XLIFF 2.0, and Gettext `.po` catalogs.
# 2. Compiles and executes the generated code in an isolated consumer package with
#    `blood-lint.json` `{"lexicon": true}` and asserts 0 lint warnings and 0 dead definitions.
# 3. Mechanically proves dead-key detection (`blood lint --dead` flags an uncalled generated key).
# 4. Mechanically proves compile-time type/key safety (`blood check` rejects wrong arg types).

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP_DIR="$(mktemp -d "${TMPDIR:-/tmp}/blood-i18n-codegen.XXXXXX")"
trap 'rm -rf "$TMP_DIR"' EXIT

mkdir -p "$TMP_DIR/i18n" "$TMP_DIR/generator" "$TMP_DIR/consumer" "$TMP_DIR/dead_probe" "$TMP_DIR/type_err_probe"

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
    members: ["i18n", "generator"]
}
EOF

cat > "$TMP_DIR/generator/package.blood" <<'EOF'
Package {
    name: "codegen_runner"
    version: "1.2.1"
    caps: [.Stdio]
    entry: "codegen_runner.main"
    deps: [
        Dep { name: "i18n", source: .Path { path: "../i18n" } }
        Dep { name: "decimal", source: .Blood }
        Dep { name: "html", source: .Blood }
    ]
}
EOF

(cd "$TMP_DIR" && blood pkg lock --offline >/dev/null)

cat > "$TMP_DIR/generator/main.blood" <<'EOF'
namespace codegen_runner

pub fn main() fails { std.sys.IoError } {
    let en_arb = r#"{
  "@@locale": "en-US",
  "nav.home": "Home",
  "@nav.home": { "description": "Primary home navigation link" },
  "hero.welcome": "Welcome, {name}! Saved {count, plural, =0 {no files} one {# file} other {# files}}.",
  "@hero.welcome": {
    "description": "Hero banner greeting",
    "placeholders": {
      "name": { "type": "str", "example": "Ada" },
      "count": { "type": "int", "example": "3" }
    }
  },
  "hero.cta": ".input {$n :number}\n.match $n\none {{Save {#bold}{$n} file{/bold}}}\n* {{Save {#bold}{$n} files{/bold}}}",
  "@hero.cta": {
    "description": "Rich HTML call to action",
    "placeholders": { "n": { "type": "int" } }
  },
  "invoice.total": "Total: $USD {amount, currency, USD}",
  "@invoice.total": {
    "placeholders": { "amount": { "type": "Decimal" } }
  },
  "bidi.user": "User: {$user}",
  "@bidi.user": {
    "placeholders": { "user": { "type": "str" } }
  },
  "tags.html": "Tags: {#bold}{$items :list}{/bold}",
  "@tags.html": {
    "placeholders": { "items": { "type": "List" } }
  },
  "num.html": "Count: {#bold}{$count :number}{/bold}",
  "@num.html": {
    "placeholders": { "count": { "type": "int" } }
  }
}"#

    let de_arb = r#"{
  "@@locale": "de-CH",
  "nav.home": "Startseite",
  "hero.welcome": "Willkommen, {name}! {count, plural, =0 {Keine Dateien} one {# Datei} other {# Dateien}} gespeichert.",
  "hero.cta": ".input {$n :number}\n.match $n\none {{{#bold}{$n} Datei{/bold} speichern}}\n* {{{#bold}{$n} Dateien{/bold} speichern}}",
  "invoice.total": "Gesamt: $USD {amount, currency, USD}",
  "bidi.user": "Benutzer: {$user}",
  "tags.html": "Tags: {#bold}{$items :list}{/bold}",
  "num.html": "Anzahl: {#bold}{$count :number}{/bold}"
}"#

    let res = i18n.gen.generate_from_sources(
        [
            i18n.gen.SourceFile { path: "locales/en.arb", source: en_arb },
            i18n.gen.SourceFile { path: "locales/de.arb", source: de_arb },
        ],
        i18n.gen.CodegenOptions {
            target_namespace: "consumer.msg"
            base_locale: "en-US"
            output_path: "msg.gen.blood"
            emit_mode: .Smart
            emit_into: true
            ..i18n.gen.CodegenOptions.default()
        },
    )
    let .Some(gen_file) = res.file else {
        provide { std.sys.SystemStdio } {
            std.sys.Stdio.eprintln("codegen failed: ${i18n.gen.render_diagnostics(res.diagnostics.view_of())}")
        }
        return ()
    }

    // Verify derived-name collision (`hero` + `hero_html`) is rejected cleanly.
    let col_res = i18n.gen.generate_from_sources(
        [i18n.gen.SourceFile { path: "col.json", locale: .Some("en"), source: r#"{"hero":"{#bold}A{/bold}","hero_html":"B"}"# }],
        i18n.gen.CodegenOptions {
            target_namespace: "consumer.col"
            base_locale: "en"
            emit_mode: .TextAndMarkupHtml
            ..i18n.gen.CodegenOptions.default()
        },
    )
    if col_res.is_ok() || col_res.diagnostics.is_empty() || col_res.diagnostics[0u64].code != .NameCollision {
        provide { std.sys.SystemStdio } {
            std.sys.Stdio.eprintln("error: expected NameCollision for derived hero_html collision")
        }
        return ()
    }

    let en_po = "msgctxt \"po\"\nmsgid \"files\"\nmsgid_plural \"files_p\"\nmsgstr[0] \"{count} file\"\nmsgstr[1] \"{count} files\"\n"
    let pl_po = "msgctxt \"po\"\nmsgid \"files\"\nmsgid_plural \"files_p\"\nmsgstr[0] \"{count} plik\"\nmsgstr[1] \"{count} pliki\"\nmsgstr[2] \"{count} plików\"\nmsgstr[3] \"{count} pliku\"\n"
    let xliff_extra = "<xliff version=\"2.0\" srcLang=\"en-US\" trgLang=\"pl-PL\"><file id=\"f\"><unit id=\"xlf.title\"><segment><source>Reports</source><target>Raporty</target></segment></unit></file></xliff>"
    let res2 = i18n.gen.generate_from_sources(
        [
            i18n.gen.SourceFile { path: "po/en.po", locale: .Some("en-US"), source: en_po },
            i18n.gen.SourceFile { path: "po/pl.po", locale: .Some("pl-PL"), source: pl_po },
            i18n.gen.SourceFile { path: "xliff/pl.xlf", source: xliff_extra },
        ],
        i18n.gen.CodegenOptions {
            target_namespace: "consumer.tms"
            base_locale: "en-US"
            output_path: "tms.gen.blood"
            emit_mode: .Smart
            emit_into: false
            dispatch_mode: .Localizer
            ..i18n.gen.CodegenOptions.default()
        },
    )
    let .Some(gen_tms) = res2.file else {
        provide { std.sys.SystemStdio } {
            std.sys.Stdio.eprintln("tms codegen failed: ${i18n.gen.render_diagnostics(res2.diagnostics.view_of())}")
        }
        return ()
    }

    provide { std.sys.SystemStdio } {
        std.sys.Stdio.write_out("<<<FILE:msg.gen.blood>>>\n${gen_file.content}<<<FILE:tms.gen.blood>>>\n${gen_tms.content}")?
    }
}
EOF

GENERATED_RAW="$(cd "$TMP_DIR" && blood run --frozen codegen_runner.main)"
python3 -B - "$GENERATED_RAW" "$TMP_DIR/consumer" <<'PY'
import pathlib, sys

raw = sys.argv[1]
out_dir = pathlib.Path(sys.argv[2])
marker1 = "<<<FILE:msg.gen.blood>>>\n"
marker2 = "<<<FILE:tms.gen.blood>>>\n"
if marker1 not in raw or marker2 not in raw:
    sys.exit("error: generator did not emit expected generated Blood markers")
part1 = raw.split(marker1, 1)[1]
msg_src, tms_src = part1.split(marker2, 1)
if not msg_src.strip() or not tms_src.strip():
    sys.exit("error: generated Blood source is empty")
(out_dir / "msg.gen.blood").write_text(msg_src, encoding="utf-8")
(out_dir / "tms.gen.blood").write_text(tms_src, encoding="utf-8")
PY

# Stage standalone consumer workspace with strict `lexicon: true` lint.
cat > "$TMP_DIR/consumer/package.blood" <<'EOF'
Package {
    name: "consumer"
    version: "1.2.1"
    caps: [.Stdio]
    entry: "consumer.main"
    deps: [
        Dep { name: "i18n", source: .Path { path: "../i18n" } }
        Dep { name: "decimal", source: .Blood }
        Dep { name: "html", source: .Blood }
    ]
}
EOF

(cd "$TMP_DIR" && blood pkg lock --offline >/dev/null)
printf '{"lexicon": true}\n' > "$TMP_DIR/consumer/blood-lint.json"
cat > "$TMP_DIR/consumer/main.blood" <<'EOF'
namespace consumer

pub fn main() fails { i18n.Error, std.sys.IoError } {
    let en = i18n.Locale.parse("en-US")?
    let de = i18n.Locale.parse("de-CH")?
    let pl = i18n.Locale.parse("pl-PL")?
    let fr = i18n.Locale.parse("fr-FR")?

    let tr_en = i18n.Translator.for_locale(en)
    let tr_de = i18n.Translator.for_locale(de)
    let tr_fr = i18n.Translator.for_locale(fr)

    let amt = (try decimal.Decimal.parse("19.99")).ok() ?? decimal.Decimal.ZERO
    let line1 = consumer.msg.nav_home(tr_de)
    let line2 = consumer.msg.hero_welcome(tr_de, name: "Ada", count: 3i64)
    let line3 = consumer.msg.hero_cta_html(tr_en, n: 3i64).as_str().to_owned()
    let line4 = consumer.msg.hero_cta_html(tr_de, n: 1i64).as_str().to_owned()
    let line5 = consumer.msg.invoice_total(tr_en, amount: amt)
    let line6 = consumer.msg.bidi_user(tr_en, user: "أحمد")
    let line7 = consumer.msg.nav_home(tr_fr)
    let (line8, line9) = provide { i18n.Localizer.Static(pl) } {
        (consumer.tms.po_files(count: 5i64), consumer.tms.xlf_title())
    }
    let line10 = consumer.msg.tags_html_html(tr_en, items: ["<b>A</b>", "C & D"]).as_str().to_owned()
    let line11 = consumer.msg.num_html_html(tr_de, count: 1234i64).as_str().to_owned()

    // Exercise generated `*_into` & `*_html_into` functions directly (proves 0 dead defs under emit_into: true!).
    let b = std.bytes.Bytes.with_capacity(64u64)
    consumer.msg.nav_home_into(tr_de, mut b)
    let line12 = (try b.to_str()).ok() ?? ""
    b.clear()
    consumer.msg.hero_welcome_into(tr_en, consumer.msg.HeroWelcomeArgs { name: "Ada", count: 0i64 }, mut b)
    let line13 = (try b.to_str()).ok() ?? ""
    b.clear()
    consumer.msg.hero_cta_html_into(tr_en, consumer.msg.HeroCtaArgs { n: 1i64 }, mut b)
    b.clear()
    consumer.msg.invoice_total_into(tr_en, consumer.msg.InvoiceTotalArgs { amount: amt }, mut b)
    b.clear()
    consumer.msg.bidi_user_into(tr_en, consumer.msg.BidiUserArgs { user: "Ada" }, mut b)
    b.clear()
    consumer.msg.tags_html_html_into(tr_en, consumer.msg.TagsHtmlArgs { items: ["X"] }, mut b)
    b.clear()
    consumer.msg.num_html_html_into(tr_de, consumer.msg.NumHtmlArgs { count: 1234i64 }, mut b)

    provide { std.sys.SystemStdio } {
        std.sys.Stdio.write_out("1:$line1\n2:$line2\n3:$line3\n4:$line4\n5:$line5\n6:$line6\n7:$line7\n8:$line8\n9:$line9\n10:$line10\n11:$line11\n12:$line12\n13:$line13\n")?
    }
}
EOF

cat > "$TMP_DIR/workspace.blood" <<'EOF'
Workspace {
    toolchain: "0.0.28"
    members: ["i18n", "consumer"]
}
EOF

(cd "$TMP_DIR" && blood check --frozen consumer)

# Verify generated consumer passes `blood lint --json` with `lexicon: true` at 0 findings!
python3 -B - "$TMP_DIR" <<'PY'
import json, subprocess, sys

res = subprocess.run(["blood", "lint", "--json", "consumer"], cwd=sys.argv[1], capture_output=True, text=True, check=False)
data = json.loads(res.stdout) if res.stdout.strip() else None
if res.returncode != 0 or not isinstance(data, dict) or data.get("count") != 0:
    sys.exit(f"error: generated consumer failed blood lint (lexicon: true): rc={res.returncode} out={res.stdout} err={res.stderr}")
print("ok: generated Blood modules passed blood lint (lexicon: true) with 0 findings")
PY

# Verify `blood lint --dead` reports 0 dead definitions when all generated keys are called!
(cd "$TMP_DIR" && blood lint --dead --entry consumer.main consumer >/dev/null)
echo "ok: generated Blood modules passed blood lint --dead with 0 dead definitions"

# Execute compiled generated code and assert exact runtime behavior!
OUT="$(cd "$TMP_DIR" && blood run --frozen consumer.main)"
python3 -B - "$OUT" <<'PY'
import sys

out = sys.argv[1]
expected = [
    "1:Startseite",
    "2:Willkommen, Ada! 3 Dateien gespeichert.",
    "3:Save <strong>3 files</strong>",
    "4:<strong>1 Datei</strong> speichern",
    "5:Total: $USD $19.99",
    "6:User: \u2068أحمد\u2069",
    "7:Home",
    "8:5 plików",
    "9:Raporty",
    "10:Tags: <strong>&lt;b&gt;A&lt;/b&gt; and C &amp; D</strong>",
    "12:Startseite",
    "13:Welcome, Ada! Saved no files.",
]
for item in expected:
    if item not in out:
        sys.exit(f"error: missing expected generated output {item!r}\nactual:\n{out}")
if "11:Anzahl: <strong>1&#39;234</strong>" not in out and "11:Anzahl: <strong>1\u2019234</strong>" not in out:
    sys.exit(f"error: Swiss numeric HTML escaping failed\nactual:\n{out}")
if "<b>A</b>" in out:
    sys.exit(f"error: unescaped HTML XSS leaked via .List lowering!\nactual:\n{out}")
print("ok: generated Blood modules executed end-to-end across ARB, XLIFF 2.0, PO, emit_into, Localizer dispatch, .List XSS & Swiss HTML")
PY

# Proof 3: Dead-key detection via `blood lint --dead` when a generated key is uncalled!
cp "$TMP_DIR/consumer/package.blood" "$TMP_DIR/dead_probe/package.blood"
sed 's/consumer/dead_probe/g' "$TMP_DIR/consumer/package.blood" > "$TMP_DIR/dead_probe/package.blood"
sed 's/namespace consumer\.msg/namespace dead_probe.msg/' "$TMP_DIR/consumer/msg.gen.blood" > "$TMP_DIR/dead_probe/msg.gen.blood"
cat > "$TMP_DIR/dead_probe/main.blood" <<'EOF'
namespace dead_probe
pub fn main() fails { i18n.Error } {
    let tr = i18n.Translator.for_locale(i18n.Locale.parse("en-US")?)
    let _ = dead_probe.msg.nav_home(tr)
}
EOF
cat > "$TMP_DIR/workspace.blood" <<'EOF'
Workspace {
    toolchain: "0.0.28"
    members: ["i18n", "dead_probe"]
}
EOF
DEAD_OUT="$(cd "$TMP_DIR" && blood lint --dead --entry dead_probe.main dead_probe 2>&1 || true)"
if ! printf '%s\n' "$DEAD_OUT" | grep -Fq "dead_probe.msg.hero_cta_html"; then
  echo "error: expected blood lint --dead to flag unused generated key hero_cta_html" >&2
  printf '%s\n' "$DEAD_OUT" >&2
  exit 1
fi
echo "ok: blood lint --dead flagged unused generated keys (dead-key detection verified)"

# Proof 4: Compile-time type safety (wrong argument type rejected by `blood check`)!
sed 's/consumer/type_err_probe/g' "$TMP_DIR/consumer/package.blood" > "$TMP_DIR/type_err_probe/package.blood"
sed 's/namespace consumer\.msg/namespace type_err_probe.msg/' "$TMP_DIR/consumer/msg.gen.blood" > "$TMP_DIR/type_err_probe/msg.gen.blood"
cat > "$TMP_DIR/type_err_probe/main.blood" <<'EOF'
namespace type_err_probe
pub fn main() fails { i18n.Error } {
    let tr = i18n.Translator.for_locale(i18n.Locale.parse("en-US")?)
    let _ = type_err_probe.msg.hero_welcome(tr, name: "Ada", count: "not_an_int")
}
EOF
cat > "$TMP_DIR/workspace.blood" <<'EOF'
Workspace {
    toolchain: "0.0.28"
    members: ["i18n", "type_err_probe"]
}
EOF
if (cd "$TMP_DIR" && blood check --frozen type_err_probe >/dev/null 2>&1); then
  echo "error: expected blood check to reject wrong placeholder type on generated call" >&2
  exit 1
fi
echo "ok: blood check rejected wrong argument type on generated message function"
