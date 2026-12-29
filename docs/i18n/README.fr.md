<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Emblème blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internationalisation et Unicode MessageFormat 2.0 en Blood pur pour natif et WebAssembly</b><br>
  <i>Zéro FFI · Zéro <code>std.Unsafe</code> · <code>caps: []</code> · Decimal exact 96 bits · CLDR v48 · MF2 WG 450/450 · Pluriels 10,9 ns</i>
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
    <td align="center" width="25%"><b>0 import WASM</b><br><sub><code>350,122</code> o / budget <code>360,000</code> o</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 cardinaux · 108 ordinaux · 166 devises</sub></td>
    <td align="center" width="25%"><b>MF2 WG · 450/450</b><br><sub>LDML Partie 9 · BiDi auto &lt;bdi&gt;</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>) est une bibliothèque d'internationalisation autonome pour Blood <code>0.0.26</code>. Elle réunit balises BCP 47 inline <code>Copy</code>, détection et isolation BiDi Unicode 18.0.0, données CLDR v48 hors ligne épinglées SHA-256 avec <code>service i18n.DataProvider</code> enfichable, Unicode MessageFormat 2.0 complet (LDML Partie 9) avec <code>service i18n.Mf2Functions</code>, <code>CompiledCatalog</code> précompilé, effet algébrique pur <code>service i18n.Localizer</code>, pseudolocalisation et rendu HTML protégé contre XSS dans un paquet <code>caps: []</code> borné et durci contre HashDoS.</sub></p>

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
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v0.4.1" }
        }
    ]
}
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
| **Données CLDR v48 et `DataProvider`** | Tables CLDR `48.2.3` hors ligne épinglées SHA-256 (cœur léger `BakedProvider` + packs binaires `.bdat` v1 sans copie `BlobProvider.from_bytes`) et `service i18n.DataProvider` pur (`caps: []`). | `data/provider.blood`, `data/blob.blood`, `data/cldr_*.blood` |
| **BCP 47, RTL et BiDi** | Sous-balises inline `Copy` (`Language`, `Script`, `Region`), extensions `-u-` canoniques (`ca`, `co`, `hc`, `ms`, `nu`), chaînes de repli `NonEmptyVec`, sous-balises probables et alias CLDR, RTL 37 écritures, `TextDirection.detect` Unicode 18.0.0 sans allocation. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **Négociation HTTP et POSIX** | Analyseur borné `Accept-Language` RFC 9110 (`q` en millièmes exacts, exclusions `;q=0`), recherche et filtrage RFC 4647, détection `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **Pluriels CLDR à 6 formes et plages** | Règles exactes cardinales (224 langues), ordinales (108 langues) et plages plurielles (91 langues) sur `Zero`, `One`, `Two`, `Few`, `Many`, `Other` à partir de `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **MF2 complet, IR compilé et `<bdi>` HTML** | LDML Partie 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, `:ns:func` personnalisées (`FunctionRegistry` et `service Mf2Functions`), `@attr`, `FormatResult` diagnostique, isolation auto `FSI`..`PDI` et `<bdi>`, `CompiledMessage` précompilé, `html.Html` sûr contre XSS (17 balises autorisées). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Nombres exacts et 166 devises** | Formatage `decimal.Decimal` 96 bits (groupement occidental `3,3` et indien `3,2`), 5 systèmes numériques (`latn`, `arab`, `arabext`, `deva`, `beng`), `*_into` sans allocation et `parse_decimal`, les 166 devises actives ISO 4217 + 255 régions par défaut, styles `Standard` et `Accounting`. | `number/number.blood`, `number/number_parse.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **Unités, dates, listes et noms** | Octets SI/IEC, `MP`, `px`, `ms`, `dB`, dates civiles `std.time` avec `CalendarForm` (`Format` vs `Standalone`), `RelativeStyle.Auto`, listes CLDR, `Intl.DisplayNames` (`language`, `script`, `region`, `currency`). | `units.blood`, `datetime/datetime*.blood`, `datetime/relative_time.blood`, `list.blood`, `display_names.blood` |
| **`Localizer`, `Catalog` et Audit v2** | Effet pur `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` avec budget `capacity_bytes`, `CompiledCatalog`, `Translator` sans clonage et `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, JSON et SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |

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

---

<a id="benchmarks"></a>
## Performances mesurées

Mesuré sur Apple Silicon (`blood bench --samples 5`, Blood `0.0.26`, `-O3`) :

| Benchmark | Charge | Médiane (ns/iter) | p95 (ns/iter) | RSS max |
|---|---|---:|---:|---:|
| `i18n.bench_plural_cardinal` | Pluriels cardinaux polonais + russe + français (0 alloc) | `10.85` | `11.30` | `2.4 MiB` |
| `i18n.bench_plural_arabic_slovenian` | Pluriels à 6 formes arabe + slovène + lituanien (0 alloc) | `11.26` | `11.69` | `2.4 MiB` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` pluriel + plage + devise + mois | `20.35` | `20.53` | `2.5 MiB` |
| `i18n.bench_text_direction_detect` | `TextDirection.detect` Unicode 18.0.0 UAX #9 P2/P3 (0 alloc) | `27.17` | `28.98` | `2.3 MiB` |
| `i18n.bench_format_number_indian` | `format_decimal_into` groupement indien `3,2` (0 alloc) | `31.82` | `33.09` | `2.5 MiB` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` `Decimal` ISO 4217 (0 alloc) | `36.98` | `37.39` | `2.5 MiB` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` sur `"1.234.567,89"` en `de-DE` (0 alloc) | `38.01` | `39.19` | `2.5 MiB` |
| `i18n.bench_parse_decimal_arab` | Normalisation chiffres arabes (`ar-SA`) + `parse_decimal` | `43.25` | `43.32` | `2.5 MiB` |
| `i18n.bench_compiled_message_plural_html` | Pluriel ICU1 précompilé + HTML `*_into` sûr contre XSS (0 alloc) | `66.38` | `72.60` | `2.6 MiB` |
| `i18n.bench_locale_parse` | Canonisation de 3 balises BCP 47 (sous-balises `Copy`) | `71.59` | `72.98` | `2.4 MiB` |
| `i18n.bench_translator_from_compiled` | `Translator.from_compiled` sans clonage + `html_into` | `92.29` | `93.00` | `2.7 MiB` |
| `i18n.bench_compiled_mf2_datetime_bidi` | MF2 `:datetime` précompilé + `<bdi>` automatique `html_into` | `141.1` | `142.7` | `2.7 MiB` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `145.3` | `147.0` | `2.7 MiB` |
| `i18n.bench_compiled_mf2_match_markup` | MF2 précompilé `.input` + `.match` + `{#bold}` + `:bytes` | `146.6` | `150.3` | `2.7 MiB` |
| `i18n.bench_compiled_catalog_format_into` | Repli `CompiledCatalog` (`es-MX` vers `es`) + `html_into` | `147.3` | `148.6` | `2.7 MiB` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` à 5 entrées sur 15 langues | `285.0` | `298.3` | `2.5 MiB` |
| `i18n.bench_format_message_plural_html` | Pluriel ICU1 interprété + `html.Html` protégé XSS | `309.7` | `315.7` | `2.6 MiB` |
| `i18n.bench_catalog_from_json` | Analyse JSON imbriqué et mise à plat `SecureMap` | `424.6` | `429.2` | `2.5 MiB` |
| `i18n.bench_mf2_match_markup` | MF2 interprété `.input` + `.match` + `{#bold}` + `:bytes` | `1,156.3` | `1,228.0` | `2.8 MiB` |

---

<a id="used-in-production"></a>
## En production

[**Tiny Blood**](https://tinyblood.com/) utilise `blood-i18n` en production pour propulser un studio de compression d'images et un outil CLI sans stockage et respectueux de la vie privée dans **15 langues** et **180 routes HTML rendues côté serveur**, gérant la négociation HTTP `Accept-Language`, les messages d'erreur d'API localisés, les dictionnaires clients, les pluriels CLDR ainsi que le formatage d'octets, de nombres et de devises depuis une seule base de code en Blood pur.

---

<a id="compatibility"></a>
## Compatibilité et vérification

- **Chaîne d'outils et cibles :** Conçu pour Blood `0.0.26` ; vérifié en natif sur macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), sur la VM Blood et vérifié mécaniquement sans aucun import vers `wasm32-unknown-unknown` (`350,122` o / budget de `360,000` o via `./scripts/verify-wasm.sh`).
- **Conformité aux standards :** Vérifié mécaniquement hors ligne sur les suites officielles Unicode MF2 WG (`LDML48.2`, **450/450** tests hors NFC réussis ; 11 cas NFC documentés) et Unicode CLDR v48 (`48.2.3` / `release-48-2` : **6,153/6,153** cardinaux, **1,174/1,174** ordinaux, **441/441** plages plurielles, **166/166** devises ISO 4217, **37/37** symboles numériques de base, **452/452** `likelySubtags` de base) ; voir [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Sécurité et bornes DoS :** Applique des plafonds stricts de taille d'entrée, de profondeur d'imbrication, de branches, de déclarations, de clés de catalogue, `MAX_DATA_BLOB_BYTES` et de `capacity_bytes` `std.SecureMap` via une arithmétique protégée contre les débordements (`a > limit || b > limit - a`) ; voir [SECURITY.md](../../SECURITY.md).
- **Suite de vérification :**

```sh
./scripts/gate.sh                      # Harnais, architecture, capteurs, cldrgen+conformancegen --check, check, lint --dead + lexicon, test, guard, 7 exemples, wasm32 0 import
blood test --fuzz 10s --tag fuzz       # Fuzzing VM guidé par couverture sur 16 cibles
blood test --asan --skip-tag fuzz      # Suite AddressSanitizer native
blood bench --samples 5                # Microbenchmarks statistiques (-O3)
```

---

<a id="roadmap"></a>
## Feuille de route et statut pré-1.0

`blood-i18n` évolue activement pour atteindre le niveau d'un **paquet officiel de premier plan `pkg/i18n` pour Blood** (`v1.0.0`) : dans le prolongement du pipeline CLDR v48 hors ligne, de `service i18n.DataProvider`, de la conformité complète Unicode MF2 et de l'isolation BiDi automatique introduits en `v0.4.0`, les prochaines versions ajouteront le formatage universel `MeasureUnit` et de plages CLDR, la collation Unicode UCA, la génération de code sûre à la compilation (`i18n.gen`) et les passerelles écosystème (`i18n.http`, `i18n.time`, `i18n.ui`, `i18n.tui`).

> [!NOTE]
> Blood (`0.0.x`) et `blood-i18n` (`0.x`) sont tous deux en phase pré-1.0 et évoluent rapidement. Les prochaines versions mineures peuvent introduire des changements cassants d'API sur la route vers `v1.0.0`. Consultez le plan détaillé dans [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Contributions et licence

Les contributions sont les bienvenues. Veuillez lire [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) et [CHANGELOG.md](../../CHANGELOG.md) avant d'ouvrir une pull request.

Si `blood-i18n` aide votre projet Blood, pensez à ajouter une étoile au dépôt ou à [sponsoriser le développement sur GitHub](https://github.com/sponsors/FernandoX7).

Distribué sous [licence MIT](../../LICENSE).
