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
    ├── langue-reference-latin/        # 34 textes latins (Mirari vos 1832 → Pacem in terris 1963, ce dernier hors norme ADR-0002)
    ├── langue-reference-fr/           # 3 textes français originaux (Au milieu des sollicitudes 1892, Une fois encore 1907, Notre charge apostolique 1910)
    ├── langue-reference-it/           # 3 textes italiens originaux (Non abbiamo bisogno 1931, radiomessage de Noël 1944, Ci riesce 1953)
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
- `liberalisme/05-sources/00-MANIFEST-SOURCES-NORMATIVES-LIBERALISME.md` — sources normatives libéralisme (P0/P1, borne du 11 octobre 1962) ; les 18 textes P0 puis les 9 textes P1 ont été rapatriés ici le 2026-07-10 (tables ci-dessous, dossier `preconciliaire/`).

## Documents préconciliaires rapatriés le 2026-07-10 (corpus normatif libéralisme)

### P0 rapatriés le 2026-07-10

18 textes récupérés dans leur langue de référence, vérifiés le 2026-07-10 (incipit, intégrité tête/queue, SHA256). Provenance détaillée dans l'en-tête de chaque fichier.

| Document | Date | Langue | Chemin | SHA256 | Provenance |
|---|---|---|---|---|---|
| Mirari vos | 1832-08-15 | latin | `preconciliaire/langue-reference-latin/mirari-vos-1832-la.md` | `be06643ad39463660c34f212e34392ca504505133ca5b93a6d0c01c610855ce2` | vatican.va (texte latin servi sous le chemin `/en/` ; `/la/` inexistant) |
| Singulari nos | 1834-06-25 | latin | `preconciliaire/langue-reference-latin/singulari-nos-1834-la.md` | `419b98820e85cf5ec7ece0f7fe5ce3e7c1bd57f785f42493e2b451da068ae4a8` | archive.org — Acta Gregorii Papae XVI (éd. Bernasconi), vol. I, 1901, pp. 433-434 ; latin absent de vatican.va et DCO ; OCR collationné sur les images du scan |
| Quanta cura | 1864-12-08 | latin | `preconciliaire/langue-reference-latin/quanta-cura-1864-la.md` | `deb537caa310562095002da1632f77b531e78424f2fc24ced9e419f9392a5f00` | vatican.va (HTML officiel ; Syllabus non repris, document distinct) |
| Syllabus errorum | 1864-12-08 | latin | `preconciliaire/langue-reference-latin/syllabus-errorum-1864-la.md` | `0b724805c3e0910454da213339bb909dff10ace52a293e04c1d7c2860179917c` | vatican.va — PDF ASS 3 (1867) océrisé, pp. 168-176 ; OCR reconstruit, collationné (Denzinger + images), corrections listées en tête du fichier |
| Diuturnum illud | 1881-06-29 | latin | `preconciliaire/langue-reference-latin/diuturnum-illud-1881-la.md` | `705e60e52b85125a61833f5c1e89bd6ef12dbab185f636958e803c19fa9ed826` | vatican.va (HTML officiel `/la/`) |
| Immortale Dei | 1885-11-01 | latin | `preconciliaire/langue-reference-latin/immortale-dei-1885-la.md` | `35cb6f0650c5a5e793e338234e94042138c581aff41c319d1fb91f8eebcdde24` | vatican.va (HTML officiel `/la/`) |
| Libertas praestantissimum | 1888-06-20 | latin | `preconciliaire/langue-reference-latin/libertas-praestantissimum-1888-la.md` | `69bc8140251e3005e97fcb0c54ffe202f601512212c6f94caca7986847ecc56f` | vatican.va (HTML officiel `/la/`) |
| Sapientiae christianae | 1890-01-10 | latin | `preconciliaire/langue-reference-latin/sapientiae-christianae-1890-la.md` | `ce2f55a5e8a90c781f9d9222057704146eba65ec8e262e675dbb9b89820ca8b5` | vatican.va (HTML officiel `/la/`) |
| Au milieu des sollicitudes | 1892-02-16 | français | `preconciliaire/langue-reference-fr/au-milieu-des-sollicitudes-1892-fr.md` | `8529279e938ea401ccac9655bce73bdfa055addd760a55395985d7565dc28ed7` | vatican.va (HTML officiel `/fr/`, français = langue de référence) |
| Vehementer nos | 1906-02-11 | latin | `preconciliaire/langue-reference-latin/vehementer-nos-1906-la.md` | `18f52e24ccb5c326c2f034d2d75519e8a6db16fd0b353d71d8a31e8a6217cb6f` | vatican.va (HTML officiel `/la/`) |
| Une fois encore | 1907-01-06 | français | `preconciliaire/langue-reference-fr/une-fois-encore-1907-fr.md` | `10ce3ba2c2c4d32aa47eda3b39855e0b721544b682a70276c459b0b34d52951c` | vatican.va (HTML officiel `/fr/`, français = langue de référence) |
| Notre charge apostolique | 1910-08-25 | français | `preconciliaire/langue-reference-fr/notre-charge-apostolique-1910-fr.md` | `0d6e0ed03f6826ff195e62fb143a70c19d2f4a506024303be6d2521f20e6a017` | vatican.va — PDF AAS 2 (1910) océrisé, pp. 607-633 (absent de vatican.va/content) ; transcription collationnée contre deux OCR indépendants, graphies AAS conservées |
| Quas primas | 1925-12-11 | latin | `preconciliaire/langue-reference-latin/quas-primas-1925-la.md` | `8168026c3bbfdcfa674fc10b882abdee93275a626d1836f1f56eb315ad04aa0b` | vatican.va (HTML officiel `/la/`) |
| Mortalium animos | 1928-01-06 | latin | `preconciliaire/langue-reference-latin/mortalium-animos-1928-la.md` | `620e699e05b413d846ad1b337f5c535ec94922bffab94e3f7d39476118325975` | vatican.va (HTML officiel `/la/`) |
| Divini illius magistri | 1929-12-31 | latin | `preconciliaire/langue-reference-latin/divini-illius-magistri-1929-la.md` | `bff27a13b98541156c523987a70f1e4dcc33b9edd92ee1264c31222243cca0e1` | vatican.va (HTML officiel `/la/`) |
| Casti connubii | 1930-12-31 | latin | `preconciliaire/langue-reference-latin/casti-connubii-1930-la.md` | `c4235ebf577c340557cbec57fa6d906469ce3de20bd43b597f86c9db4af4c283` | vatican.va (HTML officiel `/la/`) |
| Radiomessage de Noël 1944 (Benignitas et humanitas) | 1944-12-24 | italien | `preconciliaire/langue-reference-it/radiomessage-noel-1944-it.md` | `783b1da0a118710e5ca0a6a6f7f7278dd2cbd440598d2993ad3f402737580e2c` | vatican.va (HTML officiel `/it/`, italien = langue de référence) |
| Ci riesce | 1953-12-06 | italien | `preconciliaire/langue-reference-it/ci-riesce-1953-it.md` | `980b67133ce8cc3675c5621ed0dbdac6ede60f5bca69079a4db60715c81c5b2b` | vatican.va (HTML officiel `/it/`, italien = langue de référence) |

Rapatriements connexes du même jour, hors de ce dossier : Pastor Aeternus (Vatican I, sessio IV) extrait du document DCO « 01 Sessio Prima » → `sources/conciles-oecumeniques/latin-text/1869-1870-concilium-vaticanum-i/1869-1870_Concilium_Vaticanum_I_04_Sessio_Quarta_Pastor_Aeternus_LT.txt` (SHA256 `e81ff6ede1c1cc4e9803d030db53ea9f3e49e7931777b5870bc694e5e8bcf0cd`, manifest conciles mis à jour) ; correctifs Trente (Waterworth, Hanover) sous `modernisme/04-analyses/trente/textes-sources/`.

### P1 rapatriés le 2026-07-10

9 textes récupérés dans leur langue de référence, vérifiés le 2026-07-10 (incipit, intégrité tête/queue, SHA256). Provenance détaillée dans l'en-tête de chaque fichier. `Pacem in terris` est hors norme (ADR-0002, postérieure au 11 octobre 1962) : fait de texte, jamais source normative.

| Document | Date | Langue | Chemin | SHA256 | Provenance |
|---|---|---|---|---|---|
| Humanum genus | 1884-04-20 | latin | `preconciliaire/langue-reference-latin/humanum-genus-1884-la.md` | `cbfd641bd22f5a5ad152344e6cbc1b895f28ed3c2dcfcf62ba65c225cc2777cc` | vatican.va (HTML officiel `/la/`) |
| Rerum novarum | 1891-05-15 | latin | `preconciliaire/langue-reference-latin/rerum-novarum-1891-la.md` | `7e15eceb84aa2d71bf0e3d70ccd58bbc724912f92f91e58f1d45032b0566413a` | vatican.va (HTML officiel `/la/`) |
| Graves de communi re | 1901-01-18 | latin | `preconciliaire/langue-reference-latin/graves-de-communi-re-1901-la.md` | `d603d85911643f58240ff9b3a68517c04f96624d2653fe2bcf1f3494fb47d621` | vatican.va — PDF ASS 33 (1900-1901) océrisé, pp. 385-396 (latin absent de vatican.va/content, seules traductions EN/FR) ; OCR brut non corrigé, à collationner contre le PDF pour toute leçon décisive |
| Gravissimo officii munere | 1906-08-10 | latin | `preconciliaire/langue-reference-latin/gravissimo-officii-munere-1906-la.md` | `ff01ccc926ca8304e128618b1d855d73ca8c96cd1c1f5f039016bd823a8e5057` | vatican.va (HTML officiel `/la/`) |
| Quadragesimo anno | 1931-05-15 | latin | `preconciliaire/langue-reference-latin/quadragesimo-anno-1931-la.md` | `4df6edf1c69aacbfc1333333ee878be84abdd1a189276e37c6a74503702b8a8a` | vatican.va (HTML officiel `/la/`) |
| Non abbiamo bisogno | 1931-06-29 | italien | `preconciliaire/langue-reference-it/non-abbiamo-bisogno-1931-it.md` | `001c5d6647c1bf1f4b1da36a46e8d1d0938118550f40fc0149d5cac42107a478` | vatican.va (HTML officiel `/it/`, italien = langue de référence) |
| Acerba animi | 1932-09-29 | latin | `preconciliaire/langue-reference-latin/acerba-animi-1932-la.md` | `05702e8044301ea11f7ae700d02e52066fe835011f9b77ff894a76426fedbd42` | vatican.va (HTML officiel `/la/`) |
| Dilectissima nobis | 1933-06-03 | latin | `preconciliaire/langue-reference-latin/dilectissima-nobis-1933-la.md` | `319037391e4b13c282ae249834507cd615d62c4b57837981ac2e6cba7261db00` | vatican.va — PDF AAS 25 (1933) océrisé, pp. 261-274 (latin original en tête de l'AAS, absent de vatican.va/content) ; transcription collationnée mot à mot contre l'OCR indépendant et les images du scan archive.org |
| Pacem in terris | 1963-04-11 | latin | `preconciliaire/langue-reference-latin/pacem-in-terris-1963-la.md` | `6fefdc4fc50eb6c61f9a110def0e72716e6eac354147cfd2ac110046fc520399` | vatican.va (HTML officiel `/la/`) — hors norme (ADR-0002), statut noté dans l'en-tête du fichier |

## Corpus conciliaire pré-Vatican II

Les 20 conciles œcuméniques antérieurs (latin, DCO) restent sous `sources/conciles-oecumeniques/` avec leur manifest SHA256 (`00-MANIFEST-CONCILES-LATIN.md`).

## Règles

1. Toute addition passe par ce manifest ou un manifest de détail : document, date, langue de référence, provenance, statut, empreinte quand utile.
2. Langue de référence d'abord (`vatican.va`, AAS/ASS, éditions critiques) ; DCO en contrôle ou secours, statut noté (AGENTS.md § Conciles).
3. Les traductions de travail portent un suffixe de langue (`_fr`) ou un nom explicite ; jamais décisives quand la langue de référence est disponible.
4. Pas de doublon : un texte vit ici une seule fois ; les modules et analyses pointent vers lui.
