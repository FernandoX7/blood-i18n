<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n प्रतीक चिह्न" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>नेटिव और WebAssembly के लिए शुद्ध Blood अंतर्राष्ट्रीयकरण और Unicode MessageFormat 2.0</b><br>
  <i>शून्य FFI · शून्य <code>std.Unsafe</code> · <code>caps: []</code> · सटीक 96-बिट Decimal · CLDR v48 · MF2 WG 450/450 · बहुवचन 10.9 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · शून्य FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 इम्पोर्ट"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT लाइसेंस"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL Blood स्कैन"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 और MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="सटीक 96-बिट Decimal"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Conformance-Verified-0284C7?style=flat" alt="अनुरूपता सत्यापित"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="प्रोडक्शन · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">त्वरित शुरुआत</a> ·
  <a href="#features">मुख्य विशेषताएं</a> ·
  <a href="#examples">उदाहरण</a> ·
  <a href="#benchmarks">बेंचमार्क</a> ·
  <a href="../CONFORMANCE.md">अनुरूपता</a> ·
  <a href="#used-in-production">प्रोडक्शन उपयोग</a> ·
  <a href="#compatibility">संगतता</a> ·
  <a href="#roadmap">रोडमैप</a> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>शुद्ध Blood 0.0.26 · शून्य <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 WASM इम्पोर्ट</b><br><sub><code>350,122</code> B / <code>360,000</code> B बजट</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 कार्डिनल · 108 ऑर्डिनल · 166 मुद्राएं</sub></td>
    <td align="center" width="25%"><b>MF2 WG · 450/450</b><br><sub>LDML भाग 9 · स्वतः BiDi &lt;bdi&gt;</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>) Blood <code>0.0.26</code> के लिए एक आत्मनिर्भर अंतर्राष्ट्रीयकरण लाइब्रेरी है। यह एक सीमित और HashDoS-सुरक्षित <code>caps: []</code> पैकेज के भीतर इनलाइन <code>Copy</code> BCP 47 लोकेल, Unicode 18.0.0 BiDi पहचान और अलगाव, SHA-256-पिन किए गए ऑफ़लाइन CLDR v48 डेटा के साथ प्लग करने योग्य <code>service i18n.DataProvider</code>, पूर्ण Unicode MessageFormat 2.0 (LDML भाग 9) व कस्टम <code>service i18n.Mf2Functions</code>, पूर्व-संकलित <code>CompiledCatalog</code>, शुद्ध बीजगणितीय प्रभाव <code>service i18n.Localizer</code>, स्यूडोलोकलाइज़ेशन और XSS-सुरक्षित HTML रेंडरिंग को एक साथ लाती है।</sub></p>

---

<a id="quick-start"></a>
## 30 सेकंड में त्वरित शुरुआत

`package.blood` में `blood-i18n` जोड़ें और `blood pkg lock` से निर्भरताएं लॉक करें:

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

`Catalog` को एक बार संकलित करें और `Localizer.Catalog` के साथ `service i18n.Localizer` को दायरे में जोड़ें (या `Translator.from_compiled` से उधार लें) ताकि बिना किसी क्लोनिंग के स्वतः `<bdi>` अलगाव वाले MF2 रिच HTML, सटीक मुद्राएं, बाइट इकाइयां और RTL जांच फ़ॉर्मैट की जा सकें:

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
    let rtl = i18n.Localizer.is_rtl()                                          // de-DE के लिए false, ar-SA / he के लिए true
}
```

---

<a id="features"></a>
## यह क्या करता है

| क्षेत्र | क्षमताएं | मॉड्यूल |
|---|---|---|
| **CLDR v48 डेटा और `DataProvider`** | ऑफ़लाइन SHA-256-पिन की गई CLDR `48.2.3` तालिकाएं (`BakedProvider` कॉम्पैक्ट कोर + ज़ीरो-कॉपी `.bdat` v1 `BlobProvider.from_bytes`) और शुद्ध `service i18n.DataProvider` (`caps: []`)। | `data/provider.blood`, `data/blob.blood`, `data/cldr_*.blood` |
| **BCP 47, RTL और BiDi** | इनलाइन `Copy` सबटैग (`Language`, `Script`, `Region`), मानक `-u-` एक्सटेंशन (`ca`, `co`, `hc`, `ms`, `nu`), `NonEmptyVec` फ़ॉलबैक श्रृंखला, CLDR संभावित सबटैग और उपनाम, 37-लिपि RTL, शून्य-आवंटन Unicode 18.0.0 `TextDirection.detect`। | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP और POSIX नेगोशिएशन** | सीमित RFC 9110 `Accept-Language` पार्सर (सटीक हजारवें भाग में `q`, `;q=0` बहिष्करण), RFC 4647 लुकअप और फ़िल्टरिंग, `LC_ALL` / `LC_MESSAGES` / `LANG` पहचान। | `locale/negotiate.blood`, `i18n.blood` |
| **6-रूप CLDR बहुवचन और श्रेणियां** | `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`) पर 224 कार्डिनल, 108 ऑर्डिनल और 91 बहुवचन-श्रेणी भाषाओं के लिए `Zero`, `One`, `Two`, `Few`, `Many`, `Other` नियम। | `plural.blood`, `plural_operands.blood` |
| **पूर्ण MF2, संकलित IR और `<bdi>` HTML** | LDML भाग 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, कस्टम `:ns:func` (`FunctionRegistry` व `service Mf2Functions`), `@attr`, नैदानिक `FormatResult`, स्वतः `FSI`..`PDI` और `<bdi>` अलगाव, पूर्व-संकलित `CompiledMessage`, XSS-सुरक्षित `html.Html` (17 अनुमत टैग)। | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **सटीक संख्याएं और 166 मुद्राएं** | 96-बिट `decimal.Decimal` फ़ॉर्मैटिंग (पश्चिमी `3,3` और भारतीय `3,2` समूहन), 5 अंक प्रणालियां (`latn`, `arab`, `arabext`, `deva`, `beng`), शून्य-आवंटन `*_into` और `parse_decimal`, सभी 166 सक्रिय ISO 4217 मुद्राएं + 255 क्षेत्रीय डिफ़ॉल्ट, `Standard` और `Accounting` शैलियां। | `number/number.blood`, `number/number_parse.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **इकाइयां, तिथियां, सूचियां और नाम** | SI/IEC बाइट्स, `MP`, `px`, `ms`, `dB`, `CalendarForm` (`Format` बनाम `Standalone`) के साथ `std.time` तिथियां/तिमाही/युग/दिन-अवधि, `RelativeStyle.Auto`, CLDR सूचियां, `Intl.DisplayNames` (`language`, `script`, `region`, `currency`)। | `units.blood`, `datetime/datetime*.blood`, `datetime/relative_time.blood`, `list.blood`, `display_names.blood` |
| **`Localizer`, `Catalog` और Audit v2** | शुद्ध `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + `capacity_bytes` बजट, `CompiledCatalog`, ज़ीरो-क्लोन `Translator`, और `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, JSON और SARIF `2.1.0`)। | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |

---

<a id="examples"></a>
## चलाने योग्य उदाहरण

हर उदाहरण स्वतंत्र Blood `0.0.26` कोड है जिसे `./scripts/verify-examples.sh` द्वारा एक अलग कार्यक्षेत्र में सत्यापित किया जाता है:

```sh
./scripts/verify-examples.sh
```

| उदाहरण | क्या प्रदर्शित करता है |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | स्कोप्ड `Translator`, JSON कैटलॉग लोडिंग, स्थानीयकृत संदेश, `.EUR` छोटी इकाइयां, बाइट आकार, RTL जांच। |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`। |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + बहु-चयनकर्ता `.match`, `{#bold}` / `{#link}` `MessagePart` स्पैन, XSS `javascript:` URL सफ़ाई। |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | भारतीय `3,2` समूहन, `parse_decimal` (`de-DE`), `.Accounting` `USD`, सापेक्ष `yesterday`, सिविल तिथि, `DisplayNames`। |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | नेस्टेड `Catalog.from_json` + `CatalogAudit` जो पोलिश `MissingPluralBranch` बनाम स्वच्छ 4-रूप कैटलॉग की जांच करता है। |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `Localizer.Catalog`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)`, और `Localizer.Keys` के साथ `service i18n.Localizer`। |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, `FunctionRegistry` के माध्यम से कस्टम `:acme:badge`, और स्वतः `<bdi>` अलगाव। |

---

<a id="benchmarks"></a>
## मापा गया प्रदर्शन

Apple Silicon पर मापा गया (`blood bench --samples 5`, Blood `0.0.26`, `-O3`):

| बेंचमार्क | कार्यभार | माध्यिका (ns/iter) | p95 (ns/iter) | अधिकतम RSS |
|---|---|---:|---:|---:|
| `i18n.bench_plural_cardinal` | पोलिश + रूसी + फ्रेंच कार्डिनल बहुवचन (0 आवंटन) | `10.85` | `11.30` | `2.4 MiB` |
| `i18n.bench_plural_arabic_slovenian` | 6-रूप अरबी + स्लोवेनियाई + लिथुआनियाई बहुवचन (0 आवंटन) | `11.26` | `11.69` | `2.4 MiB` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` बहुवचन + श्रेणी + मुद्रा + माह | `20.35` | `20.53` | `2.5 MiB` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (0 आवंटन) | `27.17` | `28.98` | `2.3 MiB` |
| `i18n.bench_format_number_indian` | `format_decimal_into` भारतीय `3,2` समूहन (0 आवंटन) | `31.82` | `33.09` | `2.5 MiB` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (0 आवंटन) | `36.98` | `37.39` | `2.5 MiB` |
| `i18n.bench_parse_decimal_de` | `de-DE` में `"1.234.567,89"` पर `parse_decimal` (0 आवंटन) | `38.01` | `39.19` | `2.5 MiB` |
| `i18n.bench_parse_decimal_arab` | पूर्वी अरबी (`ar-SA`) अंक मानकीकरण + `parse_decimal` | `43.25` | `43.32` | `2.5 MiB` |
| `i18n.bench_compiled_message_plural_html` | पूर्व-संकलित ICU1 बहुवचन + XSS-सुरक्षित HTML `*_into` (0 आवंटन) | `66.38` | `72.60` | `2.6 MiB` |
| `i18n.bench_locale_parse` | 3 BCP 47 लोकेल टैग का मानकीकरण (`Copy` सबटैग) | `71.59` | `72.98` | `2.4 MiB` |
| `i18n.bench_translator_from_compiled` | ज़ीरो-क्लोन `Translator.from_compiled` + `html_into` | `92.29` | `93.00` | `2.7 MiB` |
| `i18n.bench_compiled_mf2_datetime_bidi` | पूर्व-संकलित MF2 `:datetime` + स्वतः `<bdi>` `html_into` | `141.1` | `142.7` | `2.7 MiB` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `145.3` | `147.0` | `2.7 MiB` |
| `i18n.bench_compiled_mf2_match_markup` | पूर्व-संकलित MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `146.6` | `150.3` | `2.7 MiB` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog` फ़ॉलबैक (`es-MX` से `es`) + `html_into` | `147.3` | `148.6` | `2.7 MiB` |
| `i18n.bench_negotiate_lookup` | 15 लोकेल में 5-प्रविष्टि `Accept-Language` | `285.0` | `298.3` | `2.5 MiB` |
| `i18n.bench_format_message_plural_html` | इंटरप्रेटेड ICU1 बहुवचन + XSS-सुरक्षित `html.Html` | `309.7` | `315.7` | `2.6 MiB` |
| `i18n.bench_catalog_from_json` | नेस्टेड JSON पार्स और `SecureMap` फ़्लैटन | `424.6` | `429.2` | `2.5 MiB` |
| `i18n.bench_mf2_match_markup` | इंटरप्रेटेड MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,156.3` | `1,228.0` | `2.8 MiB` |

---

<a id="used-in-production"></a>
## प्रोडक्शन में उपयोग

[**Tiny Blood**](https://tinyblood.com/) प्रोडक्शन में **15 भाषाओं** और **180 स्थानीयकृत सर्वर-रेंडर्ड HTML रूट्स** पर एक शून्य-संग्रहण, गोपनीयता-प्रथम इमेज कम्प्रेशन स्टूडियो और CLI को चलाने के लिए `blood-i18n` का उपयोग करता है, जो एक ही शुद्ध-Blood कोडबेस से HTTP `Accept-Language` नेगोशिएशन, स्थानीयकृत API त्रुटि प्रतिक्रियाएं, क्लाइंट शब्दकोश, CLDR बहुवचन और बाइट/संख्या/मुद्रा फ़ॉर्मैटिंग को संभालता है।

---

<a id="compatibility"></a>
## संगतता और सत्यापन

- **टूलचेन और लक्ष्य:** Blood `0.0.26` के लिए निर्मित; नेटिव macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), Blood VM, और यांत्रिक रूप से सत्यापित 0-इम्पोर्ट `wasm32-unknown-unknown` (`350,122` B / `360,000` B बजट, `./scripts/verify-wasm.sh` द्वारा) पर प्रमाणित।
- **मानक अनुरूपता:** आधिकारिक Unicode MF2 WG सुइट (`LDML48.2`, **450/450** गैर-NFC परीक्षण उत्तीर्ण; 11 NFC मामले प्रलेखित) और Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** कार्डिनल, **1,174/1,174** ऑर्डिनल, **441/441** बहुवचन श्रेणियां, **166/166** ISO 4217 मुद्राएं, **37/37** कोर संख्या प्रतीक, **452/452** कोर `likelySubtags`) के विरुद्ध ऑफ़लाइन सत्यापित; [docs/CONFORMANCE.md](../CONFORMANCE.md) देखें।
- **सुरक्षा और DoS सीमाएं:** ओवरफ़्लो-सुरक्षित अंकगणित (`a > limit || b > limit - a`) का उपयोग करके इनपुट बाइट, नेस्टिंग गहराई, शाखाओं, घोषणाओं, कैटलॉग कुंजियों, `MAX_DATA_BLOB_BYTES`, और `std.SecureMap` `capacity_bytes` पर सख्त सीमाएं लागू करता है; [SECURITY.md](../../SECURITY.md) देखें।
- **सत्यापन सुइट:**

```sh
./scripts/gate.sh                      # हार्नेस, आर्किटेक्चर, सेंसर, cldrgen+conformancegen --check, check, lint --dead + lexicon, test, guard, 7 उदाहरण, 0-इम्पोर्ट wasm32
blood test --fuzz 10s --tag fuzz       # 16 फ़ज़ लक्ष्यों पर कवरेज-निर्देशित VM फ़ज़िंग
blood test --asan --skip-tag fuzz      # नेटिव AddressSanitizer सुइट
blood bench --samples 5                # सांख्यिकीय माइक्रोबेंचमार्क (-O3)
```

---

<a id="roadmap"></a>
## रोडमैप और 1.0-पूर्व स्थिति

`blood-i18n` को **आधिकारिक Blood `pkg/i18n` स्तर की प्रथम श्रेणी गुणवत्ता** (`v1.0.0`) के लिए सक्रिय रूप से विकसित किया जा रहा है: `v0.4.0` की ऑफ़लाइन CLDR v48 पाइपलाइन, प्लग करने योग्य `service i18n.DataProvider`, पूर्ण Unicode MF2 अनुरूपता और स्वतः BiDi अलगाव की नींव पर आगे सार्वभौमिक CLDR `MeasureUnit` और श्रेणी फ़ॉर्मैटिंग, Unicode UCA कोलेशन, `i18n.gen` कंपाइल-टाइम टाइप-सेफ़ कोडजेन, और इकोसिस्टम ब्रिज (`i18n.http`, `i18n.time`, `i18n.ui`, `i18n.tui`) जोड़े जाएंगे।

> [!NOTE]
> Blood (`0.0.x`) और `blood-i18n` (`0.x`) दोनों 1.0 से पहले के चरण में हैं और तेज़ी से विकसित हो रहे हैं। `v1.0.0` की ओर बढ़ते हुए आगामी माइनर रिलीज़ में जानबूझकर किए गए ब्रेकिंग API बदलाव शामिल हो सकते हैं। आगामी मील के पत्थर और डिज़ाइन लक्ष्य [docs/ROADMAP.md](../ROADMAP.md) में देखें।

---

<a id="license"></a>
## योगदान और लाइसेंस

योगदान का स्वागत है। पुल अनुरोध खोलने से पहले कृपया [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/CONFORMANCE.md](../CONFORMANCE.md), और [CHANGELOG.md](../../CHANGELOG.md) पढ़ें।

यदि `blood-i18n` आपके Blood प्रोजेक्ट में मदद करता है, तो रिपॉजिटरी को स्टार करें या [GitHub पर विकास को स्पॉन्सर करें](https://github.com/sponsors/FernandoX7)।

[MIT लाइसेंस](../../LICENSE) के अंतर्गत लाइसेंस प्राप्त।
