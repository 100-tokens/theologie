# Corpus magistériel central sous sources/magistere/

Les sources magistérielles étaient dispersées sur trois strates sans règle écrite (`sources/` racine, `05-sources/` par module, `textes-sources/` par analyse), avec des doublons (Vatican II français en 3-4 exemplaires, Trente latin en double) et des rangements contre-intuitifs (les latins anti-modernistes sous `neo-modernisme/`, le corpus latin Vatican II sous un dossier d'analyse). Décision (2026-07-10) : `sources/magistere/` devient l'unique lieu de stockage des textes magistériels de référence (langue de travail et traduction de travail, manifests SHA256) ; les `05-sources/` des modules deviennent de purs manifests de renvoi vers le corpus central ; les corpus-objets massifs (homélies, catéchèses, CEF…) restent sous leurs dossiers d'analyses avec manifest obligatoire ; les modules thématiques sont normalisés sur les rangs 01-magistere / 02-doctrine / 03-matrice / 04-analyses / 05-sources.

## Considered Options

Normalisation modérée (règle des trois strates + renvois croisés, sans déplacement) et statu quo à renvois seuls, écartés parce que la dispersion signalée par le propriétaire du projet aurait persisté et se serait aggravée à chaque nouveau corpus.

## Consequences

Migration importante exécutée sous git avec table de correspondance anciens → nouveaux chemins ; les scripts `tools/*.py` et les renvois d'`AGENTS.md` et des skills doivent être mis à jour dans la même phase.
