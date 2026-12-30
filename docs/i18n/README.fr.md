<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Emblème blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internationalisation et Unicode MessageFormat 2.0 en pur Blood pour le natif et WebAssembly sans imports</b><br>
  <i>Zéro FFI · Zéro <code>std.Unsafe</code> · <code>caps: []</code> · Decimal exact 96 bits · CLDR v48 · Unicode 18.0.0 NFC · MF2 WG 461/461 (100 %) · Collator SIMD 10,97 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.28-E11D48?style=flat" alt="Blood 0.0.28"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Zéro FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 imports"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="Licence MIT"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="Analyse HOL Blood"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 et MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Decimal exact 96 bits"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/MF2%20WG-461%2F461%20(100%25)-0284C7?style=flat" alt="MF2 WG 461/461 (100 %)"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="En production · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#why-blood-i18n">Pourquoi blood-i18n ?</a> ·
  <a href="#quick-start">Démarrage rapide</a> ·
  <a href="#features">Fonctionnalités</a> ·
  <a href="../GUIDE.md">Guide</a> ·
  <a href="../ARCHITECTURE.md">Architecture</a> ·
  <a href="#examples">Exemples</a> ·
  <a href="#benchmarks">Performances</a> ·
  <a href="../CONFORMANCE.md">Conformité</a> ·
  <a href="#used-in-production">Production</a> ·
  <a href="#compatibility">Compatibilité</a> ·
  <a href="#roadmap">Stabilité</a> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Pur Blood 0.0.28 · Zéro <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 import WASM</b><br><sub><code>73 KB</code> noyau (<code>73,188</code> o) · <code>333 KB</code> complet</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100 %</b><br><sub>224 pluriels · 166 devises · 48 unités</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100 %) · 100 % NFC/Casse/Seg./UCA</sub></td>
  </tr>
</table>

<p align="center"><sub>Un espace de travail d'internationalisation autonome et éprouvé en production pour Blood <code>0.0.28</code> : un noyau pur <code>caps: []</code> <code>pkg/i18n</code> (BCP 47, CLDR v48, <code>Decimal</code> exact, <code>Collator</code> UCA/CLDR, Unicode 18.0.0 NFC/BiDi/casse/UAX #29, MF2 complet, effets algébriques, HTML sûr contre XSS, interopérabilité TMS et génération typée <code>i18n.gen</code>) accompagné de 4 paquets compagnons isolés (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="why-blood-i18n"></a>
## Pourquoi `blood-i18n` ?

| Point fort | Preuve d'ingénierie vérifiée |
|---|---|
| **Pur Blood `caps: []` et WASM sans imports** | Zéro binding C++ ICU4C, zéro FFI et zéro `std.Unsafe`. Compile avec LTO en **`73,188` o** macOS / **`75,669` o** Ubuntu CI pour le noyau minimal (`<= 90 KB`) et **`333,313` o** macOS / **`342,277` o** Ubuntu CI pour la sonde complète (`<= 360 KB`) avec **`0` import hôte**. |
| **Arithmétique `Decimal` exacte 96 bits** | Chaque nombre, pourcentage, unité de mesure et devise ISO 4217 (les **166** devises actives, 0/2/3/4 décimales) utilise `decimal.Decimal` exact et `std.i64.unsigned_abs`, sans aucune dérive virgule flottante IEEE-754. |
| **Effets algébriques natifs de Blood** | Découplez la logique métier (`needs { i18n.Localizer }` avec valeurs par défaut de `service` Blood `0.0.28`) du stockage des données (`DataProvider.Baked` / `DataProvider.Blob` zéro-copie), des fonctions `:ns:func` personnalisées (`service Mf2Functions`) et de la pseudolocalisation QA (`Localizer.Pseudo(.EnXa \| .ArXb)`) sans cloner le catalogue. |
| **Sûreté de typage à la compilation (`i18n.gen`)** | Compilez vos catalogues JSON, ARB, XLIFF 2.0 immunisé contre XXE et Gettext `.po` en fonctions Blood infaillibles : `blood check` rejette les clés manquantes ou mauvais types et `blood lint --dead` détecte les clés mortes. |
| **Conformité Unicode officielle à 100,0 %** | **461/461 (100,0 %, `0` exclusion)** sur la suite officielle Unicode MF2 WG `LDML48.2`, **100,0 %** sur Unicode 18.0.0 NFC appuyé sur `std.text` (`1,452/1,452` dans `blood test`, `20,171/20,171` complète, `900.3 ns`), **100,0 %** sur les pluriels/devises CLDR v48, `SpecialCasing`, UAX #29 Word/Sentence Break et UCA 17.0.0 `CollationTest` (`434,107/434,107`). |
| **Chemins critiques sous 15 ns et zéro allocation** | **`10.97 ns`** sur le `Collator` ASCII SIMD, **`12.65-14.44 ns`** sur les pluriels 6 formes/cardinaux, **`27.56 ns`** sur `parse_decimal` allemand et **`34.19-37.85 ns`** sur les nombres indiens, `DataProvider.Baked` et devises ISO 4217 (`-O3`), protégés par **`29`** gardes `@budget(max_heap_allocs: 0)`. |
| **Packs `.bdat` précompilés sur GitHub Releases** | Embarquez les tables compactes par défaut ou téléchargez `cldr48-core.bdat` (`3,9 MiB`) et `cldr48-full.bdat` (`5,9 MiB`, 459 locales numériques et 7 788 sous-balises probables) + `SHA256SUMS.txt` depuis [GitHub Releases](https://github.com/FernandoX7/blood-i18n/releases) et montez-les en zéro-copie via `BlobProvider.from_bytes`. |
| **Éprouvé en production à grande échelle** | Propulse [**Tiny Blood**](https://tinyblood.com/) sur **15 langues** et **180 routes rendues côté serveur** à partir d'une seule base de code en pur Blood. |

---

<a id="quick-start"></a>
## Démarrage rapide en 30 secondes

Ajoutez `blood-i18n` dans `package.blood` et verrouillez les dépendances avec `blood pkg lock` :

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

Les paquets compagnons officiels optionnels vivent dans `pkg/i18n_*` du même espace de travail. Les consommateurs `.Git` important `i18n.time`, `i18n.http`, `i18n.ui` ou `i18n.tui` autorisent les capacités et arêtes FFI transitives dans leur `grants:` racine avec `source: .Blood` explicite (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), tandis que le noyau `i18n` ne requiert ni `caps` ni `grants` :

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Compilez un `Catalog` une seule fois et fournissez `service i18n.Localizer` avec `Localizer.Catalog` (ou empruntez via `Translator.from_compiled`) pour formater du HTML riche MF2 avec isolation `<bdi>` automatique, des devises exactes, des tailles en octets et la détection RTL sans cloner le catalogue et avec les valeurs par défaut de `service` Blood `0.0.28` :

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#)?
let compiled = cat.compile()?

provide { i18n.Localizer.Catalog(de, compiled) } {
    let cta = i18n.Localizer.html("hero.cta", [i18n.arg_i64("n", 3i64)])?     // html.Html : cta.as_str() == "Speichere <strong>3 Dateien</strong>"
    let price = i18n.Localizer.currency_minor(1999i64, .EUR)                   // valeur par défaut CurrencyOptions {}
    let size = i18n.Localizer.bytes(2_500_000u64)
    let rtl = i18n.Localizer.is_rtl()                                          // false pour de-DE, true pour ar-SA / he
}
```

Besoin des 459 locales numériques CLDR et 7 788 sous-balises probables ? Téléchargez `cldr48-core.bdat` / `cldr48-full.bdat` + `SHA256SUMS.txt` sur GitHub Releases et montez-les en zéro-copie avec `BlobProvider.from_bytes` ; voir [docs/GUIDE.md](../GUIDE.md#pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning).

---

<a id="features"></a>
## Fonctionnalités

| Domaine | Capacités | Modules |
|---|---|---|
| **Données CLDR v48 et `DataProvider`** | Tables CLDR `48.2.3` hors ligne épinglées par SHA-256 (noyau compact `BakedProvider` + packs binaires `.bdat` v1 à 16 sections zéro-copie `BlobProvider.from_bytes` publiés sur GitHub Releases) et service pur `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL et BiDi** | Sous-balises inline `Copy` (`Language`, `Script`, `Region`), extensions `-u-` canoniques (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), chaînes de repli `NonEmptyVec`, sous-balises probables et alias CLDR, RTL sur 37 écritures, `TextDirection.detect` Unicode 18.0.0 sans allocation. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **Négociation HTTP et POSIX** | Analyseur borné RFC 9110 `Accept-Language` (`q` en millièmes exacts, exclusions `;q=0`), Lookup et Filtering RFC 4647, détection `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **Pluriels CLDR à 6 formes et plages** | Règles exactes cardinales (224 locales), ordinales (108 locales) et plages plurielles (91 locales) sur `Zero`, `One`, `Two`, `Few`, `Many`, `Other` via `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **MF2 complet, IR compilé et `<bdi>` HTML** | LDML Partie 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, `:ns:func` personnalisées (`FunctionRegistry` et `service Mf2Functions`), `@attr`, `FormatResult` diagnostique, isolation `FSI`..`PDI` et `<bdi>`, `CompiledMessage` précompilé, `html.Html` sûr XSS (17 balises autorisées). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Nombres exacts, 166 devises et plages** | Formatage `decimal.Decimal` 96 bits (groupement occidental `3,3` et indien `3,2`), 5 systèmes numériques (`latn`, `arab`, `arabext`, `deva`, `beng`), `*_into` zéro-alloc et `parse_decimal`, les 166 devises actives ISO 4217 + 255 devises régionales par défaut, styles `Standard`/`Accounting`, plages localisées et `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/compact.blood`, `number/currency.blood`, `number/measure_range.blood`, `locale/locale_data.blood` |
| **Unités, durées, dates et squelettes** | `MeasureUnit` CLDR sur 8 domaines (48 unités + `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), octets SI/IEC, dates `std.time` avec `CalendarForm`, `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`, etc.), plages date/heure, `DatePart`/`ListPart`, `RelativeStyle.Auto`, listes CLDR, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Collation, NFC, casse et segmentation** | `Collator` UCA 17.0.0 / CLDR 48.2 pur Blood (4 niveaux, adaptations par langue, tri numérique, `sort_key_into`, `contains`, chemin rapide SIMD `std.simd.u8x16`), normalisation Unicode 18.0.0 NFC appuyée sur `std.text` (`is_nfc`/`normalize_nfc`/`normalize_nfc_into`, chemin rapide sans allocation ASCII/`< U+0300`, `900.3 ns`, 100 % `NormalizationTest.txt`), `to_upper`/`to_lower`/`to_title` sensibles à la locale (`tr`/`az`, `de`, `el`, `nl`, `lt` ; 120/120 `SpecialCasing.txt`), et `WordSegmenter` (`is_word_like`) + `SentenceSegmenter` UAX #29 zéro-copie avec suppressions CLDR. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS et Audit v2** | Service pur `service i18n.Localizer` avec paramètres par défaut (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + budget `capacity_bytes`, `CompiledCatalog`, `Translator` zéro-clone, parseurs/exportateurs ARB / XLIFF 2.0 immunisé XXE / Gettext `.po` (`KeyMetadata`, `PlaceholderType`) et `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON et SARIF `2.1.0`). | `catalog/localizer*.blood`, `catalog/pseudo.blood`, `catalog/catalog*.blood`, `catalog/compiled_catalog.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Génération `i18n.gen` à la compilation** | Générateur de code Blood typé pur Blood (`caps: []`) (`generate_from_catalog`, `generate_from_sources`) produisant des fonctions infaillibles conformes à `lexicon: true` avec vérification statique des clés/types et détection de clés mortes via `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Paquets compagnons (`pkg/i18n_*`)

| Paquet | Chemin et `caps` | Capacités |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` avec règles `Disambiguation` pour les sauts/replis DST), chargement TZif `load_zone` / `load_zone_from_dir`, noms de fuseaux localisés (`ZoneNameStyle`) et MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (préfixe URL avec protection anti-redirection ouverte `//` et `/\`, cookie, `Accept-Language`), fusion d'en-têtes `Content-Language` et `Vary`, balises `HreflangLink`, `with_request_translator` / `with_static_translator` / `handle_localized` et `layer LocalizedHeadersApp`. |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, zéro C/FFI) | Conversion `MessagePart` vers `ui.tokens.RichDoc` (`RichStylePalette`), mise en miroir RTL de `ui.View` (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), alertes `ui.Alert` localisées durcies (`localized_alert`, `localizer_alert`), `safe_link_href` et `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Rendu ANSI SGR + OSC 8 durci (`parts_to_ansi`), assainissement `std.text.escape_term_hazards` (`sanitize_terminal_text`), `sanitize_link_url` strict et aides RTL pour `tui.View` (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Exemples exécutables

Chaque exemple est un programme Blood `0.0.28` autonome vérifié dans un espace de travail isolé par `./scripts/verify-examples.sh` :

```sh
./scripts/verify-examples.sh
```

| Exemple | Démonstration |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | `Translator` scopé, chargement de catalogue JSON, messages localisés, unités mineures `.EUR`, tailles en octets, vérification RTL. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + `.match` multi-sélecteurs, segments `MessagePart` `{#bold}` / `{#link}`, filtrage XSS des URL `javascript:`. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Groupement indien `3,2`, `parse_decimal` (`de-DE`), `USD` `.Accounting`, relatif `yesterday`, date civile, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | `Catalog.from_json` imbriqué + `CatalogAudit` détectant `MissingPluralBranch` en polonais face à un catalogue complet à 4 formes. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` avec `Localizer.Catalog`, paramètres par défaut de `service` Blood `0.0.28`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` et `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, `:acme:badge` personnalisé via `FunctionRegistry` et isolation BiDi `<bdi>`. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | `MeasureUnit` CLDR (`Per` et pluriels), `DurationFormat`, plages devise/date, `DateSkeleton`, `Collator` (`sv`, numérique, `contains`), casse `tr`/`el`/`nl`/`de`, `WordSegmenter` et `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | Négociation de requête `i18n.http` (préfixe URL + cookie + `Accept-Language`), `Content-Language` / `Vary`, balises HTML `hreflang` et `Localizer` par requête dans `http.Router`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `ZonedDateTime` `i18n.time` chargeant TZif via `MemFs`, résolution civile des sauts DST, noms de fuseaux localisés, villes de référence et MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | Flux complet `i18n.gen` + formats TMS ARB / XLIFF 2.0 / Gettext `.po` avec `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + miroir RTL `ui.View` + `ui.Alert` localisée durcie + liens interactifs) et `i18n.tui` (ANSI SGR/OSC 8 durci + `tui.TestApp` + filtrage des séquences dangereuses). |

---

<a id="benchmarks"></a>
## Performances mesurées

Mesurées sur Apple Silicon (`blood bench --samples 10`, `v1.3.0`, Blood `0.0.28`, `-O3`, pic RSS `2.5-3.1 MiB`) :

| Benchmark | Charge de travail | Médiane (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | Chemin rapide ASCII SIMD `u8x16` de `Collator.compare` (0 alloc) | `10.97` | `11.46` |
| `i18n.bench_plural_arabic_slovenian` | Pluriels 6 formes arabe + slovène + lituanien (0 alloc) | `12.65` | `16.67` |
| `i18n.bench_plural_cardinal` | Pluriels cardinaux polonais + russe + français (0 alloc) | `14.44` | `16.49` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` sur `"1.234.567,89"` en `de-DE` (0 alloc) | `27.56` | `30.61` |
| `i18n.bench_text_direction_detect` | `TextDirection.detect` Unicode 18.0.0 UAX #9 P2/P3 (0 alloc) | `31.63` | `35.44` |
| `i18n.bench_format_number_indian` | `format_decimal_into` groupement indien `3,2` (0 alloc) | `34.19` | `34.43` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` pluriel + plage + devise + mois | `34.61` | `36.53` |
| `i18n.bench_parse_decimal_arab` | Normalisation de chiffres arabes (`ar-SA`) + `parse_decimal` | `36.58` | `39.45` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` `Decimal` ISO 4217 (0 alloc) | `37.85` | `40.47` |
| `i18n.bench_compiled_message_plural_html` | Pluriel ICU1 précompilé + HTML `*_into` sûr XSS (0 alloc) | `80.97` | `82.94` |
| `i18n.bench_translator_from_compiled` | `Translator.from_compiled` zéro-clone + `html_into` | `84.84` | `87.23` |
| `i18n.bench_locale_parse` | Canonicalisation de 3 balises BCP 47 (sous-balises `Copy`) | `111.5` | `112.9` |
| `i18n.bench_compiled_catalog_format_into` | Repli `CompiledCatalog` (`es-MX` vers `es`) + `html_into` | `121.1` | `123.0` |
| `i18n.bench_format_duration_into` | `format_duration_into` styles `Short` + `Digital` (0 alloc) | `128.0` | `128.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMdjm` + `yMMMM`) | `137.0` | `141.2` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `143.6` | `149.7` |
| `i18n.bench_compiled_mf2_datetime_bidi` | MF2 `:datetime` précompilé + `<bdi>` automatique en `html_into` | `152.1` | `157.2` |
| `i18n.bench_format_measure_into` | `format_measure_into` unités simples + composées `Per` (0 alloc) | `156.4` | `166.2` |
| `i18n.bench_compiled_mf2_match_markup` | MF2 précompilé `.input` + `.match` + `{#bold}` + `:bytes` | `164.8` | `167.3` |
| `i18n.bench_format_ranges_into` | Plages localisées `*_range_into` devise, date et unité (0 alloc) | `206.8` | `210.7` |
| `i18n.bench_case_map_locale_into` | `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `280.5` | `283.0` |
| `i18n.bench_format_message_plural_html` | Pluriel ICU1 interprété + `html.Html` sûr XSS | `330.7` | `332.9` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` à 5 entrées sur 15 locales | `366.1` | `375.3` |
| `i18n.bench_catalog_from_json` | Analyse JSON imbriqué et mise à plat `SecureMap` | `748.3` | `756.4` |
| `i18n.bench_normalize_nfc_into` | `normalize_nfc_into` Unicode 18.0.0 via `std.text` UAX #15 (0 alloc) | `900.3` | `940.1` |
| `i18n.bench_catalog_from_arb` | Analyse de catalogue ARB + extraction des métadonnées `@key` | `943.7` | `952.1` |
| `i18n.bench_mf2_match_markup` | MF2 interprété `.input` + `.match` + `{#bold}` + `:bytes` | `1,194.9` | `1,222.5` |
| `i18n.bench_collator_unicode_sort_key_into` | `Collator.sort_key_into` UCA/CLDR (NFD + adaptation, 0 alloc) | `1,404.6` | `1,434.2` |
| `i18n.bench_segmenter_word_sentence` | `WordSegmenter` UAX #29 + `SentenceSegmenter` CLDR zéro-copie | `1,456.2` | `1,677.2` |
| `i18n.bench_catalog_from_xliff_po` | Analyse de catalogues XLIFF 2.0 + Gettext `.po` | `1,486.5` | `1,508.0` |
| `i18n.bench_i18n_gen_codegen` | Analyse et émission `i18n.gen` depuis ARB/XLIFF/PO | `12,835` | `13,727` |

---

<a id="used-in-production"></a>
## Utilisé en production

[**Tiny Blood**](https://tinyblood.com/) utilise `blood-i18n` en production pour propulser un studio de compression d'images et une CLI sans stockage et respectueux de la vie privée dans **15 langues** et **180 routes HTML rendues côté serveur**, en gérant la négociation HTTP `Accept-Language`, les erreurs d'API localisées, les dictionnaires clients, les pluriels CLDR et le formatage des octets, nombres et devises depuis une unique base de code en pur Blood.

---

<a id="compatibility"></a>
## Compatibilité et vérification

- **Chaîne d'outils et cibles :** Compilé pour Blood `0.0.28` ; vérifié en natif sur macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), la VM Blood et vérifié mécaniquement en `wasm32-unknown-unknown` à 0 import (`73,188` o macOS / `75,669` o Ubuntu CI noyau minimal vs budget `90,000` o ; `333,313` o macOS / `342,277` o Ubuntu CI sonde complète vs budget `360,000` o via `./scripts/verify-wasm.sh`).
- **Conformité aux standards :** Vérifiée mécaniquement hors ligne sur les suites officielles Unicode MessageFormat 2.0 WG (`LDML48.2`, **461/461** = **100,0 %**, `0` exclusion), Unicode 18.0.0 `NormalizationTest.txt` NFC (**1,452/1,452** dans `blood test`, `20,171/20,171` complète), Unicode CLDR v48 (`48.2.3` / `release-48-2` : **6,153/6,153** cardinaux, **1,174/1,174** ordinaux, **441/441** plages plurielles, **166/166** devises ISO 4217, **37/37** symboles numériques de base, **452/452** `likelySubtags` de base), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) et CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted dans `blood test`, `434,107/434,107` complet) ; voir [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Sécurité et limites anti-DoS :** Applique des plafonds stricts de taille d'entrée, profondeur d'imbrication, branches, déclarations, clés de catalogue, TMS/codegen, `MAX_DATA_BLOB_BYTES` et `capacity_bytes` de `std.SecureMap` avec une arithmétique protégée contre les dépassements (`a > limit || b > limit - a`), un parseur XLIFF 2.0 immunisé contre XXE et des garde-fous durcis dans les paquets compagnons (y compris `localized_alert`/`localizer_alert` conformes à `ui.Window.show_alert`) ; vérifié sur **35/35** fuzzers VM de 10 s/cible (`837,930` cas, `0` piège), `229/229` tests dev, `194/194` `--release --guard` / `--asan` / `--ubsan`, `29` gardes `@budget(max_heap_allocs: 0)`, `752/752` éléments `pub` + `708/708` champs/variantes/opérations (`scripts/arch_docs.py`) et `35/35` tests de capteurs ; voir [SECURITY.md](../../SECURITY.md).
- **Documentation et suite de vérification :** Consultez [docs/GUIDE.md](../GUIDE.md) et [docs/ARCHITECTURE.md](../ARCHITECTURE.md), ou reproduisez localement :

```sh
./scripts/gate.sh                      # Porte en 8 étapes : harness, architecture, capteurs, cldrgen+conformancegen --check, check, lint --dead + lexicon, arch_docs, test, guard, 12 exemples + BDAT core/full/subset E2E, codegen, double wasm32 0 import
blood test --fuzz 10s --tag fuzz       # Fuzzing VM guidé par couverture sur 35 cibles
blood test --asan --skip-tag fuzz      # Suite native AddressSanitizer (194/194)
blood test --ubsan --skip-tag fuzz     # Suite native UndefinedBehaviorSanitizer (194/194)
blood bench --samples 10               # Microbenchmarks statistiques (-O3, 31 benchmarks)
```

---

<a id="roadmap"></a>
## Stabilité et feuille de route (`v1.3.1`)

`blood-i18n` `v1.3.1` ajoute une validation durcie des hôtes d'URL dans `scripts/markdown_links.py` (`35/35` tests de capteurs, résolvant CodeQL CWE-20) sur la prise en charge complète de **Blood `0.0.28`** (100 % rétrocompatible SemVer avec `v1.0.0`--`v1.3.0`) : paramètres par défaut sur les opérations de `service` (`Localizer`, `localizer_*`, `Translator` et `DataProvider`), constructeurs purs `caps: []` d'`ui.Alert` localisée durcie dans `i18n.ui`, et consolidation intégrale d'Unicode 18.0.0 UAX #15 sur `std.text` supprimant `30,069` o de tables dupliquées tout en accélérant `normalize_nfc_into` de **3,34x** (`900.3 ns`) et en réduisant le WASM 0 import à **`73,188` o** macOS / **`75,669` o** Linux (noyau minimal) et **`333,313` o** macOS / **`342,277` o** Linux (complet, `17,723` o de marge Linux), avec **461/461 (100,0 %, `0` exclusion)** sur MF2 WG, la publication déterministe de `.bdat` + `SHA256SUMS.txt` sur GitHub Releases, `752/752` éléments `pub` + `708/708` champs/variantes/opérations (`scripts/arch_docs.py`), `0` alerte `lexicon: true` et `--dead`, `35/35` cibles de fuzzing et 4 ponts compagnons durcis (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`), tout en maintenant le noyau `pkg/i18n` strictement `caps: []`.

> [!NOTE]
> **Engagement de stabilité SemVer `1.0.0` :** Les APIs publiques de `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` et `i18n.tui` suivent [Semantic Versioning](https://semver.org/) sur toute la branche `1.x`, tandis que la version du compilateur suit les sorties amont de Blood `0.0.x`. Voir [docs/ROADMAP.md](../ROADMAP.md) pour la direction post-`1.0`.

---

<a id="license"></a>
## Contribution et licence

Les contributions sont les bienvenues. Merci de lire [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) et [CHANGELOG.md](../../CHANGELOG.md) avant d'ouvrir une pull request.

Si `blood-i18n` vous aide dans votre projet Blood, pensez à ajouter une étoile au dépôt ou à [parrainer le développement sur GitHub](https://github.com/sponsors/FernandoX7).

Distribué sous [licence MIT](../../LICENSE).
