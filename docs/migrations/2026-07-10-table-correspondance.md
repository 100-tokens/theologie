# Migration d'arborescence du 2026-07-10 — table de correspondance

Décision : ADR-0003. Exécutée sous git (commits « Phase 1 » et « Phase 3 »). Les références internes du dépôt (fiches, manifests, skills, scripts) ont été réécrites vers les nouveaux chemins ; les fiches antérieures restent par ailleurs en l'état (ADR-0004).

## Corpus magistériel central

| Ancien chemin | Nouveau chemin |
|---|---|
| `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/` | `sources/magistere/vatican2/langue-reference-latin/` |
| `modernisme/06-analyse-vatican2/textes-sources/traduction-travail-fr/` | `sources/magistere/vatican2/traduction-travail-fr/` |
| `modernisme/06-analyse-vatican2/textes-sources/textes-integraux/` | supprimé (doublon) → `sources/magistere/vatican2/traduction-travail-fr/` (fichiers `NN-x.md` → `NN-x_fr.md`) |
| `modernisme/06-analyse-vatican2/textes-sources/html-vatican-va-fr/` | `sources/magistere/vatican2/html-vatican-va-fr/` |
| `modernisme/06-analyse-vatican2/textes-sources/html-vatican-va/` | supprimé (identique octet à octet à `html-vatican-va-fr/`, Phase 1) |
| `modernisme/06-analyse-vatican2/textes-sources/html-vatican-va-lt/` | `sources/magistere/vatican2/html-vatican-va-lt/` |
| `modernisme/06-analyse-vatican2/textes-sources/LANGUES-REFERENCE-VATICAN2.md` | `sources/magistere/vatican2/LANGUES-REFERENCE-VATICAN2.md` |
| `modernisme/06-analyse-vatican2/textes-sources/ANNOTATIONS-ET-CORRECTIFS-VATICAN2-SOURCES.md` | `sources/magistere/vatican2/ANNOTATIONS-ET-CORRECTIFS-VATICAN2-SOURCES.md` |
| `neo-modernisme/05-sources/langue-reference-latin/` | `sources/magistere/preconciliaire/langue-reference-latin/` |
| `neo-modernisme/05-sources/html-vatican-va-la/` | `sources/magistere/preconciliaire/html-vatican-va-la/` |
| `neo-modernisme/05-sources/pdf-aas-officiel/` | `sources/magistere/preconciliaire/pdf-aas-officiel/` |
| `neo-modernisme/05-sources/pdf-ass-officiel/` | `sources/magistere/preconciliaire/pdf-ass-officiel/` |
| `neo-modernisme/05-sources/pdf-dco-latin/` | `sources/magistere/preconciliaire/pdf-dco-latin/` |
| `modernisme/05-sources/pascendi-1907-texte-integral.md` | `sources/magistere/preconciliaire/traduction-travail-fr/pascendi-1907-texte-integral.md` |
| `modernisme/05-sources/lamentabili-1907-texte-integral.md` | `sources/magistere/preconciliaire/traduction-travail-fr/lamentabili-1907-texte-integral.md` |
| `modernisme/05-sources/sacrorum-antistitum-1910-texte-integral.md` | `sources/magistere/preconciliaire/traduction-travail-fr/sacrorum-antistitum-1910-texte-integral.md` |

## Module modernisme (rangs 06–10 → 04-analyses)

| Ancien chemin | Nouveau chemin |
|---|---|
| `modernisme/06-analyse-vatican2/` | `modernisme/04-analyses/vatican2/` |
| `modernisme/07-analyse-magistere-post-V2/` | `modernisme/04-analyses/magistere-post-vatican2/` |
| `modernisme/08-analyses-ponctuelles/` | `modernisme/04-analyses/ponctuelles/` |
| `modernisme/09-analyse-concile-trente/` | `modernisme/04-analyses/trente/` |
| `modernisme/10-analyse-vatican1/` | `modernisme/04-analyses/vatican1/` |

## Communication et dossiers transverses

| Ancien chemin | Nouveau chemin |
|---|---|
| `tiktok/` | `communication/` |
| `modernisme/04-vulgarisation/synthese-live-tiktok.md` | `communication/vulgarisation/synthese-live-tiktok.md` |
| `modernisme/04-vulgarisation/script-tiktok-notation-magistere-post-V2.md` | `communication/vulgarisation/script-tiktok-notation-magistere-post-vatican2.md` |
| `sources/youtube/syT5fE2BY5s/recherche-fsspx-vatican2/` | `dossiers/fsspx-vatican2/` |
| `critique-fsspx-vatican2/` (vide) | supprimé (Phase 1) — remplacé par `dossiers/fsspx-vatican2/` |

## Suppressions de doublons (Phase 1, SHA256 vérifiés)

| Fichier supprimé | Référence conservée |
|---|---|
| `modernisme/09-analyse-concile-trente/textes-sources/latin-{canones-et-decreta,documenta}-dco.{txt,pdf,doc}` | `sources/conciles-oecumeniques/` (voir `modernisme/04-analyses/trente/textes-sources/00-RENVOI-LATIN-DCO.md`) |

## Purification de sources/ (2026-07-10, seconde vague)

Règle actée : `sources/` est réservé au magistère. Corpus d'étude non magistériels déplacés vers `dossiers/` :

| Ancien chemin | Nouveau chemin |
|---|---|
| `sources/regard-theologique-blog/` | `dossiers/regard-theologique-blog/` |
| `sources/weigel-pour-la-sanctification-du-monde/` | `dossiers/weigel-pour-la-sanctification-du-monde/` |
| `sources/youtube/syT5fE2BY5s/` | `dossiers/fsspx-vatican2/debat-youtube/` |

## Recentrage académique (2026-07-10, troisième vague)

`communication/` (ex-tiktok + vulgarisation) et `dossiers/` (chantier du débat FSSPX, corpus blog, Weigel) ont été **retirés du projet** — dépôt, historique et disque — le périmètre étant restreint aux seuls sujets académiques (analyses doctrinales par matrices, tensions, corpus magistériel). Les chemins `tiktok/`, `communication/`, `modernisme/04-vulgarisation/`, `dossiers/`, `sources/youtube/`, `sources/regard-theologique-blog/`, `sources/weigel-pour-la-sanctification-du-monde/` et `critique-fsspx-vatican2/` mentionnés plus haut n'existent plus ; les archives privées antérieures à la publication en conservent trace localement.
