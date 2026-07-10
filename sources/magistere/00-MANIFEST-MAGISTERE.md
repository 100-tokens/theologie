# Corpus magistériel central — manifest

Créé le 2026-07-10 (migration ADR-0003). Unique lieu de stockage des textes magistériels de référence du projet : langue de référence d'abord, traductions de travail ensuite. Les modules thématiques (`modernisme/`, `liberalisme/`, `neo-modernisme/`) y renvoient depuis leurs `05-sources/` ; les corpus-objets massifs (homélies, catéchèses, CEF…) restent sous les dossiers d'analyses avec leur propre manifest.

## Structure

```
sources/magistere/
├── 00-MANIFEST-MAGISTERE.md          # ce fichier
├── vatican2/                          # concile Vatican II (16 documents)
│   ├── langue-reference-latin/        # 16 textes latins (vatican.va), langue de référence
│   ├── traduction-travail-fr/         # 16 traductions françaises vatican.va (suffixe _fr)
│   ├── html-vatican-va-lt/            # archives HTML latines brutes
│   ├── html-vatican-va-fr/            # archives HTML françaises brutes
│   ├── LANGUES-REFERENCE-VATICAN2.md  # table latin/français par document
│   └── ANNOTATIONS-ET-CORRECTIFS-VATICAN2-SOURCES.md  # correctifs, SHA256
└── preconciliaire/                    # magistère antérieur au 11 octobre 1962
    ├── langue-reference-latin/        # 13 textes latins (Dei Filius 1870 → Sempiternus Rex 1951)
    ├── traduction-travail-fr/         # Pascendi, Lamentabili, Sacrorum Antistitum (français)
    ├── html-vatican-va-la/            # archives HTML latines brutes
    ├── pdf-ass-officiel/              # Acta Sanctae Sedis océrisés (ASS 40, 1907)
    ├── pdf-aas-officiel/              # Acta Apostolicae Sedis océrisés (AAS 35 1943, AAS 43 1951)
    └── pdf-dco-latin/                 # Documenta Catholica Omnia (contrôle)
```

## Manifests de détail

- `vatican2/LANGUES-REFERENCE-VATICAN2.md` — les 16 documents de Vatican II, langues et provenances.
- `vatican2/ANNOTATIONS-ET-CORRECTIFS-VATICAN2-SOURCES.md` — correctifs et empreintes SHA256.
- `neo-modernisme/05-sources/00-MANIFEST-SOURCES-LATINES-NEO-MODERNISME.md` — provenances détaillées des 13 latins préconciliaires (constitué le 2026-07-09, chemins repointés vers ce corpus).
- `modernisme/05-sources/00-RENVOI-SOURCES-CENTRALES.md` — vue du module modernisme.
- `liberalisme/05-sources/00-MANIFEST-SOURCES-NORMATIVES-LIBERALISME.md` — sources normatives libéralisme (P0/P1, borne du 11 octobre 1962) ; textes à rapatrier ici (dossier `preconciliaire/`).

## Corpus conciliaire pré-Vatican II

Les 20 conciles œcuméniques antérieurs (latin, DCO) restent sous `sources/conciles-oecumeniques/` avec leur manifest SHA256 (`00-MANIFEST-CONCILES-LATIN.md`).

## Règles

1. Toute addition passe par ce manifest ou un manifest de détail : document, date, langue de référence, provenance, statut, empreinte quand utile.
2. Langue de référence d'abord (`vatican.va`, AAS/ASS, éditions critiques) ; DCO en contrôle ou secours, statut noté (AGENTS.md § Conciles).
3. Les traductions de travail portent un suffixe de langue (`_fr`) ou un nom explicite ; jamais décisives quand la langue de référence est disponible.
4. Pas de doublon : un texte vit ici une seule fois ; les modules et analyses pointent vers lui.
