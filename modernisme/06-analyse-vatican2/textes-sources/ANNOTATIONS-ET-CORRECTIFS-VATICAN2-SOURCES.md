# Corpus Vatican II - annotations et correctifs des sources

Date : 2026-07-09

Objet : appareil de controle pour les 16 textes de Vatican II recuperes depuis vatican.va.

## 1. Regles

- La langue de reference du corpus Vatican II est le latin (`lt`).
- Les fichiers francais sont des traductions de travail.
- Les citations decisives doivent etre verifiees dans le fichier latin et, en cas de doute, dans le HTML brut archive.
- Les conversions Markdown corrigent seulement l'encodage, les espaces insécables et le bruit de navigation ; elles ne modifient pas le texte doctrinal.
- Les notes officielles detectees par conversion sont conservees autant que possible ; le HTML brut fait foi pour les appels de notes et les liens.

## 2. Correctifs appliques

| Correctif | Portee | Nature |
|---|---|---|
| Encodage | Tous les HTML Vatican | Decodage UTF-8/ISO-8859-1 selon page source |
| Espaces | Tous les Markdown | Remplacement des espaces insecables par espaces ordinaires |
| Navigation | Tous les Markdown | Suppression des queues de page non documentaires quand detectees |
| Markdown | Tous les Markdown | Conversion via pandoc `html -> gfm+footnotes` |
| Texte doctrinal | Aucun | Pas d'emendation textuelle manuelle |

## 3. Etat par document

| N | Code | Titre | Latin ref | FR travail | Notes latin detectees | HTML latin SHA256 |
|---:|---|---|---|---|---:|---|
| 01 | SC | Sacrosanctum Concilium | `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/01-sacrosanctum-concilium_lt.md` | `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/01-sacrosanctum-concilium_fr.md` | 42 | `a0e7f540d4e5...` |
| 02 | IM | Inter Mirifica | `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/02-inter-mirifica_lt.md` | `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/02-inter-mirifica_fr.md` | 1 | `b75d522bfcb4...` |
| 03 | LG | Lumen Gentium | `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/03-lumen-gentium_lt.md` | `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/03-lumen-gentium_fr.md` | 197 | `0a828abb4be1...` |
| 04 | OE | Orientalium Ecclesiarum | `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/04-orientalium-ecclesiarum_lt.md` | `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/04-orientalium-ecclesiarum_fr.md` | 35 | `63f68901d634...` |
| 05 | UR | Unitatis Redintegratio | `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/05-unitatis-redintegratio_lt.md` | `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/05-unitatis-redintegratio_fr.md` | 28 | `62752308923a...` |
| 06 | CD | Christus Dominus | `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/06-christus-dominus_lt.md` | `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/06-christus-dominus_fr.md` | 38 | `4c5ee9b75b6b...` |
| 07 | PC | Perfectae Caritatis | `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/07-perfectae-caritatis_lt.md` | `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/07-perfectae-caritatis_fr.md` | 1 | `83ab4ab6d80b...` |
| 08 | OT | Optatam Totius | `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/08-optatam-totius_lt.md` | `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/08-optatam-totius_fr.md` | 48 | `17da6efb97b9...` |
| 09 | GE | Gravissimum Educationis | `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/09-gravissimum-educationis_lt.md` | `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/09-gravissimum-educationis_fr.md` | 35 | `55ae87de007a...` |
| 10 | NA | Nostra Aetate | `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/10-nostra-aetate_lt.md` | `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/10-nostra-aetate_fr.md` | 15 | `1c8cae6653f2...` |
| 11 | DV | Dei Verbum | `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/11-dei-verbum_lt.md` | `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/11-dei-verbum_fr.md` | 43 | `164f55e1a751...` |
| 12 | AA | Apostolicam Actuositatem | `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/12-apostolicam-actuositatem_lt.md` | `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/12-apostolicam-actuositatem_fr.md` | 52 | `62d8cb3eb52c...` |
| 13 | DH | Dignitatis Humanae | `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/13-dignitatis-humanae_lt.md` | `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/13-dignitatis-humanae_fr.md` | 39 | `1e87183e8fa2...` |
| 14 | AG | Ad Gentes | `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/14-ad-gentes_lt.md` | `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/14-ad-gentes_fr.md` | 176 | `e2a7e4b20117...` |
| 15 | PO | Presbyterorum Ordinis | `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/15-presbyterorum-ordinis_lt.md` | `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/15-presbyterorum-ordinis_fr.md` | 160 | `cd0e9d19be74...` |
| 16 | GS | Gaudium et Spes | `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/16-gaudium-et-spes_lt.md` | `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/16-gaudium-et-spes_fr.md` | 175 | `bc2b1022686f...` |

## 4. Points de vigilance

- Le compteur de notes est un controle technique, pas une garantie philologique exhaustive.
- Les fichiers Markdown servent a la lecture et a la recherche plein texte.
- Le HTML officiel archive est conserve pour verifier les notes, appels, titres et ruptures de paragraphes.
- Toute correction manuelle future doit etre ajoutee dans cette page avec date, fichier, passage, ancien et nouveau libelle.
