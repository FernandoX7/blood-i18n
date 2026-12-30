<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Lambang blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internasionalisasi Blood murni &amp; Unicode MessageFormat 2.0 untuk native dan WebAssembly</b><br>
  <i>Tanpa FFI · Tanpa <code>std.Unsafe</code> · <code>caps: []</code> · Decimal 96-bit Eksak · CLDR v48 · UCA Collator · MF2 WG 461/461 (100%) · SIMD Collator 10,22 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Tanpa FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 Impor"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="Lisensi MIT"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="Pemindaian HOL Blood"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 dan MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Decimal 96-bit Eksak"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Conformance-Verified-0284C7?style=flat" alt="Kepatuhan Standar Terverifikasi"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Produksi · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">Mulai Cepat</a> ·
  <a href="#features">Fitur</a> ·
  <a href="../GUIDE.md">Panduan</a> ·
  <a href="../ARCHITECTURE.md">Arsitektur</a> ·
  <a href="#examples">Contoh</a> ·
  <a href="#benchmarks">Tolok Ukur</a> ·
  <a href="../CONFORMANCE.md">Kepatuhan</a> ·
  <a href="#used-in-production">Produksi</a> ·
  <a href="#compatibility">Kompatibilitas</a> ·
  <a href="#roadmap">Peta Jalan</a> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Blood 0.0.26 Murni · Tanpa <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 Impor WASM</b><br><sub><code>338,190</code> B penuh · <code>76,261</code> B inti</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 jamak · 166 mata uang · 48 satuan</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>) adalah ruang kerja internasionalisasi mandiri untuk Blood <code>0.0.26</code>. Inti <code>pkg/i18n</code> memadukan subtag <code>Copy</code> BCP 47 sebaris, deteksi dan isolasi BiDi Unicode 18.0.0, data CLDR v48 luring ber-SHA-256 dengan <code>service i18n.DataProvider</code> yang dapat dipasang, <code>MeasureUnit</code> / <code>DurationFormat</code> / rentang / <code>DateSkeleton</code> / <code>*_to_parts</code> universal, <code>Collator</code> UCA/CLDR Blood murni dengan akselerasi SIMD ASCII, pemetaan huruf besar/kecil sadar lokal, segmenter kata &amp; kalimat UAX #29 zero-copy, Unicode MessageFormat 2.0 lengkap (LDML Bagian 9) dengan <code>service i18n.Mf2Functions</code>, <code>CompiledCatalog</code> prakompilasi, efek aljabar murni <code>service i18n.Localizer</code>, pseudolokalisasi, perenderan HTML aman XSS, interop TMS ARB/XLIFF 2.0/PO, dan pembuatan kode aman tipe waktu kompilasi <code>i18n.gen</code> dalam satu paket <code>caps: []</code> yang dibatasi dan tahan HashDoS, dilengkapi 4 paket pendamping opsional (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="quick-start"></a>
## Mulai Cepat dalam 30 Detik

Tambahkan `blood-i18n` ke `package.blood` dan kunci dependensi dengan `blood pkg lock`:

```blood
Package {
    name: "my_app"
    toolchain: "0.0.26"
    entry: "my_app.main"
    deps: [
        Dep {
            name: "i18n"
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n" }
        }
    ]
}
```

Paket pendamping resmi opsional berada di `pkg/i18n_*` dalam ruang kerja yang sama. Konsumen `.Git` yang mengimpor `i18n.time`, `i18n.http`, `i18n.ui`, atau `i18n.tui` mengotorisasi kapabilitas dan sisi FFI transitif pada `grants:` akar mereka (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), sedangkan inti `i18n` tidak memerlukan `caps` maupun `grants`:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Kompilasi `Catalog` sekali saja dan sediakan `service i18n.Localizer` melalui `Localizer.Catalog` (atau pinjam via `Translator.from_compiled`) untuk memformat HTML kaya MF2 dengan isolasi `<bdi>` otomatis, mata uang eksak, satuan byte, dan pemeriksaan RTL tanpa mengkloning katalog:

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

---

<a id="features"></a>
## Kemampuan Utama

| Bidang | Kemampuan | Modul |
|---|---|---|
| **Data CLDR v48 &amp; `DataProvider`** | Tabel CLDR `48.2.3` luring ber-SHA-256 (inti ramping `BakedProvider` + paket biner `.bdat` v1 16-bagian zero-copy `BlobProvider.from_bytes`) dan efek murni `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL &amp; BiDi** | Subtag <code>Copy</code> sebaris (`Language`, `Script`, `Region`), ekstensi `-u-` kanonis (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), rantai fallback `NonEmptyVec`, subtag probabel &amp; alias CLDR, RTL 37 aksara, `TextDirection.detect` Unicode 18.0.0 tanpa alokasi. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **Negosiasi HTTP &amp; POSIX** | Parser RFC 9110 `Accept-Language` terbatas (`q` dalam perseribuan eksak, pengecualian `;q=0`), RFC 4647 Lookup &amp; Filtering, deteksi `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **Bentuk Jamak &amp; Rentang CLDR 6-Kategori** | Aturan kardinal (224 bahasa), ordinal (108 bahasa), dan rentang jamak (91 bahasa) pada `Zero`, `One`, `Two`, `Few`, `Many`, `Other` berbasis `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **MF2 Lengkap, IR Terkompilasi &amp; `<bdi>` HTML** | LDML Bagian 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, `:ns:func` kustom (`FunctionRegistry` &amp; `service Mf2Functions`), `@attr`, `FormatResult` diagnostik, isolasi otomatis `FSI`..`PDI` &amp; `<bdi>`, `CompiledMessage` prakompilasi, `html.Html` aman XSS (17 tag diizinkan). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Angka Eksak, 166 Mata Uang &amp; Rentang** | Pemformatan `decimal.Decimal` 96-bit (pengelompokan Barat `3,3` &amp; India `3,2`), 5 sistem angka (`latn`, `arab`, `arabext`, `deva`, `beng`), `*_into` tanpa alokasi &amp; `parse_decimal`, seluruh 166 mata uang aktif ISO 4217 + 255 bawaan wilayah, gaya `Standard`/`Accounting`, rentang terlokalisasi, dan `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **Satuan, Durasi, Tanggal &amp; Kerangka** | CLDR `MeasureUnit` 8-domain (48 satuan + `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), byte SI/IEC, tanggal `std.time` dengan `CalendarForm`, CLDR `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`, dll.), rentang tanggal/waktu, `DatePart`/`ListPart`, `RelativeStyle.Auto`, daftar CLDR, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Kolasi, Kapitalisasi &amp; Segmentasi** | `Collator` UCA 17.0.0 / CLDR 48.2 Blood murni (4 tingkat, penyesuaian bahasa, urutan numerik, `sort_key_into`, `contains`, jalur cepat SIMD `std.simd.u8x16`), `to_upper`/`to_lower`/`to_title` sadar lokal (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), serta `WordSegmenter` (`is_word_like`) + `SentenceSegmenter` UAX #29 zero-copy dengan supresi CLDR. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS &amp; Audit v2** | Efek murni `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + anggaran `capacity_bytes`, `CompiledCatalog`, `Translator` tanpa kloning, pemuat &amp; pengekspor ARB / XLIFF 2.0 tahan XXE / Gettext `.po` (`KeyMetadata`, `PlaceholderType`), serta `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON &amp; SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/catalog_{arb,xliff*,po*,meta,types}.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Codegen `i18n.gen` Waktu Kompilasi** | Generator kode pesan aman tipe dalam Blood murni (`caps: []`) (`generate_from_catalog`, `generate_from_sources`) yang menghasilkan fungsi andal dan bersih untuk `lexicon: true` dengan kunci/tipe tervalidasi saat kompilasi serta deteksi kunci mati melalui `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Paket Pendamping (`pkg/i18n_*`)

| Paket | Jalur &amp; `caps` | Kemampuan |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` dengan aturan `Disambiguation`), pemuatan TZif `load_zone` / `load_zone_from_dir`, nama zona terlokalisasi (`ZoneNameStyle`), dan MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (awalan URL dengan penjaga open-redirect `//`, cookie, `Accept-Language`), penggabungan `Content-Language` &amp; `Vary`, tag `HreflangLink`, `with_request_translator` / `with_static_translator` / `handle_localized` (meneruskan `RequestLocale` + `i18n.Translator`), dan `layer LocalizedHeadersApp` (serta `provide { i18n.Localizer.Catalog(...) }` langsung di pengendali rute). |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, nol C/FFI) | Konversi `MessagePart` ke `ui.tokens.RichDoc` (`RichStylePalette`), pencerminan tata letak RTL `ui.View` (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), `safe_link_href`, dan `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Perenderan ANSI SGR + OSC 8 yang diperkuat (`parts_to_ansi`), pembersihan `std.text.escape_term_hazards` (`sanitize_terminal_text`), `sanitize_link_url` ketat, dan pembantu RTL `tui.View` (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Contoh yang Dapat Dijalankan

Setiap contoh adalah kode Blood `0.0.26` mandiri yang diverifikasi di ruang kerja terisolasi oleh `./scripts/verify-examples.sh`:

```sh
./scripts/verify-examples.sh
```

| Contoh | Mendemonstrasikan |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | `Translator` terlingkup, pemuatan katalog JSON, pesan terlokalisasi, unit minor `.EUR`, ukuran byte, pemeriksaan RTL. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + `.match` multi-pemilih, rentang `{#bold}` / `{#link}` `MessagePart`, pembersihan URL XSS `javascript:`. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Pengelompokan India `3,2`, `parse_decimal` (`de-DE`), `.Accounting` `USD`, waktu relatif `yesterday`, tanggal sipil, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | `Catalog.from_json` bersarang + `CatalogAudit` yang mendeteksi `MissingPluralBranch` bahasa Polandia dibanding katalog 4-bentuk yang bersih. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` dengan lapisan `Localizer.Catalog`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)`, dan `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, `:acme:badge` kustom lewat `FunctionRegistry`, dan isolasi `<bdi>` otomatis. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit` (`Per` &amp; bentuk jamak), `DurationFormat`, rentang mata uang/tanggal, `DateSkeleton`, `Collator` (`sv`, numerik, `contains`), kapitalisasi `tr`/`el`/`nl`/`de`, `WordSegmenter` &amp; `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | Negosiasi permintaan `i18n.http` (awalan URL + cookie + `Accept-Language`), `Content-Language` / `Vary`, tag HTML `hreflang`, dan `Localizer` per permintaan di `http.Router`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `ZonedDateTime` `i18n.time` memuat TZif lewat `MemFs`, resolusi celah DST, nama zona terlokalisasi, kota teladan, dan MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | Alur kerja lengkap codegen `i18n.gen` + format TMS ARB / XLIFF 2.0 / Gettext `.po` dengan `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + pencerminan RTL `ui.View` + tautan interaktif) dan `i18n.tui` (ANSI SGR/OSC 8 diperkuat + `tui.TestApp` + pembersihan bahaya terminal). |

---

<a id="benchmarks"></a>
## Performa Terukur

Diukur pada Apple Silicon (`blood bench --samples 10`, Blood `0.0.26`, `-O3`):

| Tolok Ukur | Beban Kerja | Median (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` jalur cepat ASCII SIMD `u8x16` (0 alokasi) | `10.22` | `10.65` |
| `i18n.bench_plural_arabic_slovenian` | Jamak 6-bentuk Arab + Slovenia + Lituania (0 alokasi) | `11.65` | `12.01` |
| `i18n.bench_plural_cardinal` | Jamak kardinal Polandia + Rusia + Prancis (0 alokasi) | `14.17` | `14.65` |
| `i18n.bench_text_direction_detect` | `TextDirection.detect` Unicode 18.0.0 UAX #9 P2/P3 (0 alokasi) | `23.96` | `25.55` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` jamak + rentang + mata uang + bulan | `29.24` | `30.45` |
| `i18n.bench_format_number_indian` | `format_decimal_into` pengelompokan India `3,2` (0 alokasi) | `33.12` | `34.69` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (0 alokasi) | `37.85` | `39.14` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` pada `"1.234.567,89"` di `de-DE` (0 alokasi) | `39.46` | `39.71` |
| `i18n.bench_parse_decimal_arab` | Normalisasi digit Arab Timur (`ar-SA`) + `parse_decimal` | `47.39` | `48.89` |
| `i18n.bench_compiled_message_plural_html` | Jamak ICU1 prakompilasi + HTML `*_into` aman XSS (0 alokasi) | `83.08` | `94.45` |
| `i18n.bench_translator_from_compiled` | `Translator.from_compiled` tanpa kloning + `html_into` | `88.47` | `89.30` |
| `i18n.bench_compiled_catalog_format_into` | Fallback `CompiledCatalog` (`es-MX` ke `es`) + `html_into` | `116.5` | `117.5` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `117.6` | `121.2` |
| `i18n.bench_locale_parse` | Kanonikalisasi 3 tag lokal BCP 47 (subtag `Copy`) | `120.4` | `128.2` |
| `i18n.bench_format_duration_into` | `format_duration_into` gaya `Long` + `Digital` (0 alokasi) | `125.9` | `133.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`) | `135.9` | `139.6` |
| `i18n.bench_compiled_mf2_datetime_bidi` | MF2 `:datetime` prakompilasi + `<bdi>` otomatis `html_into` | `147.4` | `149.0` |
| `i18n.bench_format_measure_into` | `format_measure_into` satuan sederhana + majemuk `Per` (0 alokasi) | `151.6` | `153.0` |
| `i18n.bench_compiled_mf2_match_markup` | MF2 prakompilasi `.input` + `.match` + `{#bold}` + `:bytes` | `165.2` | `199.1` |
| `i18n.bench_format_ranges_into` | Rentang mata uang + tanggal + satuan `*_range_into` (0 alokasi) | `210.5` | `223.8` |
| `i18n.bench_case_map_locale_into` | `to_upper_into`/`to_lower_into`/`to_title_into` sadar lokal (`tr`/`el`/`nl`) | `262.1` | `267.7` |
| `i18n.bench_format_message_plural_html` | Jamak ICU1 terinterpretasi + `html.Html` aman XSS | `327.6` | `338.8` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` 5-entri di 15 lokal | `358.6` | `361.6` |
| `i18n.bench_catalog_from_json` | Penguraian JSON bersarang &amp; perataan ke `SecureMap` | `690.5` | `716.9` |
| `i18n.bench_catalog_from_arb` | Penguraian katalog ARB + ekstraksi metadata `@key` | `919.3` | `939.5` |
| `i18n.bench_mf2_match_markup` | MF2 terinterpretasi `.input` + `.match` + `{#bold}` + `:bytes` | `1,106.0` | `1,114.3` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + penyesuaian, 0 alokasi) | `1,267.4` | `1,284.4` |
| `i18n.bench_segmenter_word_sentence` | UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` zero-copy | `1,423.2` | `1,490.1` |
| `i18n.bench_catalog_from_xliff_po` | Penguraian katalog XLIFF 2.0 + Gettext `.po` | `1,497.4` | `1,514.9` |
| `i18n.bench_normalize_nfc_into` | `normalize_nfc_into` Unicode 18.0.0 (ASCII/QC + NFD + CCC + Hangul, 0 alokasi) | `2,832.4` | `2,966.4` |
| `i18n.bench_i18n_gen_codegen` | Analisis dan emisi kode `i18n.gen` ujung ke ujung (ARB/XLIFF/PO) | `11,976` | `12,186` |

---

<a id="used-in-production"></a>
## Digunakan di Produksi

[**Tiny Blood**](https://tinyblood.com/) menjalankan `blood-i18n` di lingkungan produksi untuk menggerakkan studio kompresi gambar dan CLI tanpa penyimpanan yang mengutamakan privasi dalam **15 bahasa** dan **180 rute HTML terlokalisasi yang dirender di server**, menangani negosiasi HTTP `Accept-Language`, respons galat API terlokalisasi, kamus klien, jamak CLDR, serta pemformatan byte, angka, dan mata uang dari satu basis kode Blood murni.

---

<a id="compatibility"></a>
## Kompatibilitas &amp; Verifikasi

- **Toolchain &amp; Target:** Dibangun untuk Blood `0.0.26`; terverifikasi secara native pada macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), Blood VM, dan `wasm32-unknown-unknown` dengan 0 impor yang diverifikasi secara mekanis (`338,190` (`76,261` core) B / anggaran `360,000` B via `./scripts/verify-wasm.sh`).
- **Kepatuhan Standar:** Diverifikasi secara mekanis luring pada suite resmi Unicode MF2 WG (`LDML48.2`, **461/461** = **100.0%**, `0` pengecualian; Unicode 18.0.0 `NormalizationTest.txt` NFC `1,452/1,452` / `20,171/20,171`), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** kardinal, **1,174/1,174** ordinal, **441/441** rentang jamak, **166/166** mata uang ISO 4217, **37/37** simbol angka inti, **452/452** `likelySubtags` inti), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`), dan CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted di `blood test`, `434,107/434,107` penuh); lihat [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Keamanan &amp; Batas DoS:** Menerapkan batas ketat untuk byte masukan, kedalaman bersarang, cabang, deklarasi, kunci katalog, TMS/codegen, `MAX_DATA_BLOB_BYTES`, dan `capacity_bytes` `std.SecureMap` dengan aritmetika aman luapan (`a > limit || b > limit - a`), ditambah penguraian XLIFF 2.0 tahan XXE dan kontrol keamanan paket pendamping; lihat [SECURITY.md](../../SECURITY.md).
- **Rangkaian Verifikasi:**

```sh
./scripts/gate.sh                      # Harness, arsitektur, sensor, cldrgen+conformancegen --check, check, lint --dead + lexicon, test, guard, 12 contoh, codegen, wasm32 0-impor
blood test --fuzz 10s --tag fuzz       # Fuzzing VM berbasis cakupan pada 34 target fuzz
blood test --asan --skip-tag fuzz      # Rangkaian AddressSanitizer native
blood test --ubsan --skip-tag fuzz     # Rangkaian UndefinedBehaviorSanitizer native (191/191)
blood bench --samples 10               # Tolok ukur mikro statistik (-O3)
```

---

<a id="roadmap"></a>
## Stabilitas &amp; Peta Jalan (`v1.2.0`)

`blood-i18n` `v1.2.0` menghadirkan **kualitas paket resmi kelas satu `pkg/i18n` untuk Blood**: API SemVer `1.0` yang dibekukan dengan kontrak `ensures`, cakupan docstring `///` 100% (`750/750` `blood map --docs`), `0` temuan `lexicon: true` &amp; `--dead`, kepatuhan offline CLDR v48 + MF2 WG yang dikunci SHA-256, pembuatan kode `i18n.gen`, interop TMS ARB/XLIFF 2.0/PO, dan 4 paket pendamping opsional (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) dengan inti `pkg/i18n` tetap ketat `caps: []` dan 0-impor WASM.

> [!NOTE]
> **Komitmen Stabilitas SemVer `1.0.0`:** API publik di `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui`, dan `i18n.tui` mengikuti [Semantic Versioning](https://semver.org/) untuk seluruh rilis `1.x`, sementara pin toolchain mengikuti rilis Blood `0.0.x`. Lihat arah pasca-`1.0` di [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Kontribusi &amp; Lisensi

Kontribusi sangat diterima. Harap baca [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md), dan [CHANGELOG.md](../../CHANGELOG.md) sebelum membuka pull request.

Jika `blood-i18n` membantu proyek Blood Anda, pertimbangkan untuk memberi bintang pada repositori atau [mensponsori pengembangan di GitHub](https://github.com/sponsors/FernandoX7).

Dilisensikan di bawah [Lisensi MIT](../../LICENSE).
