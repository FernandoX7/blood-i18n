<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n प्रतीक चिह्न" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>नेटिव और 0-इम्पोर्ट WebAssembly के लिए शुद्ध Blood अंतर्राष्ट्रीयकरण और Unicode MessageFormat 2.0</b><br>
  <i>शून्य FFI · शून्य <code>std.Unsafe</code> · <code>caps: []</code> · सटीक 96-बिट Decimal · CLDR v48 · Unicode 18.0.0 NFC · MF2 WG 461/461 (100%) · 10.97 ns SIMD Collator</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.28-E11D48?style=flat" alt="Blood 0.0.28"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · शून्य FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 इम्पोर्ट"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT लाइसेंस"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL Blood स्कैन"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 और MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="सटीक 96-बिट Decimal"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/MF2%20WG-461%2F461%20(100%25)-0284C7?style=flat" alt="MF2 WG 461/461 (100%)"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="प्रोडक्शन · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#why-blood-i18n">blood-i18n क्यों</a> ·
  <a href="#quick-start">त्वरित शुरुआत</a> ·
  <a href="#features">क्षमताएँ</a> ·
  <a href="../GUIDE.md">गाइड</a> ·
  <a href="../ARCHITECTURE.md">आर्किटेक्चर</a> ·
  <a href="#examples">उदाहरण</a> ·
  <a href="#benchmarks">प्रदर्शन</a> ·
  <a href="../CONFORMANCE.md">अनुपालन</a> ·
  <a href="#used-in-production">प्रोडक्शन</a> ·
  <a href="#compatibility">संगतता</a> ·
  <a href="#roadmap">स्थिरता</a> ·
  <a href="#license">लाइसेंस</a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <a href="./README.es.md">Español</a> ·
  <a href="./README.zh-hans.md">简体中文</a> ·
  <b>हिन्दी</b> ·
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
  <a href="./README.id.md">Bahasa Indonesia</a>
</p>

<table width="100%">
  <tr>
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>शुद्ध Blood 0.0.28 · शून्य <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 WASM इम्पोर्ट</b><br><sub><code>73 KB</code> कोर (<code>73,188</code> B) · <code>333 KB</code> पूर्ण</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 बहुवचन · 166 मुद्राएँ · 48 इकाइयाँ</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub>Blood <code>0.0.28</code> के लिए आत्मनिर्भर और प्रोडक्शन-सत्यापित अंतर्राष्ट्रीयकरण वर्कस्पेस: शुद्ध <code>caps: []</code> कोर <code>pkg/i18n</code> (BCP 47, CLDR v48, सटीक <code>Decimal</code>, UCA/CLDR <code>Collator</code>, Unicode 18.0.0 NFC/BiDi/केसिंग/UAX #29, पूर्ण MF2, बीजगणितीय प्रभाव, XSS-सुरक्षित HTML, TMS इंटरऑप और टाइप-सुरक्षित <code>i18n.gen</code> कोडजनरेशन) तथा 4 पृथक सहयोगी पैकेज (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>)।</sub></p>

---

<a id="why-blood-i18n"></a>
## `blood-i18n` क्यों चुनें?

| विशिष्टता | सत्यापित इंजीनियरिंग प्रमाण |
|---|---|
| **शुद्ध Blood `caps: []` और 0-इम्पोर्ट WASM** | शून्य C++ ICU4C बाइंडिंग, शून्य FFI और शून्य `std.Unsafe`। LTO ट्री-शेकिंग के साथ न्यूनतम कोर केवल **`73,188` B** macOS / **`75,669` B** Ubuntu CI (`<= 90 KB`) और पूर्ण इंटरैक्टिव प्रोब **`333,313` B** macOS / **`342,277` B** Ubuntu CI (`<= 360 KB`) पर **`0` होस्ट इम्पोर्ट** के साथ संकलित होता है। |
| **सटीक 96-बिट `Decimal` अंकगणित** | प्रत्येक संख्या, प्रतिशत, मापन इकाई और ISO 4217 मुद्रा (सभी **166** सक्रिय मुद्राएँ, 0/2/3/4 दशमलव स्थान) बिना किसी IEEE-754 फ्लोटिंग-पॉइंट त्रुटि के सटीक `decimal.Decimal` और `std.i64.unsigned_abs` पर चलती है। |
| **Blood-नेटिव बीजगणितीय प्रभाव (Effects)** | व्यवसाय तर्क (`needs { i18n.Localizer }` और Blood `0.0.28` डिफ़ॉल्ट `service` पैरामीटर) को डेटा भंडारण (`DataProvider.Baked` / ज़ीरो-कॉपी `DataProvider.Blob`), कस्टम `:ns:func` (`service Mf2Functions`) और QA स्यूडोलोकलाइज़ेशन (`Localizer.Pseudo(.EnXa \| .ArXb)`) से बिना कैटलॉग क्लोनिंग के अलग रखें। |
| **कम्पाइल-टाइम टाइप सुरक्षा (`i18n.gen`)** | JSON, ARB, XXE-सुरक्षित XLIFF 2.0 और Gettext `.po` कैटलॉग को अचूक Blood फ़ंक्शंस में संकलित करें ताकि `blood check` अनुपस्थित कुंजियों/गलत प्रकारों को रोक दे और `blood lint --dead` अप्रयुक्त अनुवाद कुंजियों को चिह्नित करे। |
| **100.0% आधिकारिक Unicode अनुपालन** | आधिकारिक Unicode MF2 WG `LDML48.2` सूट पर **461/461 (100.0%, `0` अपवाद)**, `std.text`-आधारित Unicode 18.0.0 NFC पर **100.0%** (`blood test` में `1,452/1,452`, पूर्ण अपस्ट्रीम `20,171/20,171`, `900.3 ns`), CLDR v48 बहुवचन/मुद्रा, `SpecialCasing`, UAX #29 Word/Sentence Break और UCA 17.0.0 `CollationTest` (`434,107/434,107`) पर **100.0%**। |
| **15 ns से कम हॉट पाथ और शून्य-आवंटन राइटर** | **`10.97 ns`** SIMD ASCII `Collator`, **`12.65-14.44 ns`** 6-रूप/कार्डिनल बहुवचन, **`27.56 ns`** जर्मन `parse_decimal` और **`34.19-37.85 ns`** भारतीय संख्या, `DataProvider.Baked` व ISO 4217 मुद्रा (`-O3`), **`29`** `@budget(max_heap_allocs: 0)` गार्ड द्वारा सुरक्षित। |
| **तैयार GitHub Release `.bdat` पैक** | डिफ़ॉल्ट कॉम्पैक्ट कोर टेबल उपयोग करें या [GitHub Releases](https://github.com/FernandoX7/blood-i18n/releases) से SHA-256 सत्यापित `cldr48-core.bdat` (`3.9 MiB`) व `cldr48-full.bdat` (`5.9 MiB`, 459 संख्या लोकेल और 7,788 संभावित सबटैग) + `SHA256SUMS.txt` डाउनलोड कर `BlobProvider.from_bytes` से ज़ीरो-कॉपी लोड करें। |
| **प्रोडक्शन में सिद्ध विश्वसनीयता** | एकल शुद्ध Blood कोडबेस से **15 भाषाओं** और **180 स्थानीयकृत सर्वर-रेंडर रूट्स** में [**Tiny Blood**](https://tinyblood.com/) को संचालित करता है। |

---

<a id="quick-start"></a>
## 30-सेकंड त्वरित शुरुआत

`package.blood` में `blood-i18n` जोड़ें और `blood pkg lock` से निर्भरताएँ लॉक करें:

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

वैकल्पिक आधिकारिक सहयोगी पैकेज उसी वर्कस्पेस में `pkg/i18n_*` के अंतर्गत उपलब्ध हैं। `.Git` के माध्यम से `i18n.time`, `i18n.http`, `i18n.ui` या `i18n.tui` आयात करने वाले उपभोक्ता अपने रूट `grants:` में स्पष्ट `source: .Blood` के साथ संबंधित क्षमता और FFI अनुदान घोषित करते हैं (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), जबकि कोर `i18n` को शून्य `caps` और शून्य `grants` चाहिए:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_tui" }, caps: [.Env] }
```

एक बार `Catalog` संकलित करें और `Localizer.Catalog` के माध्यम से `service i18n.Localizer` प्रदान करें (या `Translator.from_compiled` से उधार लें) ताकि बिना क्लोनिंग और Blood `0.0.28` डिफ़ॉल्ट `service` पैरामीटर के साथ स्वचालित `<bdi>` अलगाव वाला MF2 रिच HTML, सटीक मुद्राएँ, बाइट इकाइयाँ और RTL जाँच प्राप्त हो:

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#)?
let compiled = cat.compile()?

provide { i18n.Localizer.Catalog(de, compiled) } {
    let cta = i18n.Localizer.html("hero.cta", [i18n.arg_i64("n", 3i64)])?     // html.Html: cta.as_str() == "Speichere <strong>3 Dateien</strong>"
    let price = i18n.Localizer.currency_minor(1999i64, .EUR)                   // डिफ़ॉल्ट CurrencyOptions {}
    let size = i18n.Localizer.bytes(2_500_000u64)
    let rtl = i18n.Localizer.is_rtl()                                          // de-DE के लिए false, ar-SA / he के लिए true
}
```

सभी 459 CLDR संख्या लोकेल और 7,788 संभावित सबटैग चाहिए? GitHub Releases से `cldr48-core.bdat` / `cldr48-full.bdat` + `SHA256SUMS.txt` डाउनलोड करें और `BlobProvider.from_bytes` से ज़ीरो-कॉपी लोड करें -- [docs/GUIDE.md](../GUIDE.md#pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning) देखें।

---

<a id="features"></a>
## प्रमुख क्षमताएँ

| क्षेत्र | क्षमताएँ | मॉड्यूल |
|---|---|---|
| **CLDR v48 डेटा और `DataProvider`** | ऑफ़लाइन SHA-256-पिन की गई CLDR `48.2.3` तालिकाएँ (कॉम्पैक्ट `BakedProvider` + GitHub Releases पर प्रकाशित ज़ीरो-कॉपी 16-खंड `BlobProvider.from_bytes` `.bdat` v1 पैक) और शुद्ध `service i18n.DataProvider` (`caps: []`)। | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL और BiDi** | इनलाइन `Copy` सबटैग (`Language`, `Script`, `Region`), कैनोनिकल `-u-` एक्सटेंशन (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), `NonEmptyVec` फ़ॉलबैक श्रृंखला, CLDR संभावित सबटैग और उपनाम, 37-लिपि RTL, शून्य-आवंटन Unicode 18.0.0 `TextDirection.detect`। | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP और POSIX वार्ता** | परिबद्ध RFC 9110 `Accept-Language` पार्सर (सटीक सहस्रांश `q`, `;q=0` बहिष्करण), RFC 4647 Lookup और Filtering, `LC_ALL` / `LC_MESSAGES` / `LANG` पहचान। | `locale/negotiate.blood`, `i18n.blood` |
| **6-रूप CLDR बहुवचन और सीमाएँ** | `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`) पर `Zero`, `One`, `Two`, `Few`, `Many`, `Other` के लिए सटीक कार्डिनल (224 भाषाएँ), ऑर्डिनल (108 भाषाएँ) और बहुवचन-सीमा (91 भाषाएँ) नियम। | `plural.blood`, `plural_operands.blood` |
| **पूर्ण MF2, संकलित IR और `<bdi>` HTML** | LDML भाग 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, कस्टम `:ns:func` (`FunctionRegistry` और `service Mf2Functions`), `@attr`, नैदानिक `FormatResult`, स्वचालित `FSI`..`PDI` और `<bdi>` अलगाव, प्री-कम्पाइल्ड `CompiledMessage`, XSS-सुरक्षित `html.Html` (17 अनुमत टैग)। | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **सटीक संख्याएँ, 166 मुद्राएँ और सीमाएँ** | 96-बिट `decimal.Decimal` फ़ॉर्मेटिंग (पश्चिमी `3,3` और भारतीय `3,2` समूहन), 5 अंक प्रणालियाँ (`latn`, `arab`, `arabext`, `deva`, `beng`), शून्य-आवंटन `*_into` और `parse_decimal`, सभी 166 सक्रिय ISO 4217 मुद्राएँ + 255 क्षेत्र डिफ़ॉल्ट, `Standard`/`Accounting` शैलियाँ, स्थानीयकृत सीमाएँ और `format_*_to_parts` (`NumberPart`)। | `number/number*.blood`, `number/compact.blood`, `number/currency.blood`, `number/measure_range.blood`, `locale/locale_data.blood` |
| **इकाइयाँ, अवधि, तिथियाँ और नाम** | 8-डोमेन CLDR `MeasureUnit` (48 इकाइयाँ + संयुक्त `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), SI/IEC बाइट्स, `CalendarForm` के साथ `std.time` तिथियाँ, CLDR `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm` आदि), तिथि/समय सीमाएँ, `DatePart`/`ListPart`, `RelativeStyle.Auto`, CLDR सूचियाँ, `Intl.DisplayNames`। | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **कोलेशन, NFC, केस मैपिंग और विभाजन** | शुद्ध Blood UCA 17.0.0 / CLDR 48.2 `Collator` (4 स्तर, भाषा अनुकूलन, संख्यात्मक क्रम, `sort_key_into`, `contains`, `std.simd.u8x16` ASCII फास्ट पाथ), `std.text`-आधारित Unicode 18.0.0 NFC (`is_nfc`/`normalize_nfc`/`normalize_nfc_into`, शून्य-आवंटन ASCII/`< U+0300` फास्ट पाथ, `900.3 ns`, 100% `NormalizationTest.txt`), लोकेल-सचेत `to_upper`/`to_lower`/`to_title` (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), और ज़ीरो-कॉपी UAX #29 `WordSegmenter` (`is_word_like`) + CLDR-दमित `SentenceSegmenter`। | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS और Audit v2** | डिफ़ॉल्ट पैरामीटर सहित शुद्ध `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + `capacity_bytes` बजट, `CompiledCatalog`, ज़ीरो-क्लोन `Translator`, ARB / XXE-सुरक्षित XLIFF 2.0 / Gettext `.po` लोडर-एक्सपोर्टर (`KeyMetadata`, `PlaceholderType`) और `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON और SARIF `2.1.0`)। | `catalog/localizer*.blood`, `catalog/pseudo.blood`, `catalog/catalog*.blood`, `catalog/compiled_catalog.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **कम्पाइल-टाइम `i18n.gen` कोडजन** | शुद्ध Blood (`caps: []`) टाइप-सुरक्षित संदेश कोड जनरेटर (`generate_from_catalog`, `generate_from_sources`) जो `lexicon: true` के अनुकूल अचूक फ़ंक्शंस बनाता है और `blood lint --dead` से अप्रयुक्त कुंजियाँ पकड़ता है। | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### सहयोगी पैकेज (`pkg/i18n_*`)

| पैकेज | पथ और `caps` | क्षमताएँ |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, DST गैप/फ़ोल्ड के लिए `Disambiguation` के साथ `from_civil`), `load_zone` / `load_zone_from_dir` TZif लोडिंग, स्थानीयकृत समय क्षेत्र नाम (`ZoneNameStyle`), और MF2 `:time:zoned` (`layer ZonedFunctions`)। |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (`//` और `/\` ओपन-रीडायरेक्ट सुरक्षा के साथ URL उपसर्ग, कुकी, `Accept-Language`), `Content-Language` और `Vary` हेडर विलय, `HreflangLink` टैग, `with_request_translator` / `with_static_translator` / `handle_localized` तथा `layer LocalizedHeadersApp`। |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, शून्य C/FFI) | `MessagePart` से `ui.tokens.RichDoc` (`RichStylePalette`), `ui.View` RTL लेआउट मिररिंग (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), सुरक्षित स्थानीयकृत `ui.Alert` (`localized_alert`, `localizer_alert`), `safe_link_href` और `render_parts_interactive`। |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | सुरक्षित ANSI SGR + OSC 8 रेंडरिंग (`parts_to_ansi`), `std.text.escape_term_hazards` सफ़ाई (`sanitize_terminal_text`), कठोर `sanitize_link_url` और `tui.View` RTL सहायक (`RichTheme`, `rtl_box`, `render_parts`)। |

---

<a id="examples"></a>
## चलाने योग्य उदाहरण

प्रत्येक उदाहरण स्वतंत्र Blood `0.0.28` कोड है जिसे `./scripts/verify-examples.sh` द्वारा पृथक वर्कस्पेस में सत्यापित किया जाता है:

```sh
./scripts/verify-examples.sh
```

| उदाहरण | क्या दर्शाता है |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | स्कोप्ड `Translator`, JSON कैटलॉग लोडिंग, स्थानीयकृत संदेश, `.EUR` छोटी इकाइयाँ, बाइट आकार और RTL जाँच। |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`। |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + बहु-चयनकर्ता `.match`, `{#bold}` / `{#link}` `MessagePart` स्पैन और `javascript:` XSS URL सफ़ाई। |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | भारतीय `3,2` समूहन, `parse_decimal` (`de-DE`), `.Accounting` `USD`, सापेक्ष `yesterday`, तिथि और `DisplayNames`। |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | नेस्टेड `Catalog.from_json` + `CatalogAudit` जो पोलिश `MissingPluralBranch` बनाम स्वच्छ 4-रूप कैटलॉग पकड़ता है। |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `Localizer.Catalog`, Blood `0.0.28` `service` डिफ़ॉल्ट पैरामीटर, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` और `Localizer.Keys` के साथ `service i18n.Localizer`। |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, `FunctionRegistry` से कस्टम `:acme:badge` और स्वचालित `<bdi>` अलगाव। |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit` (`Per` और बहुवचन), `DurationFormat`, मुद्रा/तिथि सीमाएँ, `DateSkeleton`, `Collator` (`sv`, संख्यात्मक, `contains`), `tr`/`el`/`nl`/`de` केसिंग, `WordSegmenter` और `SentenceSegmenter`। |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | `i18n.http` अनुरोध वार्ता (URL उपसर्ग + कुकी + `Accept-Language`), `Content-Language` / `Vary`, `hreflang` HTML टैग और `http.Router` में प्रति-अनुरोध `Localizer`। |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `i18n.time` `ZonedDateTime`, `MemFs` के माध्यम से TZif लोडिंग, DST गैप समाधान, स्थानीयकृत क्षेत्र नाम, प्रमुख शहर और MF2 `:time:zoned`। |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | एंड-टू-एंड `i18n.gen` कम्पाइल-टाइम कोडजन + ARB / XLIFF 2.0 / Gettext `.po` TMS वर्कफ़्लो और `strict_audit_options`। |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + `ui.View` RTL मिररिंग + सुरक्षित स्थानीयकृत `ui.Alert` + इंटरैक्टिव लिंक) और `i18n.tui` (सुरक्षित ANSI SGR/OSC 8 + `tui.TestApp` + टर्मिनल खतरा सफ़ाई)। |

---

<a id="benchmarks"></a>
## मापा गया प्रदर्शन

Apple Silicon पर मापा गया (`blood bench --samples 10`, `v1.3.0`, Blood `0.0.28`, `-O3`, पीक RSS `2.5-3.1 MiB`):

| बेंचमार्क | कार्यभार | माध्यिका (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` SIMD `u8x16` ASCII फास्ट पाथ (0 आवंटन) | `10.97` | `11.46` |
| `i18n.bench_plural_arabic_slovenian` | 6-रूप अरबी + स्लोवेनियाई + लिथुआनियाई बहुवचन (0 आवंटन) | `12.65` | `16.67` |
| `i18n.bench_plural_cardinal` | पोलिश + रूसी + फ़्रेंच कार्डिनल बहुवचन (0 आवंटन) | `14.44` | `16.49` |
| `i18n.bench_parse_decimal_de` | `de-DE` में `"1.234.567,89"` पर `parse_decimal` (0 आवंटन) | `27.56` | `30.61` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (0 आवंटन) | `31.63` | `35.44` |
| `i18n.bench_format_number_indian` | `format_decimal_into` भारतीय `3,2` समूहन (0 आवंटन) | `34.19` | `34.43` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` बहुवचन + सीमा + मुद्रा + माह | `34.61` | `36.53` |
| `i18n.bench_parse_decimal_arab` | पूर्वी अरबी (`ar-SA`) अंक सामान्यीकरण + `parse_decimal` | `36.58` | `39.45` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (0 आवंटन) | `37.85` | `40.47` |
| `i18n.bench_compiled_message_plural_html` | प्री-कम्पाइल्ड ICU1 बहुवचन + XSS-सुरक्षित HTML `*_into` (0 आवंटन) | `80.97` | `82.94` |
| `i18n.bench_translator_from_compiled` | ज़ीरो-क्लोन `Translator.from_compiled` + `html_into` | `84.84` | `87.23` |
| `i18n.bench_locale_parse` | 3 BCP 47 लोकेल टैग कैनोनिकलाइज़ेशन (`Copy` सबटैग) | `111.5` | `112.9` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog` फ़ॉलबैक (`es-MX` -> `es`) + `html_into` | `121.1` | `123.0` |
| `i18n.bench_format_duration_into` | `format_duration_into` `Short` + `Digital` शैलियाँ (0 आवंटन) | `128.0` | `128.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMdjm` + `yMMMM`) | `137.0` | `141.2` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `143.6` | `149.7` |
| `i18n.bench_compiled_mf2_datetime_bidi` | प्री-कम्पाइल्ड MF2 `:datetime` + स्वचालित `<bdi>` `html_into` | `152.1` | `157.2` |
| `i18n.bench_format_measure_into` | `format_measure_into` सरल + संयुक्त `Per` इकाइयाँ (0 आवंटन) | `156.4` | `166.2` |
| `i18n.bench_compiled_mf2_match_markup` | प्री-कम्पाइल्ड MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `164.8` | `167.3` |
| `i18n.bench_format_ranges_into` | स्थानीयकृत मुद्रा + तिथि + इकाई `*_range_into` (0 आवंटन) | `206.8` | `210.7` |
| `i18n.bench_case_map_locale_into` | लोकेल-सचेत `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `280.5` | `283.0` |
| `i18n.bench_format_message_plural_html` | व्याख्यायित ICU1 बहुवचन + XSS-सुरक्षित `html.Html` | `330.7` | `332.9` |
| `i18n.bench_negotiate_lookup` | 15 लोकेल में 5-प्रविष्टि `Accept-Language` मिलान | `366.1` | `375.3` |
| `i18n.bench_catalog_from_json` | नेस्टेड JSON कैटलॉग पार्स और `SecureMap` फ़्लैटन | `748.3` | `756.4` |
| `i18n.bench_normalize_nfc_into` | Unicode 18.0.0 `normalize_nfc_into` (`std.text` UAX #15, 0 आवंटन) | `900.3` | `940.1` |
| `i18n.bench_catalog_from_arb` | ARB कैटलॉग पार्स + `@key` मेटाडेटा निष्कर्षण | `943.7` | `952.1` |
| `i18n.bench_mf2_match_markup` | व्याख्यायित MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,194.9` | `1,222.5` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + टेलरिंग, 0 आवंटन) | `1,404.6` | `1,434.2` |
| `i18n.bench_segmenter_word_sentence` | ज़ीरो-कॉपी UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,456.2` | `1,677.2` |
| `i18n.bench_catalog_from_xliff_po` | XLIFF 2.0 + Gettext `.po` कैटलॉग पार्स | `1,486.5` | `1,508.0` |
| `i18n.bench_i18n_gen_codegen` | एंड-टू-एंड `i18n.gen` ARB/XLIFF/PO विश्लेषण और कोड उत्सर्जन | `12,835` | `13,727` |

---

<a id="used-in-production"></a>
## प्रोडक्शन में उपयोग

[**Tiny Blood**](https://tinyblood.com/) प्रोडक्शन में `blood-i18n` का उपयोग करके एक गोपनीयता-केंद्रित, ज़ीरो-स्टोरेज इमेज कम्प्रेशन स्टूडियो और CLI को **15 भाषाओं** तथा **180 स्थानीयकृत सर्वर-रेंडर HTML रूट्स** पर संचालित करता है, जिसमें HTTP `Accept-Language` वार्ता, स्थानीयकृत API त्रुटियाँ, क्लाइंट शब्दकोश, CLDR बहुवचन और बाइट/संख्या/मुद्रा फ़ॉर्मेटिंग एक ही शुद्ध Blood कोडबेस से चलती हैं।

---

<a id="compatibility"></a>
## संगतता और सत्यापन

- **टूलचेन और लक्ष्य:** Blood `0.0.28` के लिए निर्मित; नेटिव macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), Blood VM और यांत्रिक रूप से सत्यापित 0-इम्पोर्ट `wasm32-unknown-unknown` पर परीक्षित (न्यूनतम कोर `73,188` B macOS / `75,669` B Ubuntu CI बनाम `90,000` B बजट; पूर्ण प्रोब `333,313` B macOS / `342,277` B Ubuntu CI बनाम `360,000` B बजट `./scripts/verify-wasm.sh` द्वारा)।
- **मानक अनुपालन:** आधिकारिक Unicode MessageFormat 2.0 WG (`LDML48.2`, **461/461** = **100.0%**, `0` अपवाद), Unicode 18.0.0 `NormalizationTest.txt` NFC (`blood test` में **1,452/1,452**, पूर्ण अपस्ट्रीम `20,171/20,171`), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** कार्डिनल, **1,174/1,174** ऑर्डिनल, **441/441** बहुवचन सीमाएँ, **166/166** ISO 4217 मुद्राएँ, **37/37** कोर संख्या प्रतीक, **452/452** कोर `likelySubtags`), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) और CLDR 48.2 / UCA 17.0.0 `CollationTest` (`blood test` में `3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted, पूर्ण अपस्ट्रीम `434,107/434,107`) पर ऑफ़लाइन सत्यापित; [docs/CONFORMANCE.md](../CONFORMANCE.md) देखें।
- **सुरक्षा और DoS सीमाएँ:** ओवरफ़्लो-सुरक्षित अंकगणित (`a > limit || b > limit - a`) के साथ इनपुट बाइट, नेस्टिंग गहराई, शाखाओं, घोषणाओं, कैटलॉग कुंजियों, TMS/codegen, `MAX_DATA_BLOB_BYTES` और `std.SecureMap` `capacity_bytes` सीमाएँ लागू करता है, साथ ही XXE-सुरक्षित XLIFF 2.0 पार्सिंग और कठोर सहयोगी सुरक्षा नियंत्रण (`ui.Window.show_alert`-सुरक्षित `localized_alert`/`localizer_alert` सहित) प्रदान करता है; **35/35** 10s VM फ़ज़रों (`837,930` केस, `0` ट्रैप), `229/229` dev परीक्षणों, `194/194` `--release --guard` / `--asan` / `--ubsan`, `29` `@budget(max_heap_allocs: 0)` गार्ड, `752/752` `pub` आइटम + `708/708` फ़ील्ड/वेरिएंट/ऑप्स (`scripts/arch_docs.py`) और `35/35` सेंसर परीक्षणों पर सत्यापित; [SECURITY.md](../../SECURITY.md) देखें।
- **दस्तावेज़ीकरण और सत्यापन सूट:** [docs/GUIDE.md](../GUIDE.md) और [docs/ARCHITECTURE.md](../ARCHITECTURE.md) पढ़ें, या स्थानीय रूप से चलाएँ:

```sh
./scripts/gate.sh                      # 8-चरण गेट: हार्नेस, आर्किटेक्चर, सेंसर, cldrgen+conformancegen --check, check, lint --dead + lexicon, arch_docs, test, guard, 12 उदाहरण + core/full/subset BDAT E2E, codegen, दोहरा 0-इम्पोर्ट wasm32
blood test --fuzz 10s --tag fuzz       # 35 लक्ष्यों पर कवरेज-निर्देशित VM फ़ज़िंग
blood test --asan --skip-tag fuzz      # नेटिव AddressSanitizer सूट (194/194)
blood test --ubsan --skip-tag fuzz     # नेटिव UndefinedBehaviorSanitizer सूट (194/194)
blood bench --samples 10               # सांख्यिकीय माइक्रोबेंचमार्क (-O3, 31 बेंचमार्क)
```

---

<a id="roadmap"></a>
## स्थिरता और रोडमैप (`v1.3.1`)

`blood-i18n` `v1.3.1` पूर्ण **Blood `0.0.28`** समर्थन (`v1.0.0`--`v1.3.0` के साथ 100% SemVer पश्च-संगत) के ऊपर `scripts/markdown_links.py` में कठोर URL-होस्ट सत्यापन (`35/35` सेंसर परीक्षण, CodeQL CWE-20 का समाधान) जोड़ता है: `Localizer`, `localizer_*`, `Translator` व `DataProvider` पर `service` डिफ़ॉल्ट पैरामीटर, `i18n.ui` में शुद्ध `caps: []` सुरक्षित स्थानीयकृत `ui.Alert` बिल्डर, और `std.text` पर पूर्ण Unicode 18.0.0 UAX #15 एकीकरण (`30,069` B डुप्लिकेट टेबल समाप्त, `normalize_nfc_into` **3.34x** तेज़ `900.3 ns`, 0-इम्पोर्ट WASM **`73,188` B** macOS / **`75,669` B** Linux न्यूनतम कोर व **`333,313` B** macOS / **`342,277` B** Linux पूर्ण [`17,723` B Linux हेडरूम]), साथ ही **461/461 (100.0%, `0` अपवाद)** MF2 WG, स्वचालित निर्धारक `.bdat` + `SHA256SUMS.txt` GitHub Releases, `752/752` `pub` आइटम + `708/708` फ़ील्ड/वेरिएंट/ऑप्स (`scripts/arch_docs.py`), `0` `lexicon: true` व `--dead` चेतावनियाँ, `35/35` फ़ज़र और 4 सुरक्षित सहयोगी पैकेज (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) `pkg/i18n` को `caps: []` रखते हुए।

> [!NOTE]
> **SemVer `1.0.0` स्थिरता प्रतिबद्धता:** `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` और `i18n.tui` की सार्वजनिक API सभी `1.x` रिलीज़ में [Semantic Versioning](https://semver.org/) का पालन करती हैं, जबकि टूलचेन पिन अपस्ट्रीम Blood `0.0.x` रिलीज़ को ट्रैक करते हैं। `1.0` के बाद की दिशा के लिए [docs/ROADMAP.md](../ROADMAP.md) देखें।

---

<a id="license"></a>
## योगदान और लाइसेंस

योगदान का स्वागत है। पुल रिक्वेस्ट खोलने से पहले [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) और [CHANGELOG.md](../../CHANGELOG.md) पढ़ें।

यदि `blood-i18n` आपके Blood प्रोजेक्ट में सहायक है, तो रिपॉज़िटरी को स्टार दें या [GitHub Sponsors](https://github.com/sponsors/FernandoX7) पर विकास को प्रायोजित करें।

[MIT लाइसेंस](../../LICENSE) के अंतर्गत लाइसेंस प्राप्त।
