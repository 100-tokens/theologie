# Projet théologie — index racine

Dossier académique d'analyse doctrinale catholique : analyser Vatican II et le magistère postérieur à la lumière du magistère antérieur au concile, au moyen de matrices locales explicites, sous un régime de neutralité probatoire stricte. Règles permanentes : `AGENTS.md`. Glossaire : `CONTEXT.md`. Décisions structurantes : `docs/adr/`.

## Modules thématiques (structure commune 01→05)

| Module | Matière | Matrice | Corpus normatif clos |
|---|---|---|---|
| `modernisme/` | Système condamné par *Pascendi* (1907) | `03-matrice/matrice-evaluation.md` (C1–C14) | 1864 → 1950 |
| `liberalisme/` | Libéralisme, liberté religieuse, Église-État | `03-matrice/matrice-evaluation-liberalisme.md` (L1–L12) | 1832 → 11 octobre 1962 |
| `neo-modernisme/` | Nouvelle théologie visée par *Humani Generis* (1950) | `03-matrice/matrice-evaluation-neo-modernisme.md` (N1–N14) | → 11 octobre 1962 |

Rangs communs : `01-magistere/` (base normative), `02-doctrine/` (synthèses), `03-matrice/` (référentiel de cotation), `04-analyses/` (toutes les analyses, par chantier), `05-sources/` (manifests de renvoi vers le corpus central).

## Sources

- `sources/magistere/` — **corpus magistériel central** : textes de référence (latin) et traductions de travail. Manifest : `sources/magistere/00-MANIFEST-MAGISTERE.md`.
- `sources/conciles-oecumeniques/` — les 20 conciles pré-Vatican II en latin (DCO), manifest SHA256.

Règle (2026-07-10) : `sources/` ne contient que du magistère. Les corpus d'étude non magistériels (blog, ouvrages, débats) vivent sous `dossiers/`.

## Autres chantiers

- `theologie-tensions/` — fiches de tensions doctrinales (protocole `developper-tension-theologique`).
- `dossiers/` — chantiers et corpus d'étude par objet (`fsspx-vatican2/` avec le débat YouTube, `regard-theologique-blog/`, `weigel-pour-la-sanctification-du-monde/`).
- `communication/` — préparation de contenus courts (TikTok, live) ; jamais de sources primaires.
- `skills/` — protocoles d'analyse locaux (analyse-modernisme, analyse-liberalisme, analyse-neo-modernisme, developper-tension-theologique).
- `tools/` — scripts Python de constitution de corpus (`tools/README.md`).
- `docs/adr/` — décisions d'architecture ; `docs/migrations/` — tables de correspondance des migrations.

## Conventions

1. Rangs de module : `01-magistere`, `02-doctrine`, `03-matrice`, `04-analyses`, `05-sources`, identiques dans tous les modules.
2. Préfixes : `00-` = index, méthodologie ou manifest ; `fiche-NN-` = fiches individuelles ordonnées ; `99X-` = documents de niveau corpus, lettre séquentielle locale au dossier.
3. « vatican2 » désigne le concile ; « v2 » minuscule en fin de nom désigne une version. Ne plus employer « V2 » seul.
4. Manifest obligatoire pour tout corpus (sources ou analyses) : document, date, langue, provenance, statut.
5. Fichiers temporaires interdits hors d'un `tmp/` ignoré par git.
6. Un texte source vit une seule fois, dans `sources/` ; modules et analyses pointent vers lui.

## Journal

- 2026-07-09 : corpus conciliaire latin constitué ; sources latines néo-modernisme récupérées.
- 2026-07-10 : campagne d'uniformisation (ADR-0001 à 0004) — régime anti-biais unique, néo-modernisme intégré, bornes des corpus fixées, migration d'arborescence (`docs/migrations/2026-07-10-table-correspondance.md`), mise sous git.
