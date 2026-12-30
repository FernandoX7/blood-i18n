<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Emblème blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internationalisation et Unicode MessageFormat 2.0 en Blood pur pour natif et WebAssembly</b><br>
  <i>Zéro FFI · Zéro <code>std.Unsafe</code> · <code>caps: []</code> · Decimal exact 96 bits · CLDR v48 · UCA Collator · MF2 WG 461/461 (100%) · Collator SIMD 10,22 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Zéro FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 import"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="Licence MIT"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="Analyse HOL Blood"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 et MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Decimal exact 96 bits"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Conformance-Verified-0284C7?style=flat" alt="Conformité vérifiée"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="En production · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">Démarrage rapide</a> ·
  <a href="#features">Fonctionnalités</a> ·
  <a href="../GUIDE.md">Guide</a> ·
  <a href="../ARCHITECTURE.md">Architecture</a> ·
  <a href="#examples">Exemples</a> ·
  <a href="#benchmarks">Performances</a> ·
  <a href="../CONFORMANCE.md">Conformité</a> ·
  <a href="#used-in-production">En production</a> ·
  <a href="#compatibility">Compatibilité</a> ·
  <a href="#roadmap">Feuille de route</a> ·
  <a href="#license">Licence</a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <a href="./README.es.md">Español</a> ·
  <a href="./README.zh-hans.md">简体中文</a> ·
  <a href="./README.hi.md">हिन्दी</a> ·
  <b>Français</b> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Blood 0.0.26 pur · Zéro <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 import WASM</b><br><sub><code>338,190</code> o complet · <code>76,261</code> o cœur</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 pluriels · 166 devises · 48 unités</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Casse/Seg/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>) est un espace de travail d'internationalisation autonome pour Blood <code>0.0.26</code>. Le cœur <code>pkg/i18n</code> réunit balises BCP 47 inline <code>Copy</code>, détection et isolation BiDi Unicode 18.0.0, données CLDR v48 hors ligne épinglées SHA-256 avec <code>service i18n.DataProvider</code> enfichable, <code>MeasureUnit</code> / <code>DurationFormat</code> / plages / <code>DateSkeleton</code> / <code>*_to_parts</code>, <code>Collator</code> UCA/CLDR pur avec accélération SIMD ASCII, conversion de casse sensible à la locale, segmenteurs UAX #29 zéro copie, Unicode MessageFormat 2.0 complet (LDML Partie 9) avec <code>service i18n.Mf2Functions</code>, <code>CompiledCatalog</code> précompilé, effet algébrique pur <code>service i18n.Localizer</code>, pseudolocalisation, rendu HTML protégé contre XSS, interopérabilité TMS ARB/XLIFF 2.0/PO et génération de code sûre à la compilation <code>i18n.gen</code> dans un paquet <code>caps: []</code> borné et durci contre HashDoS, accompagné de 4 paquets compagnons optionnels (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="quick-start"></a>
## Démarrage rapide en 30 secondes

Ajoutez `blood-i18n` dans `package.blood` et verrouillez les dépendances avec `blood pkg lock` :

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

Des paquets compagnons officiels optionnels résident sous `pkg/i18n_*` dans le même espace de travail. Les consommateurs `.Git` qui importent `i18n.time`, `i18n.http`, `i18n.ui` ou `i18n.tui` autorisent les capacités et arêtes FFI transitives dans leur `grants:` racine (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), tandis que le cœur `i18n` ne requiert aucun `caps` ni aucun `grants` :

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Compilez un `Catalog` une seule fois et fournissez `service i18n.Localizer` via `Localizer.Catalog` (ou empruntez avec `Translator.from_compiled`) pour formater du HTML enrichi MF2 avec isolation `<bdi>` automatique, des devises exactes, des tailles en octets et des vérifications RTL sans aucun clonage :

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
    let rtl = i18n.Localizer.is_rtl()                                          // false pour de-DE, true pour ar-SA / he
}
```

---

<a id="features"></a>
## Capacités principales

| Domaine | Fonctionnalités | Modules |
|---|---|---|
| **Données CLDR v48 et `DataProvider`** | Tables CLDR `48.2.3` hors ligne épinglées SHA-256 (cœur léger `BakedProvider` + packs binaires `.bdat` v1 à 16 sections sans copie `BlobProvider.from_bytes`) et `service i18n.DataProvider` pur (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL et BiDi** | Sous-balises inline `Copy` (`Language`, `Script`, `Region`), extensions `-u-` canoniques (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), chaînes de repli `NonEmptyVec`, sous-balises probables et alias CLDR, RTL 37 écritures, `TextDirection.detect` Unicode 18.0.0 sans allocation. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **Négociation HTTP et POSIX** | Analyseur borné `Accept-Language` RFC 9110 (`q` en millièmes exacts, exclusions `;q=0`), recherche et filtrage RFC 4647, détection `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **Pluriels CLDR à 6 formes et plages** | Règles exactes cardinales (224 langues), ordinales (108 langues) et plages plurielles (91 langues) sur `Zero`, `One`, `Two`, `Few`, `Many`, `Other` à partir de `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **MF2 complet, IR compilé et `<bdi>` HTML** | LDML Partie 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, `:ns:func` personnalisées (`FunctionRegistry` et `service Mf2Functions`), `@attr`, `FormatResult` diagnostique, isolation auto `FSI`..`PDI` et `<bdi>`, `CompiledMessage` précompilé, `html.Html` sûr contre XSS (17 balises autorisées). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Nombres exacts, 166 devises et plages** | Formatage `decimal.Decimal` 96 bits (groupement occidental `3,3` et indien `3,2`), 5 systèmes numériques (`latn`, `arab`, `arabext`, `deva`, `beng`), `*_into` sans allocation et `parse_decimal`, les 166 devises actives ISO 4217 + 255 régions par défaut, styles `Standard`/`Accounting`, plages localisées et `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **Unités, durées, dates et squelettes** | `MeasureUnit` CLDR à 8 domaines (48 unités + `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), octets SI/IEC, dates `std.time` avec `CalendarForm`, `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`, etc.), plages de dates/heures, `DatePart`/`ListPart`, `RelativeStyle.Auto`, listes CLDR, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Collation, casse et segmentation** | `Collator` UCA 17.0.0 / CLDR 48.2 en Blood pur (4 niveaux, adaptations linguistiques, tri numérique, `sort_key_into`, `contains`, voie rapide SIMD `std.simd.u8x16`), `to_upper`/`to_lower`/`to_title` sensibles à la locale (`tr`/`az`, `de`, `el`, `nl`, `lt` ; 120/120 `SpecialCasing.txt`), et `WordSegmenter` (`is_word_like`) + `SentenceSegmenter` UAX #29 zéro copie avec suppressions CLDR. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS et Audit v2** | Effet pur `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` avec budget `capacity_bytes`, `CompiledCatalog`, `Translator` sans clonage, chargeurs/exportateurs ARB / XLIFF 2.0 immunisé contre XXE / Gettext `.po` (`KeyMetadata`, `PlaceholderType`) et `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON et SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/catalog_{arb,xliff*,po*,meta,types}.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Génération à la compilation `i18n.gen`** | Générateur de code Blood typé statiquement en Blood pur (`caps: []`) (`generate_from_catalog`, `generate_from_sources`) émettant des fonctions infaillibles et conformes à `lexicon: true` avec clés/types vérifiés à la compilation et détection des clés mortes via `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Paquets compagnons (`pkg/i18n_*`)

| Paquet | Chemin et `caps` | Capacités |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` avec règles `Disambiguation` pour sauts et replis), chargement TZif `load_zone` / `load_zone_from_dir`, noms localisés (`ZoneNameStyle`) et MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (préfixe URL avec garde anti-redirection ouverte `//`, cookie, `Accept-Language`), fusion `Content-Language` et `Vary`, balises `HreflangLink`, `with_request_translator` / `with_static_translator` / `handle_localized` (passant `RequestLocale` + `i18n.Translator`) et `layer LocalizedHeadersApp` (ainsi que `provide { i18n.Localizer.Catalog(...) }` directement dans les routes). |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, zéro C/FFI) | Conversion `MessagePart` vers `ui.tokens.RichDoc` (`RichStylePalette`), miroir RTL pour `ui.View` (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), `safe_link_href` et `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Rendu ANSI SGR + OSC 8 durci (`parts_to_ansi`), assainissement `std.text.escape_term_hazards` (`sanitize_terminal_text`), `sanitize_link_url` strict et aides RTL `tui.View` (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Exemples exécutables

Chaque exemple est un programme Blood `0.0.26` autonome vérifié dans un espace de travail isolé par `./scripts/verify-examples.sh` :

```sh
./scripts/verify-examples.sh
```

| Exemple | Ce qu'il démontre |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | `Translator` localisé, chargement de catalogue JSON, messages traduits, sous-unités `.EUR`, tailles en octets, vérification RTL. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + `.match` multi-sélecteurs, segments `MessagePart` `{#bold}` / `{#link}`, filtrage XSS d'URL `javascript:`. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Groupement indien `3,2`, `parse_decimal` (`de-DE`), `USD` en mode `.Accounting`, date relative `yesterday`, date civile, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | `Catalog.from_json` imbriqué + `CatalogAudit` détectant `MissingPluralBranch` en polonais face à un catalogue propre à 4 formes. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` avec `Localizer.Catalog`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` et `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, `:acme:badge` personnalisé via `FunctionRegistry` et isolation BiDi `<bdi>`. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | `MeasureUnit` CLDR (`Per` et pluriels), `DurationFormat`, plages devise/date, `DateSkeleton`, `Collator` (`sv`, numérique, `contains`), casse `tr`/`el`/`nl`/`de`, `WordSegmenter` et `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | Négociation de requête `i18n.http` (préfixe URL + cookie + `Accept-Language`), `Content-Language` / `Vary`, balises HTML `hreflang` et `Localizer` par requête dans `http.Router`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `ZonedDateTime` de `i18n.time` chargeant TZif via `MemFs`, résolution civile des sauts DST, noms localisés de fuseau, villes d'exemple et MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | Workflow complet de génération `i18n.gen` + formats TMS ARB / XLIFF 2.0 / Gettext `.po` avec `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + miroir RTL `ui.View` + liens interactifs) et `i18n.tui` (ANSI SGR/OSC 8 durci + `tui.TestApp` + neutralisation de séquences de terminal). |

---

<a id="benchmarks"></a>
## Performances mesurées

Mesuré sur Apple Silicon (`blood bench --samples 10`, Blood `0.0.26`, `-O3`) :

| Benchmark | Charge | Médiane (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | Voie rapide ASCII SIMD `u8x16` `Collator.compare` (0 alloc) | `10.22` | `10.65` |
| `i18n.bench_plural_arabic_slovenian` | Pluriels à 6 formes arabe + slovène + lituanien (0 alloc) | `11.65` | `12.01` |
| `i18n.bench_plural_cardinal` | Pluriels cardinaux polonais + russe + français (0 alloc) | `14.17` | `14.65` |
| `i18n.bench_text_direction_detect` | `TextDirection.detect` Unicode 18.0.0 UAX #9 P2/P3 (0 alloc) | `23.96` | `25.55` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` pluriel + plage + devise + mois | `29.24` | `30.45` |
| `i18n.bench_format_number_indian` | `format_decimal_into` groupement indien `3,2` (0 alloc) | `33.12` | `34.69` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` `Decimal` ISO 4217 (0 alloc) | `37.85` | `39.14` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` sur `"1.234.567,89"` en `de-DE` (0 alloc) | `39.46` | `39.71` |
| `i18n.bench_parse_decimal_arab` | Normalisation chiffres arabes (`ar-SA`) + `parse_decimal` | `47.39` | `48.89` |
| `i18n.bench_compiled_message_plural_html` | Pluriel ICU1 précompilé + HTML `*_into` sûr contre XSS (0 alloc) | `83.08` | `94.45` |
| `i18n.bench_translator_from_compiled` | `Translator.from_compiled` sans clonage + `html_into` | `88.47` | `89.30` |
| `i18n.bench_compiled_catalog_format_into` | Repli `CompiledCatalog` (`es-MX` vers `es`) + `html_into` | `116.5` | `117.5` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `117.6` | `121.2` |
| `i18n.bench_locale_parse` | Canonisation de 3 balises BCP 47 (sous-balises `Copy`) | `120.4` | `128.2` |
| `i18n.bench_format_duration_into` | `format_duration_into` styles `Long` + `Digital` (0 alloc) | `125.9` | `133.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`) | `135.9` | `139.6` |
| `i18n.bench_compiled_mf2_datetime_bidi` | MF2 `:datetime` précompilé + `<bdi>` automatique `html_into` | `147.4` | `149.0` |
| `i18n.bench_format_measure_into` | `format_measure_into` unités simples + composées `Per` (0 alloc) | `151.6` | `153.0` |
| `i18n.bench_compiled_mf2_match_markup` | MF2 précompilé `.input` + `.match` + `{#bold}` + `:bytes` | `165.2` | `199.1` |
| `i18n.bench_format_ranges_into` | Plages localisées devise + date + unité `*_range_into` (0 alloc) | `210.5` | `223.8` |
| `i18n.bench_case_map_locale_into` | `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `262.1` | `267.7` |
| `i18n.bench_format_message_plural_html` | Pluriel ICU1 interprété + `html.Html` protégé XSS | `327.6` | `338.8` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` à 5 entrées sur 15 langues | `358.6` | `361.6` |
| `i18n.bench_catalog_from_json` | Analyse JSON imbriqué et mise à plat `SecureMap` | `690.5` | `716.9` |
| `i18n.bench_catalog_from_arb` | Analyse de catalogue ARB + extraction des métadonnées `@key` | `919.3` | `939.5` |
| `i18n.bench_mf2_match_markup` | MF2 interprété `.input` + `.match` + `{#bold}` + `:bytes` | `1,106.0` | `1,114.3` |
| `i18n.bench_collator_unicode_sort_key_into` | `Collator.sort_key_into` UCA/CLDR (NFD + adaptation, 0 alloc) | `1,267.4` | `1,284.4` |
| `i18n.bench_segmenter_word_sentence` | `WordSegmenter` UAX #29 + `SentenceSegmenter` CLDR zéro copie | `1,423.2` | `1,490.1` |
| `i18n.bench_catalog_from_xliff_po` | Analyse de catalogues XLIFF 2.0 + Gettext `.po` | `1,497.4` | `1,514.9` |
| `i18n.bench_normalize_nfc_into` | `normalize_nfc_into` Unicode 18.0.0 (ASCII/QC + NFD + CCC + Hangul, 0 allocation) | `2,832.4` | `2,966.4` |
| `i18n.bench_i18n_gen_codegen` | Analyse et émission `i18n.gen` de bout en bout (ARB/XLIFF/PO) | `11,976` | `12,186` |

---

<a id="used-in-production"></a>
## En production

[**Tiny Blood**](https://tinyblood.com/) utilise `blood-i18n` en production pour propulser un studio de compression d'images et un outil CLI sans stockage et respectueux de la vie privée dans **15 langues** et **180 routes HTML rendues côté serveur**, gérant la négociation HTTP `Accept-Language`, les messages d'erreur d'API localisés, les dictionnaires clients, les pluriels CLDR ainsi que le formatage d'octets, de nombres et de devises depuis une seule base de code en Blood pur.

---

<a id="compatibility"></a>
## Compatibilité et vérification

- **Chaîne d'outils et cibles :** Conçu pour Blood `0.0.26` ; vérifié en natif sur macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), sur la VM Blood et vérifié mécaniquement sans aucun import vers `wasm32-unknown-unknown` (`338,190` (`76,261` core) o / budget de `360,000` o via `./scripts/verify-wasm.sh`).
- **Conformité aux standards :** Vérifié mécaniquement hors ligne sur les suites officielles Unicode MF2 WG (`LDML48.2`, **461/461** = **100.0%**, `0` exclusion ; Unicode 18.0.0 `NormalizationTest.txt` NFC `1,452/1,452` / `20,171/20,171`), Unicode CLDR v48 (`48.2.3` / `release-48-2` : **6,153/6,153** cardinaux, **1,174/1,174** ordinaux, **441/441** plages plurielles, **166/166** devises ISO 4217, **37/37** symboles numériques de base, **452/452** `likelySubtags` de base), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) et CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted dans `blood test`, `434,107/434,107` au total) ; voir [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Sécurité et bornes DoS :** Applique des plafonds stricts de taille d'entrée, de profondeur d'imbrication, de branches, de déclarations, de clés de catalogue, TMS/codegen, `MAX_DATA_BLOB_BYTES` et de `capacity_bytes` `std.SecureMap` via une arithmétique protégée contre les débordements (`a > limit || b > limit - a`), ainsi qu'un analyseur XLIFF 2.0 immunisé contre XXE et des contrôles renforcés dans les paquets compagnons ; voir [SECURITY.md](../../SECURITY.md).
- **Suite de vérification :**

```sh
./scripts/gate.sh                      # Harnais, architecture, capteurs, cldrgen+conformancegen --check, check, lint --dead + lexicon, test, guard, 12 exemples, codegen, wasm32 0 import
blood test --fuzz 10s --tag fuzz       # Fuzzing VM guidé par couverture sur 34 cibles
blood test --asan --skip-tag fuzz      # Suite AddressSanitizer native
blood test --ubsan --skip-tag fuzz     # Suite UndefinedBehaviorSanitizer native (191/191)
blood bench --samples 10               # Microbenchmarks statistiques (-O3)
```

---

<a id="roadmap"></a>
## Stabilité et feuille de route (`v1.2.0`)

`blood-i18n` `v1.2.0` offre le niveau d'un **paquet officiel de premier plan `pkg/i18n` pour Blood** : APIs SemVer `1.0` gelées avec contrats `ensures`, 100 % de docstrings `///` (`750/750` `blood map --docs`), `0` alerte `lexicon: true` et `--dead`, conformité hors ligne CLDR v48 + MF2 WG verrouillée par SHA-256, génération de code `i18n.gen`, interopérabilité TMS ARB/XLIFF 2.0/PO et 4 paquets compagnons (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) tout en conservant le cœur `pkg/i18n` en `caps: []` et WASM sans import.

> [!NOTE]
> **Engagement de stabilité SemVer `1.0.0` :** Les APIs publiques de `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` et `i18n.tui` respectent [Semantic Versioning](https://semver.org/) sur toute la branche `1.x`, tandis que les versions de chaîne d'outils suivent Blood `0.0.x`. Voir [docs/ROADMAP.md](../ROADMAP.md) pour la suite post-`1.0`.

---

<a id="license"></a>
## Contributions et licence

Les contributions sont les bienvenues. Veuillez lire [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) et [CHANGELOG.md](../../CHANGELOG.md) avant d'ouvrir une pull request.

Si `blood-i18n` aide votre projet Blood, pensez à ajouter une étoile au dépôt ou à [sponsoriser le développement sur GitHub](https://github.com/sponsors/FernandoX7).

Distribué sous [licence MIT](../../LICENSE).
