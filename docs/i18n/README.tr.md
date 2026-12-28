<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n amblemi" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Yerel hedefler ve WebAssembly için saf Blood uluslararasılaştırma ve Unicode MessageFormat 2.0</b><br>
  <i>FFI Yok · <code>std.Unsafe</code> Yok · <code>caps: []</code> · Tam 96-bit Decimal · CLDR v48 · 9,05 ns çoğullar</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Sıfır FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 İçe Aktarma"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT Lisansı"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL Blood taraması"></a>
  <br>
  <a href="#features"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 ve MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Tam 96-bit Decimal"></a>
  <a href="#examples"><img src="https://img.shields.io/badge/15--Locale-Verified-0284C7?style=flat" alt="15 Dil Doğrulandı"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Üretim · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">Hızlı Başlangıç</a> ·
  <a href="#features">Özellikler</a> ·
  <a href="#examples">Örnekler</a> ·
  <a href="#benchmarks">Kıyaslamalar</a> ·
  <a href="#used-in-production">Üretim</a> ·
  <a href="#compatibility">Uyumluluk</a> ·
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
    <td align="center" width="25%"><b>0 WASM İçe Aktarma</b><br><sub>Doğrulanmış <code>wasm32-unknown-unknown</code></sub></td>
    <td align="center" width="25%"><b>9,05 ns · 0 Ayırma</b><br><sub>CLDR v48 6 biçimli çoğullar</sub></td>
    <td align="center" width="25%"><b>15 Dil · MF2</b><br><sub>LDML Bölüm 9 ve tam Decimal</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>), Blood <code>0.0.26</code> için bağımsız bir uluslararasılaştırma kütüphanesidir. BCP 47 yerel ayarlarını, RFC 4647 uzlaşmasını, 6 kategorili CLDR v48 çoğullarını, Unicode MessageFormat 2.0'ı, <code>decimal.Decimal</code> ile tam para birimi biçimlendirmesini ve XSS güvenli HTML oluşturmayı sınırlandırılmış, DoS korumalı bir <code>caps: []</code> paketinde bir araya getirir.</sub></p>

---

<a id="quick-start"></a>
## 30 Saniyede Hızlı Başlangıç

`package.blood` dosyasına `blood-i18n` ekleyin ve `blood pkg lock` ile bağımlılıkları kilitleyin:

```blood
Package {
    name: "my_app"
    toolchain: "0.0.26"
    deps: [
        Dep {
            name: "i18n"
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v0.2.2" }
        }
    ]
}
```

Çözümlenmiş bir `Locale` ile JSON `Catalog` nesnesini `Translator` ile bir kez bağlayın; ardından MF2 zengin HTML, tam para birimleri, bayt birimleri ve RTL denetimlerini çalıştırın:

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#)?

let tr = i18n.Translator.new(de, cat)
let cta = tr.html("hero.cta", [i18n.arg_i64("n", 3i64)])?     // html.Html: cta.as_str() == "Speichere <strong>3 Dateien</strong>"
let price = tr.currency_minor(1999i64, .EUR, i18n.CurrencyOptions.default())
let size = tr.bytes(2_500_000u64)
let rtl = tr.is_rtl()                                          // de-DE için false, ar-SA / he için true
```

---

<a id="features"></a>
## Neler Yapar

| Alan | Yetenekler | Modüller |
|---|---|---|
| **BCP 47 ve RTL** | Katı ayrıştırıcı, `ll-Ssss-RR` kurallılaştırma, eski takma adlar (`iw` -> `he`, `zh-CN` -> `zh-Hans-CN`), CLDR olası alt etiketler, Open Graph ve URL kısa adları, `TextDirection` (`Ltr` / `Rtl`). | `locale/locale.blood`, `locale/locale_tables.blood` |
| **HTTP ve POSIX Uzlaşması** | Sınırlandırılmış RFC 9110 `Accept-Language` ayrıştırıcısı (tam binde bir `q`, `;q=0` dışlamaları), RFC 4647 Lookup ve Filtering, `LC_ALL` / `LC_MESSAGES` / `LANG` algılama. | `locale/negotiate.blood`, `i18n.blood` |
| **6 Biçimli CLDR Çoğullar** | 28'den fazla dil için `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`) üzerinde `Zero`, `One`, `Two`, `Few`, `Many`, `Other` tam asıl ve sıra sayısı kuralları. | `plural.blood`, `plural_operands.blood` |
| **MF2, `MessagePart` ve HTML** | LDML Bölüm 9 `.input`, `.local`, çoklu seçici `.match`, satır içi `:number` / `:percent` / `:currency` / `:bytes`, ICU1 uyumluluğu, `MessagePart` aralıkları, `html.Url.parse` ile XSS güvenli `html.Html`. | `mf2/mf2.blood`, `mf2/mf2_eval.blood`, `message_parts.blood`, `message.blood` |
| **Tam Sayılar ve Para Birimi** | 96-bit `decimal.Decimal` biçimlendirme (Batı `3,3` ve Hint `3,2`), sıfır ayırmalı `*_into` ve `parse_decimal`, 39 ISO 4217 para birimi, `Standard` ve `Accounting` stilleri. | `number/number.blood`, `number/number_parse.blood`, `number/currency.blood` |
| **Birimler, Tarihler, Listeler ve Adlar** | SI/IEC baytları, `MP`, `px`, `ms`, `dB`, `std.time` takvim tarihleri, `RelativeStyle.Auto` (`yesterday`), CLDR `Conjunction` / `Disjunction` / `Unit` listeleri, `Intl.DisplayNames` (`endonym`, `language_name`, `region_name`, `currency_name`). | `units.blood`, `datetime/datetime.blood`, `datetime/relative_time.blood`, `list.blood`, `display_names.blood` |
| **JSON `Catalog` ve `CatalogAudit`** | Sınırlandırılmış `std.json.Cursor` iç içe katalog yükleyici (`Catalog.from_json`, `merge_json`), yazı sistemi güvenli geri dönüş zincirleri, `Translator` tutamacı, `MissingPluralBranch` ve yer tutucu kaymasını yakalayan `CatalogAudit`. | `catalog/catalog.blood`, `catalog/catalog_audit.blood`, `catalog/translator.blood` |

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

---

<a id="benchmarks"></a>
## Ölçülen Performans

Apple Silicon üzerinde ölçüldü (`blood bench --samples 5`, Blood `0.0.26`, `-O3`):

| Kıyaslama | İş Yükü | Medyan (ns/iter) | p95 (ns/iter) | Tepe RSS |
|---|---|---:|---:|---:|
| `i18n.bench_plural_cardinal` | Lehçe + Rusça + Fransızca asıl sayı çoğulları (0 ayırma) | `8.80` | `8.93` | `2.3 MiB` |
| `i18n.bench_plural_arabic_slovenian` | 6 biçimli Arapça + Slovence + Litvanca çoğullar (0 ayırma) | `9.05` | `9.43` | `2.3 MiB` |
| `i18n.bench_format_number_indian` | `format_decimal_into` Hint `3,2` gruplama (0 ayırma) | `26.72` | `28.71` | `2.3 MiB` |
| `i18n.bench_parse_decimal_de` | `de-DE` içinde `"1.234.567,89"` üzerinde `parse_decimal` (0 ayırma) | `27.59` | `30.50` | `2.3 MiB` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (0 ayırma) | `46.52` | `47.87` | `2.3 MiB` |
| `i18n.bench_locale_parse` | 3 BCP 47 yerel ayar etiketinin kurallılaştırılması | `127.8` | `128.3` | `2.3 MiB` |
| `i18n.bench_format_message_plural_html` | ICU1 çoğul + XSS güvenli `html.Html` | `292.9` | `315.3` | `2.3 MiB` |
| `i18n.bench_negotiate_lookup` | 15 dil arasında 5 girdili `Accept-Language` | `427.5` | `440.7` | `2.3 MiB` |
| `i18n.bench_catalog_from_json` | İç içe JSON katalog ayrıştırma ve düzleştirme | `491.9` | `503.3` | `2.3 MiB` |
| `i18n.bench_mf2_match_markup` | Unicode MF2 `.input` + `.match` + `{#bold}` + `:bytes` HTML | `729.4` | `739.7` | `2.4 MiB` |

---

<a id="used-in-production"></a>
## Üretimde Kullanım

[**Tiny Blood**](https://tinyblood.com/), **15 dilde** ve **180 yerelleştirilmiş sunucu taraflı HTML rotasında** depolamasız, gizlilik öncelikli bir görsel sıkıştırma stüdyosu ve CLI çalıştırmak için üretimde `blood-i18n` kullanır; HTTP `Accept-Language` uzlaşmasını, yerelleştirilmiş API hata yanıtlarını, istemci sözlüklerini, CLDR çoğullarını ve bayt/sayı/para birimi biçimlendirmesini tek bir saf Blood kod tabanından yönetir.

---

<a id="compatibility"></a>
## Uyumluluk ve Doğrulama

- **Araç Zinciri ve Hedefler:** Blood `0.0.26` için geliştirildi; yerel macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), Blood VM ve mekanik olarak doğrulanmış 0 içe aktarmalı `wasm32-unknown-unknown` (`./scripts/verify-wasm.sh`) üzerinde doğrulandı.
- **Güvenlik ve DoS Sınırları:** Taşma güvenli aritmetik (`a > limit || b > limit - a`) kullanarak girdi baytı, iç içe geçme derinliği, dal, bildirim ve katalog anahtarı sınırlarını katı biçimde uygular; bkz. [SECURITY.md](../../SECURITY.md).
- **Doğrulama Paketi:**

```sh
./scripts/gate.sh                      # Harness, mimari, sensör testleri, check, lint --dead, test, --release --guard, örnekler, 0 içe aktarmalı wasm32
blood test --fuzz 10s --tag fuzz       # 8 fuzz hedefinde kapsam güdümlü VM fuzzing
blood test --asan --skip-tag fuzz      # Yerel AddressSanitizer paketi
blood bench --samples 5                # İstatistiksel mikro kıyaslamalar (-O3)
```

---

<a id="roadmap"></a>
## Yol Haritası ve 1.0 Öncesi Durum

`blood-i18n`, **birinci sınıf resmi Blood `pkg/i18n` kalitesine** (`v1.0.0`) ulaşmak için aktif olarak geliştirilmektedir: önceden derlenmiş klonlamasız kataloglar, saf cebirsel etkiler (`service i18n.Localizer`), veri odaklı CLDR v48 ve tam MF2 uyumluluğu, Unicode sıralama (`Collator`), derleme zamanında tip güvenli kod üretimi (`i18n.gen`) ve ekosistem köprüleri (`i18n.http`, `i18n.time`, `i18n.ui`, `i18n.tui`).

> [!NOTE]
> Hem Blood (`0.0.x`) hem de `blood-i18n` (`0.x`) 1.0 öncesi aşamadadır ve hızla gelişmektedir. `v1.0.0` yolundaki sonraki ara sürümler kasıtlı ve geriye dönük uyumsuz API değişiklikleri içerebilir. Yaklaşan kilometre taşlarını ve tasarım hedeflerini [docs/ROADMAP.md](../ROADMAP.md) dosyasında takip edin.

---

<a id="license"></a>
## Katkı ve Lisans

Katkılarınızı bekliyoruz. Bir pull request açmadan önce lütfen [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md) ve [CHANGELOG.md](../../CHANGELOG.md) dosyalarını okuyun.

`blood-i18n` Blood projenize yardımcı oluyorsa depoya yıldız verebilir veya [GitHub Sponsors üzerinden geliştirme sürecini destekleyebilirsiniz](https://github.com/sponsors/FernandoX7).

[MIT Lisansı](../../LICENSE) ile lisanslanmıştır.
