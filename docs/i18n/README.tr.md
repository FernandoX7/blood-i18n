<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n amblemi" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Yerel hedefler ve WebAssembly için saf Blood uluslararasılaştırma ve Unicode MessageFormat 2.0</b><br>
  <i>FFI Yok · <code>std.Unsafe</code> Yok · <code>caps: []</code> · Tam 96-bit Decimal · CLDR v48 · UCA Collator · MF2 WG 461/461 (100%) · SIMD Collator 10,22 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Sıfır FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 İçe Aktarma"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT Lisansı"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL Blood taraması"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 ve MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Tam 96-bit Decimal"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Conformance-Verified-0284C7?style=flat" alt="Standart Uyumluluğu Doğrulandı"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Üretim · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">Hızlı Başlangıç</a> ·
  <a href="#features">Özellikler</a> ·
  <a href="../GUIDE.md">Kılavuz</a> ·
  <a href="../ARCHITECTURE.md">Mimari</a> ·
  <a href="#examples">Örnekler</a> ·
  <a href="#benchmarks">Kıyaslamalar</a> ·
  <a href="../CONFORMANCE.md">Uyumluluk Raporu</a> ·
  <a href="#used-in-production">Üretim</a> ·
  <a href="#compatibility">Doğrulama</a> ·
  <a href="#roadmap">Yol Haritası</a> ·
  <a href="#license">Lisans</a>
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
  <b>Türkçe</b> ·
  <a href="./README.id.md">Bahasa Indonesia</a>
</p>

<table width="100%">
  <tr>
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Saf Blood 0.0.26 · <code>std.Unsafe</code> Yok</sub></td>
    <td align="center" width="25%"><b>0 WASM İçe Aktarma</b><br><sub><code>338,190</code> B tam · <code>76,261</code> B çekirdek</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · %100</b><br><sub>224 çoğul · 166 para birimi · 48 birim</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · %100 NFC/Harf/Bölme/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>), Blood <code>0.0.26</code> için bağımsız bir uluslararasılaştırma çalışma alanıdır. Çekirdek <code>pkg/i18n</code> paketi; satır içi <code>Copy</code> BCP 47 alt etiketlerini, Unicode 18.0.0 BiDi algılama ve yalıtımını, SHA-256 ile sabitlenmiş çevrimdışı CLDR v48 verisi ile takılabilir <code>service i18n.DataProvider</code>'ı, evrensel <code>MeasureUnit</code> / <code>DurationFormat</code> / aralıklar / <code>DateSkeleton</code> / <code>*_to_parts</code>'ı, SIMD ASCII hızlandırmalı saf Blood UCA/CLDR <code>Collator</code>'ı, yerel ayara duyarlı büyük/küçük harf dönüşümünü, sıfır kopyalamalı UAX #29 sözcük/cümle bölücülerini, özel <code>service i18n.Mf2Functions</code> destekli eksiksiz Unicode MessageFormat 2.0'ı (LDML Bölüm 9), önceden derlenmiş <code>CompiledCatalog</code>'u, saf cebirsel etki <code>service i18n.Localizer</code>'ı, sahte yerelleştirmeyi, XSS güvenli HTML oluşturmayı, ARB/XLIFF 2.0/PO TMS uyumluluğunu ve derleme zamanında tip güvenli kod üretimi <code>i18n.gen</code>'i sınırlandırılmış, HashDoS korumalı bir <code>caps: []</code> paketinde sunar; ayrıca 4 isteğe bağlı eşlikçi paketle (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>) birlikte gelir.</sub></p>

---

<a id="quick-start"></a>
## 30 Saniyede Hızlı Başlangıç

`package.blood` dosyasına `blood-i18n` ekleyin ve `blood pkg lock` ile bağımlılıkları kilitleyin:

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

İsteğe bağlı birinci taraf eşlikçi paketler aynı çalışma alanında `pkg/i18n_*` altında yer alır. `.Git` üzerinden `i18n.time`, `i18n.http`, `i18n.ui` veya `i18n.tui` içe aktaran tüketiciler eşlikçi ve geçişli yetenek/FFI sınırlarını kök `grants:` içinde yetkilendirir (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`); çekirdek `i18n` ise sıfır `caps` ve sıfır `grants` gerektirir:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Bir `Catalog` nesnesini bir kez derleyin ve `Localizer.Catalog` ile `service i18n.Localizer` kapsamını sağlayın (veya `Translator.from_compiled` ile ödünç alın); böylece katalog klonlamadan otomatik `<bdi>` yalıtımlı MF2 zengin HTML, tam para birimleri, bayt birimleri ve RTL denetimlerini biçimlendirin:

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
    let rtl = i18n.Localizer.is_rtl()                                          // de-DE için false, ar-SA / he için true
}
```

---

<a id="features"></a>
## Neler Yapar

| Alan | Yetenekler | Modüller |
|---|---|---|
| **CLDR v48 Verisi ve `DataProvider`** | SHA-256 sabitli çevrimdışı CLDR `48.2.3` tabloları (yalın çekirdek `BakedProvider` + sıfır kopyalamalı 16 bölümlü `.bdat` v1 `BlobProvider.from_bytes`) ve saf `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL ve BiDi** | Satır içi `Copy` alt etiketler (`Language`, `Script`, `Region`), kurallı `-u-` uzantıları (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), `NonEmptyVec` geri dönüş zincirleri, CLDR olası alt etiketler ve takma adlar, 37 alfabe RTL, sıfır ayırmalı Unicode 18.0.0 `TextDirection.detect`. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP ve POSIX Uzlaşması** | Sınırlandırılmış RFC 9110 `Accept-Language` ayrıştırıcısı (tam binde bir `q`, `;q=0` dışlamaları), RFC 4647 Lookup ve Filtering, `LC_ALL` / `LC_MESSAGES` / `LANG` algılama. | `locale/negotiate.blood`, `i18n.blood` |
| **6 Biçimli CLDR Çoğullar ve Aralıklar** | 224 asıl, 108 sıra sayısı ve 91 çoğul aralığı dili için `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`) üzerinde `Zero`, `One`, `Two`, `Few`, `Many`, `Other` kuralları. | `plural.blood`, `plural_operands.blood` |
| **Tam MF2, Derlenmiş IR ve `<bdi>` HTML** | LDML Bölüm 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, özel `:ns:func` (`FunctionRegistry` ve `service Mf2Functions`), `@attr`, tanılama `FormatResult`, otomatik `FSI`..`PDI` ve `<bdi>` yalıtımı, önceden derlenmiş `CompiledMessage`, XSS güvenli `html.Html` (17 izinli etiket). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Tam Sayılar, 166 Para Birimi ve Aralıklar** | 96-bit `decimal.Decimal` biçimlendirme (Batı `3,3` ve Hint `3,2`), 5 sayı sistemi (`latn`, `arab`, `arabext`, `deva`, `beng`), sıfır ayırmalı `*_into` ve `parse_decimal`, 166 aktif ISO 4217 para biriminin tamamı + 255 bölge varsayılanı, `Standard`/`Accounting` stilleri, yerelleştirilmiş aralıklar ve `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **Birimler, Süre, Tarih ve İskeletler** | 8 alanlı CLDR `MeasureUnit` (48 birim + bileşik `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), SI/IEC baytları, `CalendarForm` destekli `std.time` tarihleri, CLDR `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm` vb.), tarih/saat aralıkları, `DatePart`/`ListPart`, `RelativeStyle.Auto`, CLDR listeleri, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Sıralama, Büyük/Küçük Harf ve Bölümleme** | Saf Blood UCA 17.0.0 / CLDR 48.2 `Collator` (4 düzey, dil uyarlamaları, sayısal sıralama, `sort_key_into`, `contains`, `std.simd.u8x16` ASCII hızlı yolu), yerel ayara duyarlı `to_upper`/`to_lower`/`to_title` (`tr`/`az` `i`/`İ`/`ı`/`I`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), sıfır kopyalamalı UAX #29 `WordSegmenter` (`is_word_like`) + CLDR baskılamalı `SentenceSegmenter`. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS ve Audit v2** | Saf `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + `capacity_bytes` bütçeleme, `CompiledCatalog`, klonlamasız `Translator`, ARB / XXE korumalı XLIFF 2.0 / Gettext `.po` yükleyici ve dışa aktarıcıları (`KeyMetadata`, `PlaceholderType`), ve `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON ve SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/catalog_{arb,xliff*,po*,meta,types}.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Derleme Zamanı `i18n.gen` Kod Üretimi** | Saf Blood (`caps: []`) tip güvenli ileti kodu üreteci (`generate_from_catalog`, `generate_from_sources`), derleme zamanında anahtarları/tipleri doğrulayan hatasız `lexicon: true` uyumlu işlevler üretir ve `blood lint --dead` ile kullanılmayan anahtarları saptar. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Eşlikçi Paketler (`pkg/i18n_*`)

| Paket | Yol ve `caps` | Yetenekler |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `Disambiguation` kurallarıyla `from_civil`), `load_zone` / `load_zone_from_dir` TZif yükleme, yerelleştirilmiş saat dilimi adları (`ZoneNameStyle`) ve MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (`//` açık yönlendirme korumalı URL ön eki, çerez, `Accept-Language`), `Content-Language` ve `Vary` birleştirme, `HreflangLink` etiketleri, `with_request_translator` / `with_static_translator` / `handle_localized` (`RequestLocale` + `i18n.Translator` iletir) ve `layer LocalizedHeadersApp` (ayrıca rota işleyicilerinde doğrudan `provide { i18n.Localizer.Catalog(...) }`). |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, sıfır C/FFI) | `MessagePart` -> `ui.tokens.RichDoc` dönüşümü (`RichStylePalette`), `ui.View` RTL yerleşim yansıtma (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), `safe_link_href` ve `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Güçlendirilmiş ANSI SGR + OSC 8 oluşturma (`parts_to_ansi`), `std.text.escape_term_hazards` temizleme (`sanitize_terminal_text`), katı `sanitize_link_url` ve `tui.View` RTL yardımcıları (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Çalıştırılabilir Örnekler

Her örnek, `./scripts/verify-examples.sh` tarafından yalıtılmış bir çalışma alanında doğrulanan bağımsız Blood `0.0.26` kodudur:

```sh
./scripts/verify-examples.sh
```

| Örnek | Gösterdikleri |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | Kapsamlı `Translator`, JSON katalog yükleme, yerelleştirilmiş iletiler, `.EUR` alt birimleri, bayt boyutları, RTL denetimi. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + çoklu seçici `.match`, `{#bold}` / `{#link}` `MessagePart` aralıkları, XSS `javascript:` URL temizleme. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Hint `3,2` gruplama, `parse_decimal` (`de-DE`), `.Accounting` `USD`, göreli `yesterday`, takvim tarihi, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | İç içe `Catalog.from_json` + Lehçe `MissingPluralBranch` hatasını yakalayan `CatalogAudit` ve temiz 4 biçimli katalog karşılaştırması. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `Localizer.Catalog`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` ve `Localizer.Keys` katmanlarıyla `service i18n.Localizer`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, `FunctionRegistry` ile özel `:acme:badge` ve otomatik `<bdi>` yalıtımı. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit` (`Per` ve çoğul genişlikler), `DurationFormat`, para/tarih aralıkları, `DateSkeleton`, `Collator` (`sv`, sayısal, `contains`), `tr`/`el`/`nl`/`de` harf dönüşümü, `WordSegmenter` ve `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | `i18n.http` istek uzlaşması (URL ön eki + çerez + `Accept-Language`), `Content-Language` / `Vary`, `hreflang` HTML etiketleri ve `http.Router` içinde istek bazlı `Localizer`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `i18n.time` `MemFs` üzerinden `ZonedDateTime` TZif yükleme, DST boşluğu sivil çözümlemesi, yerelleştirilmiş bölge adları, örnek şehirler ve MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | `strict_audit_options` ile uçtan uca `i18n.gen` kod üretimi + ARB / XLIFF 2.0 / Gettext `.po` TMS iş akışı. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + `ui.View` RTL yansıtma + etkileşimli bağlantılar) ve `i18n.tui` (güçlendirilmiş ANSI SGR/OSC 8 + `tui.TestApp` + terminal tehlikesi temizleme). |

---

<a id="benchmarks"></a>
## Ölçülen Performans

Apple Silicon üzerinde ölçüldü (`blood bench --samples 10`, Blood `0.0.26`, `-O3`):

| Kıyaslama | İş Yükü | Medyan (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` SIMD `u8x16` ASCII hızlı yolu (0 ayırma) | `10.22` | `10.65` |
| `i18n.bench_plural_arabic_slovenian` | 6 biçimli Arapça + Slovence + Litvanca çoğullar (0 ayırma) | `11.65` | `12.01` |
| `i18n.bench_plural_cardinal` | Lehçe + Rusça + Fransızca asıl sayı çoğulları (0 ayırma) | `14.17` | `14.65` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (0 ayırma) | `23.96` | `25.55` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` çoğul + aralık + para birimi + ay | `29.24` | `30.45` |
| `i18n.bench_format_number_indian` | `format_decimal_into` Hint `3,2` gruplama (0 ayırma) | `33.12` | `34.69` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (0 ayırma) | `37.85` | `39.14` |
| `i18n.bench_parse_decimal_de` | `de-DE` içinde `"1.234.567,89"` üzerinde `parse_decimal` (0 ayırma) | `39.46` | `39.71` |
| `i18n.bench_parse_decimal_arab` | Doğu Arap rakamı (`ar-SA`) normalleştirme + `parse_decimal` | `47.39` | `48.89` |
| `i18n.bench_compiled_message_plural_html` | Önceden derlenmiş ICU1 çoğul + XSS güvenli HTML `*_into` (0 ayırma) | `83.08` | `94.45` |
| `i18n.bench_translator_from_compiled` | Klonlamasız `Translator.from_compiled` + `html_into` | `88.47` | `89.30` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog` geri dönüşü (`es-MX` -> `es`) + `html_into` | `116.5` | `117.5` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `117.6` | `121.2` |
| `i18n.bench_locale_parse` | 3 BCP 47 etiketinin kurallılaştırılması (`Copy` alt etiketler) | `120.4` | `128.2` |
| `i18n.bench_format_duration_into` | `format_duration_into` `Long` + `Digital` stilleri (0 ayırma) | `125.9` | `133.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`) | `135.9` | `139.6` |
| `i18n.bench_compiled_mf2_datetime_bidi` | Önceden derlenmiş MF2 `:datetime` + otomatik `<bdi>` `html_into` | `147.4` | `149.0` |
| `i18n.bench_format_measure_into` | `format_measure_into` basit + bileşik `Per` birimleri (0 ayırma) | `151.6` | `153.0` |
| `i18n.bench_compiled_mf2_match_markup` | Önceden derlenmiş MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `165.2` | `199.1` |
| `i18n.bench_format_ranges_into` | Yerelleştirilmiş para + tarih + birim `*_range_into` (0 ayırma) | `210.5` | `223.8` |
| `i18n.bench_case_map_locale_into` | Yerel ayara duyarlı `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `262.1` | `267.7` |
| `i18n.bench_format_message_plural_html` | Yorumlanan ICU1 çoğul + XSS güvenli `html.Html` | `327.6` | `338.8` |
| `i18n.bench_negotiate_lookup` | 15 dil arasında 5 girdili `Accept-Language` | `358.6` | `361.6` |
| `i18n.bench_catalog_from_json` | İç içe JSON ayrıştırma ve `SecureMap` düzleştirme | `690.5` | `716.9` |
| `i18n.bench_catalog_from_arb` | ARB katalog ayrıştırma + `@key` meta veri çıkarımı | `919.3` | `939.5` |
| `i18n.bench_mf2_match_markup` | Yorumlanan MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,106.0` | `1,114.3` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + uyarlama, 0 ayırma) | `1,267.4` | `1,284.4` |
| `i18n.bench_segmenter_word_sentence` | Sıfır kopyalamalı UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,423.2` | `1,490.1` |
| `i18n.bench_catalog_from_xliff_po` | XLIFF 2.0 + Gettext `.po` katalog ayrıştırma | `1,497.4` | `1,514.9` |
| `i18n.bench_normalize_nfc_into` | Unicode 18.0.0 `normalize_nfc_into` (ASCII/QC + NFD + CCC + Hangul, 0 ayırma) | `2,832.4` | `2,966.4` |
| `i18n.bench_i18n_gen_codegen` | Uçtan uca `i18n.gen` ARB/XLIFF/PO çözümleme ve kod üretimi | `11,976` | `12,186` |

---

<a id="used-in-production"></a>
## Üretimde Kullanım

[**Tiny Blood**](https://tinyblood.com/), **15 dilde** ve **180 yerelleştirilmiş sunucu taraflı HTML rotasında** depolamasız, gizlilik öncelikli bir görsel sıkıştırma stüdyosu ve CLI çalıştırmak için üretimde `blood-i18n` kullanır; HTTP `Accept-Language` uzlaşmasını, yerelleştirilmiş API hata yanıtlarını, istemci sözlüklerini, CLDR çoğullarını ve bayt/sayı/para birimi biçimlendirmesini tek bir saf Blood kod tabanından yönetir.

---

<a id="compatibility"></a>
## Uyumluluk ve Doğrulama

- **Araç Zinciri ve Hedefler:** Blood `0.0.26` için geliştirildi; yerel macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), Blood VM ve mekanik olarak doğrulanmış 0 içe aktarmalı `wasm32-unknown-unknown` (`338,190` (`76,261` core) B / `360,000` B bütçesi, `./scripts/verify-wasm.sh`) üzerinde doğrulandı.
- **Standart Uyumluluğu:** Resmi Unicode MF2 WG test paketi (`LDML48.2`, **461/461** = **100.0%**, `0` hariç tutma; Unicode 18.0.0 `NormalizationTest.txt` NFC `1,452/1,452` / `20,171/20,171`), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** asıl, **1,174/1,174** sıra, **441/441** çoğul aralığı, **166/166** ISO 4217 para birimi, **37/37** temel sayı sembolü, **452/452** temel `likelySubtags`), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) ve CLDR 48.2 / UCA 17.0.0 `CollationTest` (`blood test` içinde `3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted, toplam `434,107/434,107`) ile çevrimdışı mekanik olarak doğrulandı; bkz. [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Güvenlik ve DoS Sınırları:** Taşma güvenli aritmetik (`a > limit || b > limit - a`) kullanarak girdi baytı, iç içe geçme derinliği, dal, bildirim, katalog anahtarı, TMS/codegen, `MAX_DATA_BLOB_BYTES` ve `std.SecureMap` `capacity_bytes` sınırlarını katı biçimde uygular, ayrıca XXE korumalı XLIFF 2.0 ayrıştırıcı ve güçlendirilmiş eşlikçi paket güvenlik denetimleri içerir; bkz. [SECURITY.md](../../SECURITY.md).
- **Doğrulama Paketi:**

```sh
./scripts/gate.sh                      # Harness, mimari, sensörler, cldrgen+conformancegen --check, check, lint --dead + lexicon, test, guard, 12 örnek, codegen, 0 içe aktarmalı wasm32
blood test --fuzz 10s --tag fuzz       # 34 fuzz hedefinde kapsam güdümlü VM fuzzing
blood test --asan --skip-tag fuzz      # Yerel AddressSanitizer paketi
blood test --ubsan --skip-tag fuzz     # Yerel UndefinedBehaviorSanitizer paketi (191/191)
blood bench --samples 10               # İstatistiksel mikro kıyaslamalar (-O3)
```

---

<a id="roadmap"></a>
## Kararlılık ve Yol Haritası (`v1.2.0`)

`blood-i18n` `v1.2.0`, **birinci sınıf resmi Blood `pkg/i18n` kalitesi** sunar: `ensures` sözleşmeleriyle dondurulmuş SemVer `1.0` genel API'leri, %100 `///` belgeleme kapsamı (`750/750` `blood map --docs`), `0` `lexicon: true` ve `--dead` bulgusu, SHA-256 ile sabitlenmiş çevrimdışı CLDR v48 + MF2 WG uyumluluğu, derleme zamanı tip güvenli `i18n.gen` kod üretimi, ARB/XLIFF 2.0/PO TMS uyumluluğu ve çekirdek `pkg/i18n` paketini kesinlikle `caps: []` ve 0 içe aktarmalı WASM tutan 4 isteğe bağlı eşlikçi paket (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`).

> [!NOTE]
> **SemVer `1.0.0` Kararlılık Taahhüdü:** `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` ve `i18n.tui` genel API'leri tüm `1.x` sürümlerinde [Semantic Versioning](https://semver.org/) kurallarına uyar; araç zinciri sabitlemeleri Blood `0.0.x` sürümlerini izler. `1.0` sonrası yön için [docs/ROADMAP.md](../ROADMAP.md) dosyasına bakın.

---

<a id="license"></a>
## Katkı ve Lisans

Katkılarınızı bekliyoruz. Bir pull request açmadan önce lütfen [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) ve [CHANGELOG.md](../../CHANGELOG.md) dosyalarını okuyun.

`blood-i18n` Blood projenize yardımcı oluyorsa depoya yıldız verebilir veya [GitHub Sponsors üzerinden geliştirme sürecini destekleyebilirsiniz](https://github.com/sponsors/FernandoX7).

[MIT Lisansı](../../LICENSE) ile lisanslanmıştır.
