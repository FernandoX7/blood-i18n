<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n amblemi" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Yerel hedefler ve WebAssembly için saf Blood uluslararasılaştırma ve Unicode MessageFormat 2.0</b><br>
  <i>FFI Yok · <code>std.Unsafe</code> Yok · <code>caps: []</code> · Tam 96-bit Decimal · CLDR v48 · MF2 WG 450/450 · Çoğul 11,2 ns</i>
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
    <td align="center" width="25%"><b>0 WASM İçe Aktarma</b><br><sub><code>341,523</code> B / <code>360,000</code> B bütçe</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · %100</b><br><sub>224 asıl · 108 sıra · 166 para birimi</sub></td>
    <td align="center" width="25%"><b>MF2 WG · 450/450</b><br><sub>LDML Bölüm 9 · Oto BiDi &lt;bdi&gt;</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>), Blood <code>0.0.26</code> için bağımsız bir uluslararasılaştırma kütüphanesidir. Satır içi <code>Copy</code> BCP 47 alt etiketlerini, Unicode 18.0.0 BiDi algılama ve yalıtımını, SHA-256 ile sabitlenmiş çevrimdışı CLDR v48 verisi ile takılabilir <code>service i18n.DataProvider</code>'ı, özel <code>service i18n.Mf2Functions</code> destekli eksiksiz Unicode MessageFormat 2.0'ı (LDML Bölüm 9), önceden derlenmiş <code>CompiledCatalog</code>'u, saf cebirsel etki <code>service i18n.Localizer</code>'ı, sahte yerelleştirmeyi ve XSS güvenli HTML oluşturmayı sınırlandırılmış, HashDoS korumalı bir <code>caps: []</code> paketinde bir araya getirir.</sub></p>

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
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v0.4.1" }
        }
    ]
}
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
| **CLDR v48 Verisi ve `DataProvider`** | SHA-256 sabitli çevrimdışı CLDR `48.2.3` tabloları (yalın çekirdek `BakedProvider` + sıfır kopyalamalı `.bdat` v1 `BlobProvider.from_bytes`) ve saf `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob.blood`, `data/cldr_*.blood` |
| **BCP 47, RTL ve BiDi** | Satır içi `Copy` alt etiketler (`Language`, `Script`, `Region`), kurallı `-u-` uzantıları (`ca`, `co`, `hc`, `ms`, `nu`), `NonEmptyVec` geri dönüş zincirleri, CLDR olası alt etiketler ve takma adlar, 37 alfabe RTL, sıfır ayırmalı Unicode 18.0.0 `TextDirection.detect`. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP ve POSIX Uzlaşması** | Sınırlandırılmış RFC 9110 `Accept-Language` ayrıştırıcısı (tam binde bir `q`, `;q=0` dışlamaları), RFC 4647 Lookup ve Filtering, `LC_ALL` / `LC_MESSAGES` / `LANG` algılama. | `locale/negotiate.blood`, `i18n.blood` |
| **6 Biçimli CLDR Çoğullar ve Aralıklar** | 224 asıl, 108 sıra sayısı ve 91 çoğul aralığı dili için `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`) üzerinde `Zero`, `One`, `Two`, `Few`, `Many`, `Other` kuralları. | `plural.blood`, `plural_operands.blood` |
| **Tam MF2, Derlenmiş IR ve `<bdi>` HTML** | LDML Bölüm 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, özel `:ns:func` (`FunctionRegistry` ve `service Mf2Functions`), `@attr`, tanılama `FormatResult`, otomatik `FSI`..`PDI` ve `<bdi>` yalıtımı, önceden derlenmiş `CompiledMessage`, XSS güvenli `html.Html` (17 izinli etiket). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Tam Sayılar ve 166 Para Birimi** | 96-bit `decimal.Decimal` biçimlendirme (Batı `3,3` ve Hint `3,2`), 5 sayı sistemi (`latn`, `arab`, `arabext`, `deva`, `beng`), sıfır ayırmalı `*_into` ve `parse_decimal`, 166 aktif ISO 4217 para biriminin tamamı + 255 bölge varsayılanı, `Standard` ve `Accounting` stilleri. | `number/number.blood`, `number/number_parse.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **Birimler, Tarihler, Listeler ve Adlar** | SI/IEC baytları, `MP`, `px`, `ms`, `dB`, `CalendarForm` (`Format` / `Standalone`) destekli `std.time` takvim tarihleri, `RelativeStyle.Auto`, CLDR listeleri, `Intl.DisplayNames` (`language`, `script`, `region`, `currency`). | `units.blood`, `datetime/datetime*.blood`, `datetime/relative_time.blood`, `list.blood`, `display_names.blood` |
| **`Localizer`, `Catalog` ve Audit v2** | Saf `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + `capacity_bytes` bütçeleme, `CompiledCatalog`, klonlamasız `Translator` ve `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, JSON ve SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |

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

---

<a id="benchmarks"></a>
## Ölçülen Performans

Apple Silicon üzerinde ölçüldü (`blood bench --samples 5`, Blood `0.0.26`, `-O3`):

| Kıyaslama | İş Yükü | Medyan (ns/iter) | p95 (ns/iter) | Tepe RSS |
|---|---|---:|---:|---:|
| `i18n.bench_plural_arabic_slovenian` | 6 biçimli Arapça + Slovence + Litvanca çoğullar (0 ayırma) | `11.23` | `11.31` | `2.4 MiB` |
| `i18n.bench_plural_cardinal` | Lehçe + Rusça + Fransızca asıl sayı çoğulları (0 ayırma) | `11.39` | `11.40` | `2.4 MiB` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` çoğul + aralık + para birimi + ay | `28.54` | `29.67` | `2.5 MiB` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (0 ayırma) | `29.56` | `29.63` | `2.3 MiB` |
| `i18n.bench_format_number_indian` | `format_decimal_into` Hint `3,2` gruplama (0 ayırma) | `32.32` | `33.58` | `2.4 MiB` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (0 ayırma) | `37.15` | `38.16` | `2.5 MiB` |
| `i18n.bench_parse_decimal_de` | `de-DE` içinde `"1.234.567,89"` üzerinde `parse_decimal` (0 ayırma) | `38.43` | `38.85` | `2.5 MiB` |
| `i18n.bench_parse_decimal_arab` | Doğu Arap rakamı (`ar-SA`) normalleştirme + `parse_decimal` | `43.62` | `45.36` | `2.4 MiB` |
| `i18n.bench_compiled_message_plural_html` | Önceden derlenmiş ICU1 çoğul + XSS güvenli HTML `*_into` (0 ayırma) | `67.24` | `67.90` | `2.6 MiB` |
| `i18n.bench_locale_parse` | 3 BCP 47 etiketinin kurallılaştırılması (`Copy` alt etiketler) | `72.75` | `73.37` | `2.4 MiB` |
| `i18n.bench_translator_from_compiled` | Klonlamasız `Translator.from_compiled` + `html_into` | `87.75` | `88.06` | `2.7 MiB` |
| `i18n.bench_compiled_mf2_datetime_bidi` | Önceden derlenmiş MF2 `:datetime` + otomatik `<bdi>` `html_into` | `136.3` | `137.5` | `2.7 MiB` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog` geri dönüşü (`es-MX` -> `es`) + `html_into` | `142.0` | `142.3` | `2.7 MiB` |
| `i18n.bench_compiled_mf2_match_markup` | Önceden derlenmiş MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `146.7` | `149.8` | `2.7 MiB` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `148.2` | `148.7` | `2.7 MiB` |
| `i18n.bench_negotiate_lookup` | 15 dil arasında 5 girdili `Accept-Language` | `289.1` | `295.1` | `2.5 MiB` |
| `i18n.bench_format_message_plural_html` | Yorumlanan ICU1 çoğul + XSS güvenli `html.Html` | `321.8` | `327.8` | `2.6 MiB` |
| `i18n.bench_catalog_from_json` | İç içe JSON ayrıştırma ve `SecureMap` düzleştirme | `529.7` | `603.6` | `2.5 MiB` |
| `i18n.bench_mf2_match_markup` | Yorumlanan MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,164.9` | `1,166.4` | `2.7 MiB` |

---

<a id="used-in-production"></a>
## Üretimde Kullanım

[**Tiny Blood**](https://tinyblood.com/), **15 dilde** ve **180 yerelleştirilmiş sunucu taraflı HTML rotasında** depolamasız, gizlilik öncelikli bir görsel sıkıştırma stüdyosu ve CLI çalıştırmak için üretimde `blood-i18n` kullanır; HTTP `Accept-Language` uzlaşmasını, yerelleştirilmiş API hata yanıtlarını, istemci sözlüklerini, CLDR çoğullarını ve bayt/sayı/para birimi biçimlendirmesini tek bir saf Blood kod tabanından yönetir.

---

<a id="compatibility"></a>
## Uyumluluk ve Doğrulama

- **Araç Zinciri ve Hedefler:** Blood `0.0.26` için geliştirildi; yerel macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), Blood VM ve mekanik olarak doğrulanmış 0 içe aktarmalı `wasm32-unknown-unknown` (`341,523` B / `360,000` B bütçesi, `./scripts/verify-wasm.sh`) üzerinde doğrulandı.
- **Standart Uyumluluğu:** Resmi Unicode MF2 WG test paketi (`LDML48.2`, NFC dışı **450/450** başarılı; 11 NFC durumu belgeli) ve Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** asıl, **1,174/1,174** sıra, **441/441** çoğul aralığı, **166/166** ISO 4217 para birimi, **37/37** temel sayı sembolü, **452/452** temel `likelySubtags`) ile çevrimdışı mekanik olarak doğrulandı; bkz. [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Güvenlik ve DoS Sınırları:** Taşma güvenli aritmetik (`a > limit || b > limit - a`) kullanarak girdi baytı, iç içe geçme derinliği, dal, bildirim, katalog anahtarı, `MAX_DATA_BLOB_BYTES` ve `std.SecureMap` `capacity_bytes` sınırlarını katı biçimde uygular; bkz. [SECURITY.md](../../SECURITY.md).
- **Doğrulama Paketi:**

```sh
./scripts/gate.sh                      # Harness, mimari, sensörler, cldrgen+conformancegen --check, check, lint --dead + lexicon, test, guard, 7 örnek, 0 içe aktarmalı wasm32
blood test --fuzz 10s --tag fuzz       # 16 fuzz hedefinde kapsam güdümlü VM fuzzing
blood test --asan --skip-tag fuzz      # Yerel AddressSanitizer paketi
blood bench --samples 5                # İstatistiksel mikro kıyaslamalar (-O3)
```

---

<a id="roadmap"></a>
## Yol Haritası ve 1.0 Öncesi Durum

`blood-i18n`, **birinci sınıf resmi Blood `pkg/i18n` kalitesine** (`v1.0.0`) ulaşmak için aktif olarak geliştirilmektedir: `v0.4.0`'ın çevrimdışı CLDR v48 veri hattı, takılabilir `service i18n.DataProvider`, tam Unicode MF2 uyumluluğu ve otomatik BiDi yalıtımının üzerine gelecek sürümler evrensel CLDR `MeasureUnit` ve aralık biçimlendirmesi, Unicode UCA sıralama (`Collator`), derleme zamanında tip güvenli kod üretimi (`i18n.gen`) ve ekosistem köprüleri (`i18n.http`, `i18n.time`, `i18n.ui`, `i18n.tui`) ekleyecektir.

> [!NOTE]
> Hem Blood (`0.0.x`) hem de `blood-i18n` (`0.x`) 1.0 öncesi aşamadadır ve hızla gelişmektedir. `v1.0.0` yolundaki sonraki ara sürümler kasıtlı ve geriye dönük uyumsuz API değişiklikleri içerebilir. Yaklaşan kilometre taşlarını ve tasarım hedeflerini [docs/ROADMAP.md](../ROADMAP.md) dosyasında takip edin.

---

<a id="license"></a>
## Katkı ve Lisans

Katkılarınızı bekliyoruz. Bir pull request açmadan önce lütfen [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) ve [CHANGELOG.md](../../CHANGELOG.md) dosyalarını okuyun.

`blood-i18n` Blood projenize yardımcı oluyorsa depoya yıldız verebilir veya [GitHub Sponsors üzerinden geliştirme sürecini destekleyebilirsiniz](https://github.com/sponsors/FernandoX7).

[MIT Lisansı](../../LICENSE) ile lisanslanmıştır.
