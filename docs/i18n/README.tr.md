<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n amblemi" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Yerel platformlar ve 0-içe-aktarmalı WebAssembly için saf Blood uluslararasılaştırma &amp; Unicode MessageFormat 2.0</b><br>
  <i>Sıfır FFI · Sıfır <code>std.Unsafe</code> · <code>caps: []</code> · Tam 96-bit Decimal · CLDR v48 · Unicode 18.0.0 NFC · MF2 WG 461/461 (%100) · 10.97 ns SIMD Collator</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.28-E11D48?style=flat" alt="Blood 0.0.28"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Sıfır FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 içe aktarma"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT Lisansı"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL Blood taraması"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 ve MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Tam 96-bit Decimal"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/MF2%20WG-461%2F461%20(100%25)-0284C7?style=flat" alt="MF2 WG 461/461 (%100)"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Üretimde · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#why-blood-i18n">Neden blood-i18n?</a> ·
  <a href="#quick-start">Hızlı başlangıç</a> ·
  <a href="#features">Özellikler</a> ·
  <a href="../GUIDE.md">Kılavuz</a> ·
  <a href="../ARCHITECTURE.md">Mimari</a> ·
  <a href="#examples">Örnekler</a> ·
  <a href="#benchmarks">Performans</a> ·
  <a href="../CONFORMANCE.md">Uyumluluk</a> ·
  <a href="#used-in-production">Üretimde</a> ·
  <a href="#compatibility">Uyum ve doğrulama</a> ·
  <a href="#roadmap">Kararlılık</a> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Saf Blood 0.0.28 · Sıfır <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 WASM İçe Aktarma</b><br><sub><code>73 KB</code> çekirdek (<code>73,188</code> B) · <code>333 KB</code> tam</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · %100</b><br><sub>224 çoğul · 166 para birimi · 48 birim</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (%100) · %100 NFC/Harf/Bölme/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub>Blood <code>0.0.28</code> için kendi kendine yeten, üretimde kanıtlanmış uluslararasılaştırma çalışma alanı: saf <code>caps: []</code> çekirdek <code>pkg/i18n</code> (BCP 47, CLDR v48, tam <code>Decimal</code>, UCA/CLDR <code>Collator</code>, Unicode 18.0.0 NFC/BiDi/büyük-küçük harf/UAX #29, tam MF2, cebirsel efektler, XSS-güvenli HTML, TMS birlikte çalışabilirliği ve tip-güvenli <code>i18n.gen</code> kod üretimi) ile 4 yalıtılmış yardımcı paket (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="why-blood-i18n"></a>
## Neden `blood-i18n`?

| Ayırt Edici Özellik | Doğrulanmış Mühendislik Kanıtı |
|---|---|
| **Saf Blood `caps: []` ve 0-İçe-Aktarmalı WASM** | Megabaytlarca C++ ICU4C bağlaması yok, sıfır FFI ve sıfır `std.Unsafe`. LTO ayıklaması ile minimal çekirdek **`73,188` B** macOS / **`75,669` B** Ubuntu CI (`<= 90 KB`), tam etkileşimli sonda **`333,313` B** macOS / **`342,277` B** Ubuntu CI (`<= 360 KB`) boyutunda **`0` konak içe aktarması** ile derlenir. |
| **Tam 96-bit `Decimal` Aritmetiği** | Her sayı, yüzde, ölçü birimi ve ISO 4217 para birimi (aktif tüm **166** para birimi, 0/2/3/4 ondalık) IEEE-754 kayan nokta sapması olmadan tam `decimal.Decimal` ve `std.i64.unsigned_abs` ile çalışır. |
| **Blood Doğal Cebirsel Efektleri** | İş mantığını (Blood `0.0.28` `service` varsayılan parametreleriyle `needs { i18n.Localizer }`) veri katmanından (`DataProvider.Baked` / sıfır-kopya `DataProvider.Blob`), özel `:ns:func` biçimleyicilerden (`service Mf2Functions`) ve QA sahte yerelleştirmeden (`Localizer.Pseudo(.EnXa \| .ArXb)`) katalog klonlamadan ayırın. |
| **Derleme Zamanı Tip Güvenliği (`i18n.gen`)** | JSON, ARB, XXE-korumalı XLIFF 2.0 ve Gettext `.po` kataloglarını hatasız Blood işlevlerine derleyin; `blood check` eksik anahtarları veya yanlış tipleri engeller, `blood lint --dead` kullanılmayan anahtarları otomatik yakalar. |
| **%100,0 Resmi Unicode Uyumluluğu** | Resmi Unicode MF2 WG `LDML48.2` paketinde **461/461 (%100,0, `0` dışlama)**, `std.text` tabanlı Unicode 18.0.0 NFC'de **%100,0** (`blood test` `1,452/1,452`, tam üst akış `20,171/20,171`, `900.3 ns`), CLDR v48 çoğul/para birimleri, `SpecialCasing`, UAX #29 Word/Sentence Break ve UCA 17.0.0 `CollationTest` (`434,107/434,107`) üzerinde **%100,0**. |
| **15 ns Altı Sıcak Yollar ve Sıfır Ayırma** | **`10.97 ns`** SIMD ASCII `Collator`, **`12.65-14.44 ns`** 6-biçimli/sayısal çoğullar, **`27.56 ns`** Almanca `parse_decimal` ve **`34.19-37.85 ns`** Hint sayıları, `DataProvider.Baked` ile ISO 4217 para birimleri (`-O3`); **`29`** `@budget(max_heap_allocs: 0)` koruması ile güvence altında. |
| **Hazır GitHub Release `.bdat` Paketleri** | Varsayılan hafif yerleşik çekirdekle başlayın veya [GitHub Releases](https://github.com/FernandoX7/blood-i18n/releases) üzerinden SHA-256 doğrulamalı `cldr48-core.bdat` (`3.9 MiB`) ve `cldr48-full.bdat` (`5.9 MiB`, 459 sayı yereli ve 7.788 olası alt etiket) + `SHA256SUMS.txt` indirip `BlobProvider.from_bytes` ile sıfır-kopya yükleyin. |
| **Üretimde Ölçekli Kanıt** | Tek bir saf Blood kod tabanıyla **15 dilde** ve **180 sunucu-oluşturmalı yerelleştirilmiş rotada** [**Tiny Blood**](https://tinyblood.com/) hizmetine güç verir. |

---

<a id="quick-start"></a>
## 30 Saniyede Hızlı Başlangıç

`package.blood` dosyasına `blood-i18n` ekleyin ve `blood pkg lock` ile bağımlılıkları kilitleyin:

```blood
Package {
    name: "my_app"
    toolchain: "0.0.28"
    entry: "my_app.main"
    deps: [
        Dep {
            name: "i18n"
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n" }
        }
    ]
}
```

İsteğe bağlı resmi yardımcı paketler aynı çalışma alanında `pkg/i18n_*` altında yer alır. `.Git` ile `i18n.time`, `i18n.http`, `i18n.ui` veya `i18n.tui` kullanan projeler geçişli yetki ve FFI izinlerini kök `grants:` içinde açık `source: .Blood` ile belirtir (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`); çekirdek `i18n` ise sıfır `caps` ve sıfır `grants` gerektirir:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Bir `Catalog` nesnesini tek seferde derleyip `Localizer.Catalog` ile `service i18n.Localizer` sağlayın (veya `Translator.from_compiled` ile ödünç alın) ve katalog klonlamadan, Blood `0.0.28` `service` varsayılan parametreleriyle otomatik `<bdi>` yalıtımlı MF2 zengin HTML, tam para birimleri, bayt boyutları ve RTL denetimleri üretin:

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#)?
let compiled = cat.compile()?

provide { i18n.Localizer.Catalog(de, compiled) } {
    let cta = i18n.Localizer.html("hero.cta", [i18n.arg_i64("n", 3i64)])?     // html.Html: cta.as_str() == "Speichere <strong>3 Dateien</strong>"
    let price = i18n.Localizer.currency_minor(1999i64, .EUR)                   // varsayılan CurrencyOptions {}
    let size = i18n.Localizer.bytes(2_500_000u64)
    let rtl = i18n.Localizer.is_rtl()                                          // de-DE için false, ar-SA / he için true
}
```

459 CLDR sayı yerelinin ve 7.788 olası alt etiketin tamamına mı ihtiyacınız var? GitHub Releases üzerinden `cldr48-core.bdat` / `cldr48-full.bdat` + `SHA256SUMS.txt` indirin ve `BlobProvider.from_bytes` ile sıfır-kopya yükleyin; bkz. [docs/GUIDE.md](../GUIDE.md#pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning).

---

<a id="features"></a>
## Neler Sunar

| Alan | Özellikler | Modüller |
|---|---|---|
| **CLDR v48 Verisi ve `DataProvider`** | Çevrimdışı SHA-256 sabitli CLDR `48.2.3` tabloları (hafif çekirdek `BakedProvider` + GitHub Releases üzerinde yayımlanan sıfır-kopya 16 bölümlü `BlobProvider.from_bytes` `.bdat` v1 paketleri) ve saf `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL ve BiDi** | Satır içi `Copy` alt etiketler (`Language`, `Script`, `Region`), kanonik `-u-` uzantıları (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), `NonEmptyVec` yedek zincirleri, CLDR olası alt etiketler ve takma adlar, 37 yazı sisteminde RTL, sıfır ayırmalı Unicode 18.0.0 `TextDirection.detect`. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP ve POSIX Müzakeresi** | Sınırlı RFC 9110 `Accept-Language` ayrıştırıcısı (binde hassasiyetinde `q`, `;q=0` dışlamaları), RFC 4647 Lookup ve Filtering, `LC_ALL` / `LC_MESSAGES` / `LANG` algılama. | `locale/negotiate.blood`, `i18n.blood` |
| **6 Biçimli CLDR Çoğullar ve Aralıklar** | `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`) üzerinde `Zero`, `One`, `Two`, `Few`, `Many`, `Other` için tam kardinal (224 yerel), sıralı (108 yerel) ve çoğul aralığı (91 yerel) kuralları. | `plural.blood`, `plural_operands.blood` |
| **Tam MF2, Derlenmiş IR ve `<bdi>` HTML** | LDML Bölüm 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, özel `:ns:func` (`FunctionRegistry` ve `service Mf2Functions`), `@attr`, tanılayıcı `FormatResult`, otomatik `FSI`..`PDI` ve `<bdi>` yalıtımı, ön derlemeli `CompiledMessage`, XSS-güvenli `html.Html` (17 izinli etiket). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Tam Sayılar, 166 Para Birimi ve Aralıklar** | 96-bit `decimal.Decimal` biçimlendirme (Batı `3,3` ve Hint `3,2` gruplama), 5 rakam sistemi (`latn`, `arab`, `arabext`, `deva`, `beng`), sıfır ayırmalı `*_into` ve `parse_decimal`, aktif 166 ISO 4217 para birimi + 255 bölge varsayılanı, `Standard`/`Accounting` stilleri, yerelleştirilmiş aralıklar ve `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/compact.blood`, `number/currency.blood`, `number/measure_range.blood`, `locale/locale_data.blood` |
| **Birimler, Süreler, Tarihler ve Adlar** | 8 alanlı CLDR `MeasureUnit` (48 birim + bileşik `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), SI/IEC baytlar, `CalendarForm` destekli `std.time` tarihleri, CLDR `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm` vb.), tarih/saat aralıkları, `DatePart`/`ListPart`, `RelativeStyle.Auto`, CLDR listeleri, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Sıralama, NFC, Büyük/Küçük Harf ve Bölümleme** | Saf Blood UCA 17.0.0 / CLDR 48.2 `Collator` (4 düzey, dil uyarlamaları, sayısal sıralama, `sort_key_into`, `contains`, `std.simd.u8x16` ASCII hızlı yolu), `std.text` tabanlı Unicode 18.0.0 NFC (`is_nfc`/`normalize_nfc`/`normalize_nfc_into`, sıfır ayırmalı ASCII/`< U+0300` hızlı yolu, `900.3 ns`, %100 `NormalizationTest.txt`), yerel duyarlı `to_upper`/`to_lower`/`to_title` (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), sıfır-kopya UAX #29 `WordSegmenter` (`is_word_like`) + CLDR kısaltma bastırmalı `SentenceSegmenter`. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS ve Audit v2** | Varsayılan parametreli saf `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + `capacity_bytes` bütçesi, `CompiledCatalog`, klonsuz `Translator`, ARB / XXE-korumalı XLIFF 2.0 / Gettext `.po` yükleyici-dışa aktarıcıları (`KeyMetadata`, `PlaceholderType`) ve `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON ve SARIF `2.1.0`). | `catalog/localizer*.blood`, `catalog/pseudo.blood`, `catalog/catalog*.blood`, `catalog/compiled_catalog.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Derleme Zamanı `i18n.gen` Kod Üretimi** | Saf Blood (`caps: []`) tip-güvenli mesaj kodu üreticisi (`generate_from_catalog`, `generate_from_sources`): `lexicon: true` uyumlu hatasız işlevler üretir, anahtar/tip denetimi yapar ve `blood lint --dead` ile ölü anahtarları yakalar. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Yardımcı Paketler (`pkg/i18n_*`)

| Paket | Yol ve `caps` | Özellikler |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, DST boşluk/çakışmaları için `Disambiguation` içeren `from_civil`), TZif yükleme `load_zone` / `load_zone_from_dir`, yerelleştirilmiş saat dilimi adları (`ZoneNameStyle`) ve MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (`//` ve `/\` açık yönlendirme korumalı URL öneki, çerez, `Accept-Language`), `Content-Language` ve `Vary` başlık birleştirme, `HreflangLink` etiketleri, `with_request_translator` / `with_static_translator` / `handle_localized` ve `layer LocalizedHeadersApp`. |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, sıfır C/FFI) | `MessagePart` değerinden `ui.tokens.RichDoc` (`RichStylePalette`), `ui.View` RTL yerleşim aynalama (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), güçlendirilmiş yerelleştirilmiş `ui.Alert` (`localized_alert`, `localizer_alert`), `safe_link_href` ve `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Güçlendirilmiş ANSI SGR + OSC 8 işleme (`parts_to_ansi`), `std.text.escape_term_hazards` temizleme (`sanitize_terminal_text`), katı `sanitize_link_url` ve `tui.View` RTL yardımcıları (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Çalıştırılabilir Örnekler

Her örnek, `./scripts/verify-examples.sh` tarafından yalıtılmış bir çalışma alanında doğrulanan bağımsız Blood `0.0.28` kodudur:

```sh
./scripts/verify-examples.sh
```

| Örnek | Gösterdikleri |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | Kapsamlı `Translator`, JSON katalog yükleme, yerelleştirilmiş mesajlar, `.EUR` alt birimleri, bayt boyutları, RTL denetimi. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + çok seçicili `.match`, `{#bold}` / `{#link}` `MessagePart` aralıkları, `javascript:` XSS URL temizleme. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Hint `3,2` gruplama, `parse_decimal` (`de-DE`), `.Accounting` `USD`, göreli `yesterday`, tarih, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | İç içe `Catalog.from_json` + `CatalogAudit` ile Lehçe `MissingPluralBranch` yakalama ve temiz 4 biçimli katalog. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `Localizer.Catalog`, Blood `0.0.28` `service` varsayılan parametreleri, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` ve `Localizer.Keys` ile `service i18n.Localizer`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, `FunctionRegistry` ile özel `:acme:badge` ve otomatik `<bdi>` yalıtımı. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit` (`Per` ve çoğullar), `DurationFormat`, para/tarih aralıkları, `DateSkeleton`, `Collator` (`sv`, sayısal, `contains`), `tr`/`el`/`nl`/`de` harf dönüşümü, `WordSegmenter` ve `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | `i18n.http` istek müzakeresi (URL öneki + çerez + `Accept-Language`), `Content-Language` / `Vary`, `hreflang` HTML etiketleri ve `http.Router` içinde istek başına `Localizer`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `i18n.time` `ZonedDateTime`, `MemFs` ile TZif yükleme, DST boşluk çözümü, yerelleştirilmiş bölge adları, örnek şehirler ve MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | Uçtan uca `i18n.gen` + ARB / XLIFF 2.0 / Gettext `.po` TMS iş akışı ve `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + `ui.View` RTL aynalama + güçlendirilmiş yerelleştirilmiş `ui.Alert` + etkileşimli bağlantılar) ve `i18n.tui` (güçlendirilmiş ANSI SGR/OSC 8 + `tui.TestApp` + terminal temizleme). |

---

<a id="benchmarks"></a>
## Ölçülen Performans

Apple Silicon üzerinde ölçüldü (`blood bench --samples 10`, `v1.3.0`, Blood `0.0.28`, `-O3`, tepe RSS `2.5-3.1 MiB`):

| Kıyaslama | İş Yükü | Medyan (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` SIMD `u8x16` ASCII hızlı yolu (0 ayırma) | `10.97` | `11.46` |
| `i18n.bench_plural_arabic_slovenian` | 6 biçimli Arapça + Slovence + Litvanca çoğullar (0 ayırma) | `12.65` | `16.67` |
| `i18n.bench_plural_cardinal` | Lehçe + Rusça + Fransızca kardinal çoğullar (0 ayırma) | `14.44` | `16.49` |
| `i18n.bench_parse_decimal_de` | `de-DE` içinde `"1.234.567,89"` için `parse_decimal` (0 ayırma) | `27.56` | `30.61` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (0 ayırma) | `31.63` | `35.44` |
| `i18n.bench_format_number_indian` | `format_decimal_into` Hint `3,2` gruplama (0 ayırma) | `34.19` | `34.43` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` çoğul + aralık + para birimi + ay | `34.61` | `36.53` |
| `i18n.bench_parse_decimal_arab` | Doğu Arap (`ar-SA`) rakam normalleştirme + `parse_decimal` | `36.58` | `39.45` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (0 ayırma) | `37.85` | `40.47` |
| `i18n.bench_compiled_message_plural_html` | Ön derlemeli ICU1 çoğul + XSS-güvenli HTML `*_into` (0 ayırma) | `80.97` | `82.94` |
| `i18n.bench_translator_from_compiled` | Klonsuz `Translator.from_compiled` + `html_into` | `84.84` | `87.23` |
| `i18n.bench_locale_parse` | 3 BCP 47 yerel etiketinin kanonizasyonu (`Copy` alt etiketler) | `111.5` | `112.9` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog` yedeği (`es-MX` -> `es`) + `html_into` | `121.1` | `123.0` |
| `i18n.bench_format_duration_into` | `format_duration_into` `Short` + `Digital` stilleri (0 ayırma) | `128.0` | `128.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMdjm` + `yMMMM`) | `137.0` | `141.2` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `143.6` | `149.7` |
| `i18n.bench_compiled_mf2_datetime_bidi` | Ön derlemeli MF2 `:datetime` + otomatik `<bdi>` `html_into` | `152.1` | `157.2` |
| `i18n.bench_format_measure_into` | `format_measure_into` basit + bileşik `Per` birimleri (0 ayırma) | `156.4` | `166.2` |
| `i18n.bench_compiled_mf2_match_markup` | Ön derlemeli MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `164.8` | `167.3` |
| `i18n.bench_format_ranges_into` | Yerelleştirilmiş para + tarih + birim `*_range_into` (0 ayırma) | `206.8` | `210.7` |
| `i18n.bench_case_map_locale_into` | Yerel duyarlı `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `280.5` | `283.0` |
| `i18n.bench_format_message_plural_html` | Yorumlanan ICU1 çoğul + XSS-güvenli `html.Html` | `330.7` | `332.9` |
| `i18n.bench_negotiate_lookup` | 15 yerel karşısında 5 girdili `Accept-Language` | `366.1` | `375.3` |
| `i18n.bench_catalog_from_json` | İç içe JSON katalog ayrıştırma ve `SecureMap` düzleştirme | `748.3` | `756.4` |
| `i18n.bench_normalize_nfc_into` | `std.text` UAX #15 üzerinden Unicode 18.0.0 `normalize_nfc_into` (0 ayırma) | `900.3` | `940.1` |
| `i18n.bench_catalog_from_arb` | ARB katalog ayrıştırma + `@key` üstveri çıkarımı | `943.7` | `952.1` |
| `i18n.bench_mf2_match_markup` | Yorumlanan MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,194.9` | `1,222.5` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + uyarlama, 0 ayırma) | `1,404.6` | `1,434.2` |
| `i18n.bench_segmenter_word_sentence` | Sıfır-kopya UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,456.2` | `1,677.2` |
| `i18n.bench_catalog_from_xliff_po` | XLIFF 2.0 + Gettext `.po` katalog ayrıştırma | `1,486.5` | `1,508.0` |
| `i18n.bench_i18n_gen_codegen` | Uçtan uca `i18n.gen` ARB/XLIFF/PO analizi ve kod üretimi | `12,835` | `13,727` |

---

<a id="used-in-production"></a>
## Üretimde Kullanım

[**Tiny Blood**](https://tinyblood.com/), gizlilik odaklı depolamasız görsel sıkıştırma stüdyosu ve CLI aracını **15 dil** ve **180 sunucu-oluşturmalı yerelleştirilmiş HTML rotası** boyunca tek bir saf Blood kod tabanıyla çalıştırmak için üretimde `blood-i18n` kullanır (HTTP `Accept-Language` müzakeresi, yerelleştirilmiş API hataları, istemci sözlükleri, CLDR çoğulları ve bayt/sayı/para birimi biçimlendirme).

---

<a id="compatibility"></a>
## Uyumluluk ve Doğrulama

- **Araç Zinciri ve Hedefler:** Blood `0.0.28` için geliştirildi; yerel macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), Blood VM ve mekanik olarak doğrulanmış 0-içe-aktarmalı `wasm32-unknown-unknown` (`73,188` B macOS / `75,669` B Ubuntu CI minimal çekirdek vs `90,000` B bütçe; `333,313` B macOS / `342,277` B Ubuntu CI tam sonda vs `360,000` B bütçe, `./scripts/verify-wasm.sh`) üzerinde doğrulandı.
- **Standart Uyumluluğu:** Resmi Unicode MessageFormat 2.0 WG (`LDML48.2`, **461/461** = **%100,0**, `0` dışlama), Unicode 18.0.0 `NormalizationTest.txt` NFC (`blood test` **1,452/1,452**, tam üst akış `20,171/20,171`), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** kardinal, **1,174/1,174** sıralı, **441/441** çoğul aralıkları, **166/166** ISO 4217 para birimi, **37/37** temel sayı sembolü, **452/452** temel `likelySubtags`), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) ve CLDR 48.2 / UCA 17.0.0 `CollationTest` (`blood test` `3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted, tam `434,107/434,107`) çevrimdışı mekanik olarak doğrulandı; bkz. [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Güvenlik ve DoS Sınırları:** Taşma-güvenli aritmetik (`a > limit || b > limit - a`) ile girdi uzunluğu, iç içe geçme derinliği, dal, bildirim, anahtar, TMS/codegen, `MAX_DATA_BLOB_BYTES` ve `std.SecureMap` `capacity_bytes` sınırlarını uygular; XXE-korumalı XLIFF 2.0 ayrıştırma ve güçlendirilmiş yardımcı paket kontrolleri (`ui.Window.show_alert` değişmezlerini sağlayan `localized_alert`/`localizer_alert` dahil) içerir. **35/35** 10 sn VM fuzzer (`837,930` vaka, `0` tuzak), `229/229` dev testi, `194/194` `--release --guard` / `--asan` / `--ubsan`, `29` `@budget(max_heap_allocs: 0)` koruması, `752/752` `pub` öğesi + `708/708` alan/varyant/işlem (`scripts/arch_docs.py`) ve `35/35` sensör testi ile doğrulandı; bkz. [SECURITY.md](../../SECURITY.md).
- **Belgeler ve Doğrulama Paketi:** [docs/GUIDE.md](../GUIDE.md) ve [docs/ARCHITECTURE.md](../ARCHITECTURE.md) belgelerini okuyun veya yerelde çalıştırın:

```sh
./scripts/gate.sh                      # 8 aşamalı kapı: harness, mimari, sensörler, cldrgen+conformancegen --check, check, lint --dead + lexicon, arch_docs, test, guard, 12 örnek + core/full/subset BDAT E2E, codegen, çift 0-import wasm32
blood test --fuzz 10s --tag fuzz       # 35 hedefte kapsama güdümlü VM fuzzing
blood test --asan --skip-tag fuzz      # Yerel AddressSanitizer paketi (194/194)
blood test --ubsan --skip-tag fuzz     # Yerel UndefinedBehaviorSanitizer paketi (194/194)
blood bench --samples 10               # İstatistiksel mikro kıyaslamalar (-O3, 31 kıyaslama)
```

---

<a id="roadmap"></a>
## Kararlılık ve Yol Haritası (`v1.3.1`)

`blood-i18n` `v1.3.1`, tam **Blood `0.0.28`** desteği (`v1.0.0`--`v1.3.0` ile %100 SemVer geriye dönük uyumlu) üzerine `scripts/markdown_links.py` içinde güçlendirilmiş URL ana bilgisayar doğrulaması (`35/35` sensör testi, CodeQL CWE-20 çözümü) ekler: `Localizer`, `localizer_*`, `Translator` ve `DataProvider` genelinde `service` varsayılan parametreleri, `i18n.ui` içinde saf `caps: []` güçlendirilmiş yerelleştirilmiş `ui.Alert` oluşturucuları, ve `std.text` üzerine tam Unicode 18.0.0 UAX #15 birleştirmesi (`-30,069` B yinelenen tablo, **3,34x** daha hızlı `normalize_nfc_into` `900.3 ns`, 0-içe-aktarmalı WASM **`73,188` B** macOS / **`75,669` B** Linux minimal çekirdek ve **`333,313` B** macOS / **`342,277` B** Linux tam [`17,723` B Linux payı]); **461/461 (%100,0, `0` dışlama)** MF2 WG, GitHub Releases'ta otomatik `.bdat` + `SHA256SUMS.txt` dağıtımı, `752/752` `pub` öğesi + `708/708` alan/varyant/işlem (`scripts/arch_docs.py`), `0` `lexicon: true` ve `--dead` bulgusu, `35/35` fuzz hedefi ve 4 güçlendirilmiş yardımcı paketle (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) `pkg/i18n` `caps: []` saflığını korur.

> [!NOTE]
> **SemVer `1.0.0` Kararlılık Taahhüdü:** `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` ve `i18n.tui` genel API'leri tüm `1.x` sürümleri boyunca [Semantic Versioning](https://semver.org/) ilkelerini izler; araç zinciri sabitleri ise üst akış Blood `0.0.x` sürümlerini takip eder. `1.0` sonrası yön için [docs/ROADMAP.md](../ROADMAP.md) belgesine bakın.

---

<a id="license"></a>
## Katkı ve Lisans

Katkılarınızı bekliyoruz. Pull request açmadan önce [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) ve [CHANGELOG.md](../../CHANGELOG.md) belgelerini okuyun.

`blood-i18n` Blood projenize yardımcı oluyorsa depoya yıldız verebilir veya [GitHub Sponsors üzerinden geliştirmeyi destekleyebilirsiniz](https://github.com/sponsors/FernandoX7).

[MIT Lisansı](../../LICENSE) altında lisanslanmıştır.
