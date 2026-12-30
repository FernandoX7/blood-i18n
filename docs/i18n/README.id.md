<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Lambang blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internasionalisasi &amp; Unicode MessageFormat 2.0 murni Blood untuk native dan WebAssembly 0-impor</b><br>
  <i>Nol FFI · Nol <code>std.Unsafe</code> · <code>caps: []</code> · Decimal 96-bit presisi · CLDR v48 · Unicode 18.0.0 NFC · MF2 WG 461/461 (100%) · Collator SIMD 10.54 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Nol FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 impor"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="Lisensi MIT"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="Pemindaian HOL Blood"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 & MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Decimal 96-bit presisi"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/MF2%20WG-461%2F461%20(100%25)-0284C7?style=flat" alt="MF2 WG 461/461 (100%)"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Produksi · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#why-blood-i18n">Mengapa blood-i18n?</a> ·
  <a href="#quick-start">Mulai cepat</a> ·
  <a href="#features">Fitur</a> ·
  <a href="../GUIDE.md">Panduan</a> ·
  <a href="../ARCHITECTURE.md">Arsitektur</a> ·
  <a href="#examples">Contoh</a> ·
  <a href="#benchmarks">Benchmark</a> ·
  <a href="../CONFORMANCE.md">Kepatuhan</a> ·
  <a href="#used-in-production">Produksi</a> ·
  <a href="#compatibility">Kompatibilitas</a> ·
  <a href="#roadmap">Stabilitas</a> ·
  <a href="#license">Lisensi</a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <a href="./README.es.md">Español</a> ·
  <a href="./README.zh-hans.md">简体中文</a> ·
  <a href="./README.hi.md">हिन्दी</a> ·
  <a href="./README.fr.md">Français</a> ·
  <a href="./README.de.md">Deutsch</a> ·
  <a href="./README.ja.md">日本語</a> ·
  <a href="./README.pt-br.md">Português (Brasil)</a> ·
  <a href="./README.nl.md">Nederlands</a> ·
  <a href="./README.ko.md">한국어</a> ·
  <a href="./README.pl.md">Polski</a> ·
  <a href="./README.it.md">Italiano</a> ·
  <a href="./README.ru.md">Русский</a> ·
  <a href="./README.tr.md">Türkçe</a> ·
  <b>Bahasa Indonesia</b>
</p>

<table width="100%">
  <tr>
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Blood 0.0.26 murni · Nol <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 Impor WASM</b><br><sub><code>76 KB</code> inti (<code>76,261</code> B) · <code>338 KB</code> penuh</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 jamak · 166 mata uang · 48 satuan</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub>Workspace internasionalisasi mandiri yang teruji di produksi untuk Blood <code>0.0.26</code>: inti murni <code>caps: []</code> <code>pkg/i18n</code> (BCP 47, CLDR v48, <code>Decimal</code> presisi, <code>Collator</code> UCA/CLDR, Unicode 18.0.0 NFC/BiDi/kapitalisasi/UAX #29, MF2 lengkap, efek aljabar, HTML aman XSS, interoperabilitas TMS, dan codegen aman tipe <code>i18n.gen</code>) dilengkapi 4 paket pendamping terisolasi (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="why-blood-i18n"></a>
## Mengapa `blood-i18n`?

| Keunggulan | Bukti Rekayasa Terverifikasi |
|---|---|
| **Blood Murni `caps: []` &amp; WASM 0-Impor** | Tanpa binding C++ ICU4C multi-megabita, nol FFI, dan nol `std.Unsafe`. Dikompilasi dengan LTO tree-shaking menjadi **`76,261` B** macOS / **`78,699` B** Ubuntu CI untuk inti minimal (`<= 90 KB`) dan **`338,190` B** macOS / **`347,867` B** Ubuntu CI untuk probe interaktif penuh (`<= 360 KB`) dengan **`0` impor host**. |
| **Aritmetika `Decimal` 96-Bit Presisi** | Setiap angka, persentase, satuan ukuran, dan mata uang ISO 4217 (seluruh **166** mata uang aktif, 0/2/3/4 desimal) menggunakan `decimal.Decimal` presisi dan `std.i64.unsigned_abs` tanpa galat floating-point IEEE-754. |
| **Efek Aljabar Native Blood** | Pisahkan logika bisnis (`needs { i18n.Localizer }`) dari data (`DataProvider.Baked` / zero-copy `DataProvider.Blob`), pemformat `:ns:func` khusus (`service Mf2Functions`), dan pseudolokalisasi QA (`Localizer.Pseudo(.EnXa \| .ArXb)`) tanpa kloning katalog. |
| **Keamanan Tipe Saat Kompilasi (`i18n.gen`)** | Kompilasi katalog JSON, ARB, XLIFF 2.0 kebal XXE, dan Gettext `.po` menjadi fungsi Blood yang pasti berhasil sehingga `blood check` menolak kunci hilang atau tipe salah dan `blood lint --dead` menandai kunci tak terpakai otomatis. |
| **100,0% Kepatuhan Standar Unicode Resmi** | **461/461 (100,0%, `0` pengecualian)** pada rangkaian resmi Unicode MF2 WG `LDML48.2`, **100,0%** pada Unicode 18.0.0 NFC (`1,452/1,452` di `blood test`, `20,171/20,171` penuh), **100,0%** pada jamak/mata uang CLDR v48, `SpecialCasing`, UAX #29 Word/Sentence Break, dan UCA 17.0.0 `CollationTest` (`434,107/434,107`). |
| **Jalur Panas di Bawah 15 ns &amp; Nol Alokasi** | **`10.54 ns`** `Collator` ASCII SIMD, **`12.06-14.10 ns`** jamak 6-bentuk/kardinal, **`31.39 ns`** `DataProvider.Baked`, dan **`33.09-39.24 ns`** angka India &amp; mata uang ISO 4217 (`-O3`), dijaga oleh **`29`** penjaga `@budget(max_heap_allocs: 0)`. |
| **Paket `.bdat` Siap Pakai di GitHub Releases** | Mulai dengan tabel inti bawaan yang ramping atau unduh `cldr48-core.bdat` (`3,9 MiB`) &amp; `cldr48-full.bdat` (`5,9 MiB`, 459 lokal angka &amp; 7.788 likely subtag) + `SHA256SUMS.txt` terverifikasi SHA-256 dari [GitHub Releases](https://github.com/FernandoX7/blood-i18n/releases) dan muat zero-copy lewat `BlobProvider.from_bytes`. |
| **Terbukti di Produksi Skala Nyata** | Menggerakkan [**Tiny Blood**](https://tinyblood.com/) di **15 bahasa** dan **180 rute terlokalisasi yang dirender di server** dari satu basis kode murni Blood. |

---

<a id="quick-start"></a>
## Mulai Cepat 30 Detik

Tambahkan `blood-i18n` di `package.blood` lalu kunci dependensi dengan `blood pkg lock`:

```blood
Package {
    name: "my_app"
    toolchain: "0.0.26"
    entry: "my_app.main"
    deps: [
        Dep {
            name: "i18n"
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.1", path: "pkg/i18n" }
        }
    ]
}
```

Paket pendamping resmi opsional tersedia di `pkg/i18n_*` dalam workspace yang sama. Pengguna `.Git` yang mengimpor `i18n.time`, `i18n.http`, `i18n.ui`, atau `i18n.tui` mengizinkan kapabilitas dan tepi FFI transitif di `grants:` akar (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), sedangkan inti `i18n` memerlukan nol `caps` dan nol `grants`:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.1", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.1", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.1", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.1", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Kompilasi `Catalog` sekali dan sediakan `service i18n.Localizer` dengan `Localizer.Catalog` (atau pinjam via `Translator.from_compiled`) untuk memformat HTML kaya MF2 dengan isolasi `<bdi>` otomatis, mata uang presisi, ukuran byte, dan pengecekan RTL tanpa kloning katalog:

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#)?
let compiled = cat.compile()?

provide { i18n.Localizer.Catalog(de, compiled) } {
    let cta = i18n.Localizer.html("hero.cta", [i18n.arg_i64("n", 3i64)])?     // html.Html: cta.as_str() == "Speichere <strong>3 Dateien</strong>"
    let price = i18n.Localizer.currency_minor(1999i64, .EUR, i18n.CurrencyOptions.default())
    let size = i18n.Localizer.bytes(2_500_000u64)
    let rtl = i18n.Localizer.is_rtl()                                          // false untuk de-DE, true untuk ar-SA / he
}
```

Butuh seluruh 459 lokal angka CLDR dan 7.788 likely subtag? Unduh `cldr48-core.bdat` / `cldr48-full.bdat` + `SHA256SUMS.txt` dari GitHub Releases dan muat zero-copy lewat `BlobProvider.from_bytes` -- lihat [docs/GUIDE.md](../GUIDE.md#pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning).

---

<a id="features"></a>
## Kemampuan Utama

| Bidang | Kemampuan | Modul |
|---|---|---|
| **Data CLDR v48 &amp; `DataProvider`** | Tabel CLDR `48.2.3` offline berpaku SHA-256 (inti ringkas `BakedProvider` + paket biner `.bdat` v1 16-bagian zero-copy `BlobProvider.from_bytes` di GitHub Releases) dan `service i18n.DataProvider` murni (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL &amp; BiDi** | Subtag inline `Copy` (`Language`, `Script`, `Region`), ekstensi `-u-` kanonik (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), rantai fallback `NonEmptyVec`, likely subtag &amp; alias CLDR, RTL 37 aksara, `TextDirection.detect` Unicode 18.0.0 tanpa alokasi. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **Negosiasi HTTP &amp; POSIX** | Parser terbatas RFC 9110 `Accept-Language` (`q` perseribuan presisi, pengecualian `;q=0`), Lookup &amp; Filtering RFC 4647, deteksi `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **Jamak CLDR 6 Bentuk &amp; Rentang** | Aturan kardinal (224 lokal), ordinal (108 lokal), dan rentang jamak (91 lokal) presisi untuk `Zero`, `One`, `Two`, `Few`, `Many`, `Other` pada `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **MF2 Lengkap, IR &amp; `<bdi>` HTML** | LDML Bagian 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, `:ns:func` khusus (`FunctionRegistry` &amp; `service Mf2Functions`), `@attr`, `FormatResult` diagnostik, isolasi `FSI`..`PDI` &amp; `<bdi>`, `CompiledMessage` prakompilasi, `html.Html` aman XSS (17 tag diizinkan). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Angka Presisi, 166 Mata Uang &amp; Rentang** | Pemformatan `decimal.Decimal` 96-bit (pengelompokan Barat `3,3` &amp; India `3,2`), 5 sistem angka (`latn`, `arab`, `arabext`, `deva`, `beng`), `*_into` zero-alloc &amp; `parse_decimal`, 166 mata uang aktif ISO 4217 + 255 bawaan wilayah, gaya `Standard`/`Accounting`, rentang terlokalisasi, dan `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/compact.blood`, `number/currency.blood`, `number/measure_range.blood`, `locale/locale_data.blood` |
| **Satuan, Durasi, Tanggal &amp; Nama** | `MeasureUnit` CLDR 8 domain (48 satuan + gabungan `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), byte SI/IEC, tanggal `std.time` dengan `CalendarForm`, `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`, dll.), rentang tanggal/waktu, `DatePart`/`ListPart`, `RelativeStyle.Auto`, daftar CLDR, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Kolasi, NFC, Kapitalisasi &amp; Segmentasi** | `Collator` UCA 17.0.0 / CLDR 48.2 murni Blood (4 tingkat, penyesuaian bahasa, urutan numerik, `sort_key_into`, `contains`, jalur cepat SIMD `std.simd.u8x16`), Unicode 18.0.0 NFC (`is_nfc`/`normalize_nfc`/`normalize_nfc_into`, jalur cepat tanpa alokasi ASCII/`< U+0300`, 100% `NormalizationTest.txt`), `to_upper`/`to_lower`/`to_title` peka lokal (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), dan `WordSegmenter` (`is_word_like`) + `SentenceSegmenter` UAX #29 zero-copy dengan supresi singkatan CLDR. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS &amp; Audit v2** | `service i18n.Localizer` murni (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + anggaran `capacity_bytes`, `CompiledCatalog`, `Translator` tanpa klon, pemuat/pengekspor ARB / XLIFF 2.0 kebal XXE / Gettext `.po` (`KeyMetadata`, `PlaceholderType`), dan `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON &amp; SARIF `2.1.0`). | `catalog/localizer*.blood`, `catalog/pseudo.blood`, `catalog/catalog*.blood`, `catalog/compiled_catalog.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Codegen `i18n.gen` Saat Kompilasi** | Generator kode pesan aman tipe murni Blood (`caps: []`) (`generate_from_catalog`, `generate_from_sources`) menghasilkan fungsi bersih `lexicon: true` dengan pengecekan kunci/tipe statis dan deteksi kunci mati lewat `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Paket Pendamping (`pkg/i18n_*`)

| Paket | Jalur &amp; `caps` | Kemampuan |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` dengan `Disambiguation` untuk celah/tumpang tindih DST), pemuatan TZif `load_zone` / `load_zone_from_dir`, nama zona terlokalisasi (`ZoneNameStyle`), dan MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (prefiks URL dengan perlindungan open-redirect `//` &amp; `/\`, cookie, `Accept-Language`), penggabungan header `Content-Language` &amp; `Vary`, tag `HreflangLink`, `with_request_translator` / `with_static_translator` / `handle_localized`, dan `layer LocalizedHeadersApp`. |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, nol C/FFI) | Konversi `MessagePart` ke `ui.tokens.RichDoc` (`RichStylePalette`), pencerminan tata letak RTL `ui.View` (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), `safe_link_href`, dan `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Rendering ANSI SGR + OSC 8 diperkeras (`parts_to_ansi`), pembersihan `std.text.escape_term_hazards` (`sanitize_terminal_text`), `sanitize_link_url` ketat, dan helper RTL `tui.View` (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Contoh yang Dapat Dijalankan

Setiap contoh adalah kode Blood `0.0.26` mandiri yang diverifikasi di workspace terisolasi oleh `./scripts/verify-examples.sh`:

```sh
./scripts/verify-examples.sh
```

| Contoh | Mendemonstrasikan |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | `Translator`, pemuatan katalog JSON, pesan terlokalisasi, unit kecil `.EUR`, ukuran byte, pengecekan RTL. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + `.match` multi-selektor, span `MessagePart` `{#bold}` / `{#link}`, pembersihan XSS URL `javascript:`. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Pengelompokan India `3,2`, `parse_decimal` (`de-DE`), `.Accounting` `USD`, relatif `yesterday`, tanggal sipil, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | `Catalog.from_json` bersarang + `CatalogAudit` mendeteksi `MissingPluralBranch` Polandia vs katalog 4-bentuk bersih. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` dengan `Localizer.Catalog`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)`, dan `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, `:acme:badge` khusus lewat `FunctionRegistry`, dan isolasi `<bdi>` otomatis. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | `MeasureUnit` CLDR (`Per` + jamak), `DurationFormat`, rentang mata uang/tanggal, `DateSkeleton`, `Collator` (`sv`, numerik, `contains`), kapitalisasi `tr`/`el`/`nl`/`de`, `WordSegmenter` &amp; `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | Negosiasi permintaan `i18n.http` (prefiks URL + cookie + `Accept-Language`), `Content-Language` / `Vary`, tag HTML `hreflang`, dan `Localizer` per permintaan di `http.Router`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `ZonedDateTime` `i18n.time` memuat TZif lewat `MemFs`, resolusi celah DST, nama zona terlokalisasi, kota contoh, dan MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | Alur kerja lengkap `i18n.gen` + ARB / XLIFF 2.0 / Gettext `.po` dengan `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + pencerminan RTL `ui.View` + tautan interaktif) dan `i18n.tui` (ANSI SGR/OSC 8 diperkeras + `tui.TestApp` + pembersihan bahaya terminal). |

---

<a id="benchmarks"></a>
## Performa Terukur

Diukur pada Apple Silicon (`blood bench --samples 10`, Blood `0.0.26`, `-O3`, RSS puncak `2.4-3.1 MiB`):

| Benchmark | Beban Kerja | Median (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | Jalur cepat ASCII SIMD `u8x16` pada `Collator.compare` (0 alokasi) | `10.54` | `10.71` |
| `i18n.bench_plural_arabic_slovenian` | Jamak 6-bentuk Arab + Slovenia + Lituania (0 alokasi) | `12.06` | `12.79` |
| `i18n.bench_plural_cardinal` | Jamak kardinal Polandia + Rusia + Prancis (0 alokasi) | `14.10` | `14.83` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (0 alokasi) | `25.45` | `31.63` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` jamak + rentang + mata uang + bulan | `31.39` | `32.08` |
| `i18n.bench_format_number_indian` | `format_decimal_into` pengelompokan India `3,2` (0 alokasi) | `33.09` | `34.28` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` `Decimal` ISO 4217 (0 alokasi) | `39.24` | `41.03` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` pada `"1.234.567,89"` di `de-DE` (0 alokasi) | `39.45` | `40.78` |
| `i18n.bench_parse_decimal_arab` | Normalisasi digit Arab Timur (`ar-SA`) + `parse_decimal` | `46.53` | `47.77` |
| `i18n.bench_compiled_message_plural_html` | Jamak ICU1 prakompilasi + HTML `*_into` aman XSS (0 alokasi) | `80.21` | `83.23` |
| `i18n.bench_translator_from_compiled` | `Translator.from_compiled` tanpa klon + `html_into` | `88.71` | `93.07` |
| `i18n.bench_compiled_catalog_format_into` | Fallback `CompiledCatalog` (`es-MX` ke `es`) + `html_into` | `121.7` | `127.0` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `123.0` | `126.2` |
| `i18n.bench_locale_parse` | Kanonisasi 3 tag lokal BCP 47 (subtag `Copy`) | `127.5` | `136.1` |
| `i18n.bench_format_duration_into` | `format_duration_into` gaya `Short` + `Digital` (0 alokasi) | `127.9` | `131.5` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMdjm` + `yMMMM`) | `138.3` | `147.7` |
| `i18n.bench_compiled_mf2_datetime_bidi` | MF2 `:datetime` prakompilasi + `<bdi>` otomatis pada `html_into` | `151.9` | `156.9` |
| `i18n.bench_format_measure_into` | `format_measure_into` satuan tunggal + gabungan `Per` (0 alokasi) | `157.5` | `162.6` |
| `i18n.bench_compiled_mf2_match_markup` | MF2 prakompilasi `.input` + `.match` + `{#bold}` + `:bytes` | `174.5` | `177.0` |
| `i18n.bench_format_ranges_into` | Rentang mata uang, tanggal, dan satuan terlokalisasi `*_range_into` (0 alokasi) | `219.1` | `223.8` |
| `i18n.bench_case_map_locale_into` | `to_upper_into`/`to_lower_into`/`to_title_into` peka lokal (`tr`/`el`/`nl`) | `271.2` | `283.1` |
| `i18n.bench_format_message_plural_html` | Jamak ICU1 terinterpretasi + `html.Html` aman XSS | `330.7` | `337.1` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` 5 entri terhadap 15 lokal | `374.7` | `390.9` |
| `i18n.bench_catalog_from_json` | Parsing katalog JSON bersarang &amp; perataan `SecureMap` | `714.4` | `730.4` |
| `i18n.bench_catalog_from_arb` | Parsing katalog ARB + ekstraksi metadata `@key` | `945.9` | `976.0` |
| `i18n.bench_mf2_match_markup` | MF2 terinterpretasi `.input` + `.match` + `{#bold}` + `:bytes` | `1,144.7` | `1,219.3` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + penyesuaian, 0 alokasi) | `1,321.9` | `1,340.0` |
| `i18n.bench_segmenter_word_sentence` | Zero-copy UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,445.7` | `1,533.2` |
| `i18n.bench_catalog_from_xliff_po` | Parsing katalog XLIFF 2.0 + Gettext `.po` | `1,572.5` | `1,623.5` |
| `i18n.bench_normalize_nfc_into` | Unicode 18.0.0 `normalize_nfc_into` (ASCII/QC + NFD + CCC + Hangul, 0 alokasi) | `3,008.3` | `3,201.9` |
| `i18n.bench_i18n_gen_codegen` | Analisis &amp; emisi kode `i18n.gen` ujung ke ujung dari ARB/XLIFF/PO | `12,663` | `12,899` |

---

<a id="used-in-production"></a>
## Digunakan di Produksi

[**Tiny Blood**](https://tinyblood.com/) menjalankan `blood-i18n` di produksi untuk menggerakkan studio kompresi gambar tanpa penyimpanan yang berfokus pada privasi serta CLI di **15 bahasa** dan **180 rute HTML terlokalisasi yang dirender di server**, menangani negosiasi HTTP `Accept-Language`, respons galat API terlokalisasi, kamus klien, jamak CLDR, serta pemformatan byte, angka, dan mata uang dari satu basis kode murni Blood.

---

<a id="compatibility"></a>
## Kompatibilitas &amp; Verifikasi

- **Toolchain &amp; Target:** Dibangun untuk Blood `0.0.26`; diverifikasi native di macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), Blood VM, dan diverifikasi secara mekanis pada `wasm32-unknown-unknown` 0-impor (`76,261` B macOS / `78,699` B Ubuntu CI inti minimal vs anggaran `90,000` B; `338,190` B macOS / `347,867` B Ubuntu CI probe penuh vs anggaran `360,000` B via `./scripts/verify-wasm.sh`).
- **Kepatuhan Standar:** Diverifikasi secara mekanis offline terhadap rangkaian resmi Unicode MessageFormat 2.0 WG (`LDML48.2`, **461/461** = **100,0%**, `0` pengecualian), Unicode 18.0.0 `NormalizationTest.txt` NFC (**1,452/1,452** di `blood test`, `20,171/20,171` penuh), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** kardinal, **1,174/1,174** ordinal, **441/441** rentang jamak, **166/166** mata uang ISO 4217, **37/37** simbol angka inti, **452/452** `likelySubtags` inti), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`), dan CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted di `blood test`, `434,107/434,107` penuh); lihat [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Keamanan &amp; Batas DoS:** Menegakkan batas ketat untuk byte masukan, kedalaman bersarang, cabang, deklarasi, kunci katalog, TMS/codegen, `MAX_DATA_BLOB_BYTES`, dan `capacity_bytes` `std.SecureMap` dengan aritmetika aman overflow (`a > limit || b > limit - a`), parser XLIFF 2.0 kebal XXE, dan kontrol keamanan paket pendamping; diverifikasi pada **34/34** fuzzer VM 10 dtk, `225/225` uji dev, `191/191` `--release --guard` / `--asan` / `--ubsan`, `29` penjaga `@budget(max_heap_allocs: 0)`, `750/750` item `pub` + `708/708` bidang/varian/operasi (`scripts/arch_docs.py`), dan `32/32` uji sensor; lihat [SECURITY.md](../../SECURITY.md).
- **Dokumentasi &amp; Rangkaian Verifikasi:** Baca [docs/GUIDE.md](../GUIDE.md) dan [docs/ARCHITECTURE.md](../ARCHITECTURE.md), atau jalankan secara lokal:

```sh
./scripts/gate.sh                      # Gerbang 8 tahap: harness, arsitektur, sensor, cldrgen+conformancegen --check, check, lint --dead + lexicon, arch_docs, test, guard, 12 contoh + core/full/subset BDAT E2E, codegen, dual 0-impor wasm32
blood test --fuzz 10s --tag fuzz       # Fuzzing VM berpemandu cakupan pada 34 target
blood test --asan --skip-tag fuzz      # Rangkaian AddressSanitizer native (191/191)
blood test --ubsan --skip-tag fuzz     # Rangkaian UndefinedBehaviorSanitizer native (191/191)
blood bench --samples 10               # Mikrobenchmark statistik (-O3, 31 benchmark)
```

---

<a id="roadmap"></a>
## Stabilitas &amp; Peta Jalan (`v1.2.1`)

`blood-i18n` `v1.2.1` menghadirkan rilis patch SemVer `1.x` bersih tanpa drift di atas peningkatan kecepatan 2x-6,7x dari `v1.2.0` (`10.54 ns` Collator SIMD, `12.06-14.10 ns` jamak, `31.39 ns` `DataProvider.Baked`), Unicode 18.0.0 NFC murni Blood yang mengangkat MF2 WG ke **461/461 (100,0%, `0` pengecualian)**, WASM 0-impor (`76,261` B macOS / `78,699` B Linux inti minimal dan `338,190` B macOS / `347,867` B Linux penuh), rilis otomatis deterministik `.bdat` + `SHA256SUMS.txt` di GitHub Releases, dokumentasi `///` mekanis 100% (`750/750` item `pub` + `708/708` bidang/varian/operasi), `0` temuan `lexicon: true` &amp; `--dead`, `34/34` target fuzzing, dan 4 paket pendamping diperkeras (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) sambil menjaga inti `pkg/i18n` tetap ketat `caps: []`.

> [!NOTE]
> **Komitmen Stabilitas SemVer `1.0.0`:** API publik di `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui`, dan `i18n.tui` mengikuti [Semantic Versioning](https://semver.org/) untuk seluruh rilis `1.x`, sementara pin toolchain mengikuti rilis Blood `0.0.x`. Lihat arah pasca-`1.0` di [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Kontribusi &amp; Lisensi

Kontribusi sangat diterima. Baca [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md), dan [CHANGELOG.md](../../CHANGELOG.md) sebelum membuka pull request.

Jika `blood-i18n` membantu proyek Blood Anda, pertimbangkan memberi bintang pada repositori ini atau [mensponsori pengembangan di GitHub](https://github.com/sponsors/FernandoX7).

Berlisensi di bawah [Lisensi MIT](../../LICENSE).
