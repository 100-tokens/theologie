# tools/ — scripts de constitution de corpus

Scripts Python one-shot (déjà exécutés pour la plupart) qui téléchargent des textes depuis leurs sources officielles et génèrent fichiers locaux, fiches et manifests. **Tous s'exécutent depuis la racine du projet** (`la racine du projet`) : les chemins sont relatifs à la racine.

> Migration du 2026-07-10 (ADR-0003) : les constantes de chemins ont été repointées vers la nouvelle arborescence (`modernisme/04-analyses/`, `sources/magistere/`). Avant toute ré-exécution, vérifier les chemins cibles et le manifest concerné.

| Script | Rôle | Cible |
|---|---|---|
| `collect_ecumenical_councils_latin.py` | Corpus latin des conciles œcuméniques depuis DCO | `sources/conciles-oecumeniques/` |
| `build_vatican2_reference_sources.py` | Sources de référence Vatican II (latin + français, vatican.va) | `sources/magistere/vatican2/` |
| `build_vatican2_full_corpus.py` | Corpus Vatican II complet (HTML + textes) | `sources/magistere/vatican2/` |
| `build_vatican2_missing_short_fiches.py` | Fiches courtes de complément du cycle Vatican II | `modernisme/04-analyses/vatican2/` |
| `build_papal_modernism_cycle.py` | Cycle générique papes préconciliaires (Pie IX → Pie XII) | `modernisme/04-analyses/ponctuelles/<pape>/` |
| `build_benedict_xvi_homilies_cycle.py` | Corpus homélies Benoît XVI (vatican.va) | `modernisme/04-analyses/ponctuelles/benoit-xvi-homelies/` |
| `build_francis_homilies_cycle.py` | Corpus homélies François (vatican.va) | `modernisme/04-analyses/ponctuelles/francois-homelies/` |
| `build_leo_xiv_homilies_cycle.py` | Corpus homélies Léon XIV (vatican.va) | `modernisme/04-analyses/ponctuelles/leon-xiv-homelies/` |
| `build_leo_xiv_vatican2_catecheses.py` | Catéchèses Léon XIV sur Vatican II | `modernisme/04-analyses/ponctuelles/leon-xiv-catecheses-vatican2/` |
| `build_france_church_cef_cycle.py` | Textes et déclarations CEF (eglise.catholique.fr) | `modernisme/04-analyses/ponctuelles/eglise-france-cef/` |
| `build_german_church_synodalweg_cycle.py` | Documents du Synodaler Weg (synodalerweg.de) | `modernisme/04-analyses/ponctuelles/eglise-allemagne-synodaler-weg/` |

Règles : tout corpus produit doit avoir un manifest (document, date, langue, provenance, statut) ; les textes magistériels de référence vont dans `sources/magistere/` (jamais dans les dossiers d'analyses) ; respecter la priorité des sources d'`AGENTS.md` (vatican.va → AAS/ASS → éditions critiques → DCO en secours).
