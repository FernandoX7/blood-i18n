<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n प्रतीक चिह्न" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>नेटिव और WebAssembly के लिए शुद्ध Blood अंतर्राष्ट्रीयकरण और Unicode MessageFormat 2.0</b><br>
  <i>शून्य FFI · शून्य <code>std.Unsafe</code> · <code>caps: []</code> · सटीक 96-बिट Decimal · CLDR v48 · UCA Collator · MF2 WG 461/461 (100%) · SIMD Collator 10.22 ns</i>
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
  <a href="../GUIDE.md">गाइड</a> ·
  <a href="../ARCHITECTURE.md">आर्किटेक्चर</a> ·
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
    <td align="center" width="25%"><b>0 WASM इम्पोर्ट</b><br><sub><code>338,190</code> B पूर्ण · <code>76,261</code> B कोर</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 बहुवचन · 166 मुद्राएं · 48 इकाइयां</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>) Blood <code>0.0.26</code> के लिए एक आत्मनिर्भर अंतर्राष्ट्रीयकरण कार्यक्षेत्र है। कोर <code>pkg/i18n</code> एक सीमित और HashDoS-सुरक्षित <code>caps: []</code> पैकेज के भीतर इनलाइन <code>Copy</code> BCP 47 लोकेल, Unicode 18.0.0 BiDi पहचान और अलगाव, SHA-256-पिन किए गए ऑफ़लाइन CLDR v48 डेटा के साथ प्लग करने योग्य <code>service i18n.DataProvider</code>, सार्वभौमिक <code>MeasureUnit</code> / <code>DurationFormat</code> / श्रेणियां / <code>DateSkeleton</code> / <code>*_to_parts</code>, SIMD ASCII त्वरण के साथ शुद्ध-Blood UCA/CLDR <code>Collator</code>, लोकेल-सचेत केस मैपिंग, ज़ीरो-कॉपी UAX #29 शब्द व वाक्य सेगमेंटर, पूर्ण Unicode MessageFormat 2.0 (LDML भाग 9) व कस्टम <code>service i18n.Mf2Functions</code>, पूर्व-संकलित <code>CompiledCatalog</code>, शुद्ध बीजगणितीय प्रभाव <code>service i18n.Localizer</code>, स्यूडोलोकलाइज़ेशन, XSS-सुरक्षित HTML रेंडरिंग, ARB/XLIFF 2.0/PO TMS इंटरऑप और कंपाइल-टाइम टाइप-सेफ़ <code>i18n.gen</code> कोडजेन प्रदान करता है, साथ ही 4 वैकल्पिक साथी पैकेज (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>) भी शामिल हैं।</sub></p>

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
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n" }
        }
    ]
}
```

वैकल्पिक प्रथम-पक्ष साथी पैकेज उसी कार्यक्षेत्र में `pkg/i18n_*` के अंतर्गत रहते हैं। `.Git` के माध्यम से `i18n.time`, `i18n.http`, `i18n.ui`, या `i18n.tui` आयात करने वाले उपभोक्ता अपने रूट `grants:` में साथी और ट्रांज़िटिव क्षमता/FFI किनारों को अधिकृत करते हैं (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), जबकि कोर `i18n` को शून्य `caps` और शून्य `grants` की आवश्यकता होती है:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_tui" }, caps: [.Env] }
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
| **CLDR v48 डेटा और `DataProvider`** | ऑफ़लाइन SHA-256-पिन की गई CLDR `48.2.3` तालिकाएं (`BakedProvider` कॉम्पैक्ट कोर + ज़ीरो-कॉपी 16-सेक्शन `.bdat` v1 `BlobProvider.from_bytes`) और शुद्ध `service i18n.DataProvider` (`caps: []`)। | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL और BiDi** | इनलाइन `Copy` सबटैग (`Language`, `Script`, `Region`), मानक `-u-` एक्सटेंशन (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), `NonEmptyVec` फ़ॉलबैक श्रृंखला, CLDR संभावित सबटैग और उपनाम, 37-लिपि RTL, शून्य-आवंटन Unicode 18.0.0 `TextDirection.detect`। | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP और POSIX नेगोशिएशन** | सीमित RFC 9110 `Accept-Language` पार्सर (सटीक हजारवें भाग में `q`, `;q=0` बहिष्करण), RFC 4647 लुकअप और फ़िल्टरिंग, `LC_ALL` / `LC_MESSAGES` / `LANG` पहचान। | `locale/negotiate.blood`, `i18n.blood` |
| **6-रूप CLDR बहुवचन और श्रेणियां** | `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`) पर 224 कार्डिनल, 108 ऑर्डिनल और 91 बहुवचन-श्रेणी भाषाओं के लिए `Zero`, `One`, `Two`, `Few`, `Many`, `Other` नियम। | `plural.blood`, `plural_operands.blood` |
| **पूर्ण MF2, संकलित IR और `<bdi>` HTML** | LDML भाग 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, कस्टम `:ns:func` (`FunctionRegistry` व `service Mf2Functions`), `@attr`, नैदानिक `FormatResult`, स्वतः `FSI`..`PDI` और `<bdi>` अलगाव, पूर्व-संकलित `CompiledMessage`, XSS-सुरक्षित `html.Html` (17 अनुमत टैग)। | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **सटीक संख्याएं, 166 मुद्राएं और श्रेणियां** | 96-बिट `decimal.Decimal` फ़ॉर्मैटिंग (पश्चिमी `3,3` और भारतीय `3,2` समूहन), 5 अंक प्रणालियां (`latn`, `arab`, `arabext`, `deva`, `beng`), शून्य-आवंटन `*_into` और `parse_decimal`, सभी 166 सक्रिय ISO 4217 मुद्राएं + 255 क्षेत्रीय डिफ़ॉल्ट, `Standard`/`Accounting` शैलियां, स्थानीयकृत श्रेणियां और `format_*_to_parts` (`NumberPart`)। | `number/number*.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **इकाइयां, अवधि, तिथियां, स्केलेटन और नाम** | 8-डोमेन CLDR `MeasureUnit` (48 इकाइयां + यौगिक `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), SI/IEC बाइट्स, `CalendarForm` के साथ `std.time` तिथियां, CLDR `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`, आदि), तिथि/समय श्रेणियां, `DatePart`/`ListPart`, `RelativeStyle.Auto`, CLDR सूचियां, `Intl.DisplayNames`। | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **कोलेशन, केस मैपिंग और सेगमेंटेशन** | शुद्ध-Blood UCA 17.0.0 / CLDR 48.2 `Collator` (4 स्तर, भाषा टेलरिंग, संख्यात्मक सॉर्ट, `sort_key_into`, `contains`, `std.simd.u8x16` ASCII फ़ास्ट पाथ), लोकेल-सचेत `to_upper`/`to_lower`/`to_title` (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), और ज़ीरो-कॉपी UAX #29 `WordSegmenter` (`is_word_like`) + CLDR-दमित `SentenceSegmenter`। | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS और Audit v2** | शुद्ध `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + `capacity_bytes` बजट, `CompiledCatalog`, ज़ीरो-क्लोन `Translator`, ARB / XXE-सुरक्षित XLIFF 2.0 / Gettext `.po` लोडर और एक्सपोर्टर (`KeyMetadata`, `PlaceholderType`), और `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON और SARIF `2.1.0`)। | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/catalog_{arb,xliff*,po*,meta,types}.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **कंपाइल-टाइम `i18n.gen` कोडजेन** | शुद्ध-Blood (`caps: []`) टाइप-सेफ़ संदेश कोड जनरेटर (`generate_from_catalog`, `generate_from_sources`) जो कंपाइल-टाइम पर सत्यापित कुंजियों/प्रकारों और `blood lint --dead` के साथ अचूक, `lexicon: true`-स्वच्छ फ़ंक्शन उत्सर्जित करता है। | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### साथी पैकेज (`pkg/i18n_*`)

| पैकेज | पथ और `caps` | क्षमताएं |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `Disambiguation` नियमों के साथ `from_civil`), `load_zone` / `load_zone_from_dir` TZif लोडिंग, स्थानीयकृत क्षेत्र नाम (`ZoneNameStyle`), और MF2 `:time:zoned` (`layer ZonedFunctions`)। |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (`//` ओपन-रीडायरेक्ट सुरक्षा सहित URL उपसर्ग, कुकी, `Accept-Language`), `Content-Language` और `Vary` मर्ज, `HreflangLink` टैग, `with_request_translator` / `with_static_translator` / `handle_localized` (`RequestLocale` + `i18n.Translator`), और `layer LocalizedHeadersApp` (साथ ही रूट हैंडलर में सीधे `provide { i18n.Localizer.Catalog(...) }`)। |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, शून्य C/FFI) | `MessagePart` से `ui.tokens.RichDoc` (`RichStylePalette`), `ui.View` RTL लेआउट मिररिंग (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), `safe_link_href`, और `render_parts_interactive`। |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | सुदृढ़ ANSI SGR + OSC 8 रेंडरिंग (`parts_to_ansi`), `std.text.escape_term_hazards` स्क्रबिंग (`sanitize_terminal_text`), सख्त `sanitize_link_url`, और `tui.View` RTL सहायक (`RichTheme`, `rtl_box`, `render_parts`)। |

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
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit` (`Per` व बहुवचन चौड़ाइयां), `DurationFormat`, मुद्रा/तिथि श्रेणियां, `DateSkeleton`, `Collator` (`sv`, संख्यात्मक, `contains`), `tr`/`el`/`nl`/`de` केस मैपिंग, `WordSegmenter` और `SentenceSegmenter`। |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | `i18n.http` अनुरोध नेगोशिएशन (URL उपसर्ग + कुकी + `Accept-Language`), `Content-Language` / `Vary`, `hreflang` HTML टैग और `http.Router` में प्रति-अनुरोध `Localizer`। |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `i18n.time` `MemFs` के माध्यम से `ZonedDateTime` TZif लोडिंग, DST गैप सिविल रिज़ॉल्यूशन, स्थानीयकृत क्षेत्र नाम, उदाहरण शहर और MF2 `:time:zoned`। |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | एंड-टू-एंड `i18n.gen` कंपाइल-टाइम कोडजेन + ARB / XLIFF 2.0 / Gettext `.po` TMS वर्कफ़्लो `strict_audit_options` के साथ। |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + `ui.View` RTL मिररिंग + इंटरैक्टिव लिंक) और `i18n.tui` (सुदृढ़ ANSI SGR/OSC 8 + `tui.TestApp` + टर्मिनल ख़तरा सफ़ाई)। |

---

<a id="benchmarks"></a>
## मापा गया प्रदर्शन

Apple Silicon पर मापा गया (`blood bench --samples 10`, Blood `0.0.26`, `-O3`):

| बेंचमार्क | कार्यभार | माध्यिका (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` SIMD `u8x16` ASCII फ़ास्ट पाथ (0 आवंटन) | `10.22` | `10.65` |
| `i18n.bench_plural_arabic_slovenian` | 6-रूप अरबी + स्लोवेनियाई + लिथुआनियाई बहुवचन (0 आवंटन) | `11.65` | `12.01` |
| `i18n.bench_plural_cardinal` | पोलिश + रूसी + फ्रेंच कार्डिनल बहुवचन (0 आवंटन) | `14.17` | `14.65` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (0 आवंटन) | `23.96` | `25.55` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` बहुवचन + श्रेणी + मुद्रा + माह | `29.24` | `30.45` |
| `i18n.bench_format_number_indian` | `format_decimal_into` भारतीय `3,2` समूहन (0 आवंटन) | `33.12` | `34.69` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (0 आवंटन) | `37.85` | `39.14` |
| `i18n.bench_parse_decimal_de` | `de-DE` में `"1.234.567,89"` पर `parse_decimal` (0 आवंटन) | `39.46` | `39.71` |
| `i18n.bench_parse_decimal_arab` | पूर्वी अरबी (`ar-SA`) अंक मानकीकरण + `parse_decimal` | `47.39` | `48.89` |
| `i18n.bench_compiled_message_plural_html` | पूर्व-संकलित ICU1 बहुवचन + XSS-सुरक्षित HTML `*_into` (0 आवंटन) | `83.08` | `94.45` |
| `i18n.bench_translator_from_compiled` | ज़ीरो-क्लोन `Translator.from_compiled` + `html_into` | `88.47` | `89.30` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog` फ़ॉलबैक (`es-MX` से `es`) + `html_into` | `116.5` | `117.5` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `117.6` | `121.2` |
| `i18n.bench_locale_parse` | 3 BCP 47 लोकेल टैग का मानकीकरण (`Copy` सबटैग) | `120.4` | `128.2` |
| `i18n.bench_format_duration_into` | `format_duration_into` `Long` + `Digital` शैलियां (0 आवंटन) | `125.9` | `133.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`) | `135.9` | `139.6` |
| `i18n.bench_compiled_mf2_datetime_bidi` | पूर्व-संकलित MF2 `:datetime` + स्वतः `<bdi>` `html_into` | `147.4` | `149.0` |
| `i18n.bench_format_measure_into` | `format_measure_into` सरल + यौगिक `Per` इकाइयां (0 आवंटन) | `151.6` | `153.0` |
| `i18n.bench_compiled_mf2_match_markup` | पूर्व-संकलित MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `165.2` | `199.1` |
| `i18n.bench_format_ranges_into` | स्थानीयकृत मुद्रा + तिथि + इकाई `*_range_into` (0 आवंटन) | `210.5` | `223.8` |
| `i18n.bench_case_map_locale_into` | लोकेल-सचेत `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `262.1` | `267.7` |
| `i18n.bench_format_message_plural_html` | इंटरप्रेटेड ICU1 बहुवचन + XSS-सुरक्षित `html.Html` | `327.6` | `338.8` |
| `i18n.bench_negotiate_lookup` | 15 लोकेल में 5-प्रविष्टि `Accept-Language` | `358.6` | `361.6` |
| `i18n.bench_catalog_from_json` | नेस्टेड JSON पार्स और `SecureMap` फ़्लैटन | `690.5` | `716.9` |
| `i18n.bench_catalog_from_arb` | ARB कैटलॉग पार्स + `@key` मेटाडेटा निष्कर्षण | `919.3` | `939.5` |
| `i18n.bench_mf2_match_markup` | इंटरप्रेटेड MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,106.0` | `1,114.3` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + टेलरिंग, 0 आवंटन) | `1,267.4` | `1,284.4` |
| `i18n.bench_segmenter_word_sentence` | ज़ीरो-कॉपी UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,423.2` | `1,490.1` |
| `i18n.bench_catalog_from_xliff_po` | XLIFF 2.0 + Gettext `.po` कैटलॉग पार्स | `1,497.4` | `1,514.9` |
| `i18n.bench_normalize_nfc_into` | Unicode 18.0.0 `normalize_nfc_into` (ASCII/QC + NFD + CCC + Hangul, 0 आवंटन) | `2,832.4` | `2,966.4` |
| `i18n.bench_i18n_gen_codegen` | एंड-टू-एंड `i18n.gen` ARB/XLIFF/PO विश्लेषण और कोड उत्सर्जन | `11,976` | `12,186` |

---

<a id="used-in-production"></a>
## प्रोडक्शन में उपयोग

[**Tiny Blood**](https://tinyblood.com/) प्रोडक्शन में **15 भाषाओं** और **180 स्थानीयकृत सर्वर-रेंडर्ड HTML रूट्स** पर एक शून्य-संग्रहण, गोपनीयता-प्रथम इमेज कम्प्रेशन स्टूडियो और CLI को चलाने के लिए `blood-i18n` का उपयोग करता है, जो एक ही शुद्ध-Blood कोडबेस से HTTP `Accept-Language` नेगोशिएशन, स्थानीयकृत API त्रुटि प्रतिक्रियाएं, क्लाइंट शब्दकोश, CLDR बहुवचन और बाइट/संख्या/मुद्रा फ़ॉर्मैटिंग को संभालता है।

---

<a id="compatibility"></a>
## संगतता और सत्यापन

- **टूलचेन और लक्ष्य:** Blood `0.0.26` के लिए निर्मित; नेटिव macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), Blood VM, और यांत्रिक रूप से सत्यापित 0-इम्पोर्ट `wasm32-unknown-unknown` (`338,190` (`76,261` core) B / `360,000` B बजट, `./scripts/verify-wasm.sh` द्वारा) पर प्रमाणित।
- **मानक अनुरूपता:** आधिकारिक Unicode MF2 WG सुइट (`LDML48.2`, **461/461** = **100.0%**, `0` बहिष्करण; Unicode 18.0.0 `NormalizationTest.txt` NFC `1,452/1,452` / `20,171/20,171`), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** कार्डिनल, **1,174/1,174** ऑर्डिनल, **441/441** बहुवचन श्रेणियां, **166/166** ISO 4217 मुद्राएं, **37/37** कोर संख्या प्रतीक, **452/452** कोर `likelySubtags`), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`), और CLDR 48.2 / UCA 17.0.0 `CollationTest` (`blood test` में `3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted; `434,107/434,107` पूर्ण अपस्ट्रीम) के विरुद्ध ऑफ़लाइन सत्यापित; [docs/CONFORMANCE.md](../CONFORMANCE.md) देखें।
- **सुरक्षा और DoS सीमाएं:** ओवरफ़्लो-सुरक्षित अंकगणित (`a > limit || b > limit - a`) का उपयोग करके इनपुट बाइट, नेस्टिंग गहराई, शाखाओं, घोषणाओं, कैटलॉग कुंजियों, TMS/कोडजेन सीमाओं, `MAX_DATA_BLOB_BYTES`, और `std.SecureMap` `capacity_bytes` पर सख्त सीमाएं लागू करता है, साथ ही XXE-सुरक्षित XLIFF 2.0 पार्सिंग और साथी पैकेज सुरक्षा नियंत्रण भी प्रदान करता है; [SECURITY.md](../../SECURITY.md) देखें।
- **सत्यापन सुइट:**

```sh
./scripts/gate.sh                      # हार्नेस, आर्किटेक्चर, सेंसर, cldrgen+conformancegen --check, check, lint --dead + lexicon, test, guard, 12 उदाहरण, codegen, 0-इम्पोर्ट wasm32
blood test --fuzz 10s --tag fuzz       # 34 फ़ज़ लक्ष्यों पर कवरेज-निर्देशित VM फ़ज़िंग
blood test --asan --skip-tag fuzz      # नेटिव AddressSanitizer सुइट
blood test --ubsan --skip-tag fuzz     # नेटिव UndefinedBehaviorSanitizer सुइट (191/191)
blood bench --samples 10               # सांख्यिकीय माइक्रोबेंचमार्क (-O3)
```

---

<a id="roadmap"></a>
## स्थिरता और रोडमैप (`v1.2.0`)

`blood-i18n` `v1.2.0` **आधिकारिक Blood `pkg/i18n` स्तर की प्रथम श्रेणी गुणवत्ता** प्रदान करता है: `ensures` कॉन्ट्रैक्ट्स के साथ स्थिर SemVer `1.0` APIs, 100% `///` डॉकस्ट्रिंग कवरेज (`750/750` `blood map --docs`), `0` `lexicon: true` व `--dead` लिंट निष्कर्ष, SHA-256-पिन किए गए ऑफ़लाइन CLDR v48 व MF2 WG मानक, `i18n.gen` टाइप-सेफ़ कोडजेन, ARB/XLIFF 2.0/PO TMS इंटरऑप, और 4 वैकल्पिक साथी पैकेज (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) जबकि कोर `pkg/i18n` सख़्ती से `caps: []` और 0-इम्पोर्ट WASM बना रहता है।

> [!NOTE]
> **SemVer `1.0.0` स्थिरता प्रतिबद्धता:** `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` और `i18n.tui` की सार्वजनिक APIs सभी `1.x` रिलीज़ में [Semantic Versioning](https://semver.org/) का पालन करती हैं, जबकि टूलचेन पिन Blood `0.0.x` को ट्रैक करते हैं। `1.0` के बाद की दिशा [docs/ROADMAP.md](../ROADMAP.md) में देखें।

---

<a id="license"></a>
## योगदान और लाइसेंस

योगदान का स्वागत है। पुल अनुरोध खोलने से पहले कृपया [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md), और [CHANGELOG.md](../../CHANGELOG.md) पढ़ें।

यदि `blood-i18n` आपके Blood प्रोजेक्ट में मदद करता है, तो रिपॉजिटरी को स्टार करें या [GitHub पर विकास को स्पॉन्सर करें](https://github.com/sponsors/FernandoX7)।

[MIT लाइसेंस](../../LICENSE) के अंतर्गत लाइसेंस प्राप्त।
