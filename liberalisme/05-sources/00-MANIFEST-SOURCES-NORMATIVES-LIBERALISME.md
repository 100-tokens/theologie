# Manifest des sources normatives - liberalisme

Date : 2026-07-09  
Mise a jour : 2026-07-10 — rapatriement des 18 textes P0 puis des 9 textes P1 dans le corpus central `sources/magistere/preconciliaire/` (statuts « Present » ci-dessous, SHA256 dans `sources/magistere/00-MANIFEST-MAGISTERE.md`).  
Objet : inventaire des textes a rapatrier ou a documenter localement pour fonder les evaluations L1-L12.

Borne du corpus normatif : clos au 11 octobre 1962 (ouverture de Vatican II) ; decision ADR-0002 du 2026-07-10 (`docs/adr/0002-vatican2-exclu-des-normes-corpus-clos-par-matiere.md`). Tout Pie XII entre dans la norme, y compris `Ci riesce` (1953). `Pacem in terris` (11 avril 1963) est hors norme : fait de texte, exclue du corpus normatif.

## 1. Regles de provenance

Priorite des sources :

1. site officiel du Saint-Siege ;
2. langue de reference du document, meme si une traduction francaise est ajoutee pour le travail courant ;
3. edition latine officielle si le document est latin ou si le latin est l'edition typique de reference ;
4. edition originale vernaculaire quand le document a ete publie dans une langue moderne de reference ;
5. edition francaise ou anglaise officielle comme traduction de travail ;
6. source complementaire fiable quand le texte n'est pas disponible sur le site du Saint-Siege ;
7. mention explicite de la provenance dans chaque fichier local.

Chaque texte local devrait indiquer : auteur, date, titre, langue de reference, langue du fichier local, URL source, statut de traduction, criteres L1-L12 servis, extraits probants.

Regle pratique : pour une evaluation forte, la traduction francaise ne suffit pas. Le fichier local doit soit contenir la langue de reference, soit pointer vers un fichier compagnon local `*-latin.md`, `*-italien.md`, `*-fr-original.md`, etc. Les citations decisives doivent etre verifiables dans la langue de reference.

## 2. P0 - Sources a rapatrier en premier

| Priorite | Texte | Date | Langue de reference | Role pour l'evaluation | Criteres | Statut local | Source de depart |
|---|---:|---:|---|---|---|---|---|
| P0 | Gregoire XVI, `Mirari vos` | 1832 | Latin | Indifferentisme, libertes modernes, liberalisme catholique naissant | L3, L4, L6, L12 | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/mirari-vos-1832-la.md` | https://www.vatican.va/content/gregorius-xvi/en/documents/encyclica-mirari-vos-15-augusti-1832.html (texte latin servi sous le chemin `/en/`) |
| P0 | Gregoire XVI, `Singulari nos` | 1834 | Latin | Lamennais, liberalisme catholique, autonomie de la conscience | L1, L4, L9, L12 | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/singulari-nos-1834-la.md` (latin absent de vatican.va et DCO ; Acta Gregorii XVI, ed. Bernasconi, vol. I, 1901, pp. 433-434, collation sur images du scan) | https://archive.org/details/actagregoriipapa0001vinc |
| P0 | Pie IX, `Quanta cura` | 1864 | Latin | Naturalisme politique, liberte de conscience/cultes, opinion publique | L1, L2, L4, L5, L7 | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/quanta-cura-1864-la.md` | https://www.vatican.va/content/pius-ix/la/documents/encyclica-quanta-cura-8-decembris-1864.html |
| P0 | Pie IX, `Syllabus errorum` | 1864 | Latin | Catalogue central des propositions condamnees | L1-L12 | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/syllabus-errorum-1864-la.md` (ASS 3, pp. 168-176 ; OCR reconstruit et collationne, corrections listees en tete du fichier) | https://www.vatican.va/archive/ass/documents/ASS-03-1867-ocr.pdf |
| P0 | Leon XIII, `Diuturnum illud` | 1881 | Latin | Origine du pouvoir civil | L2, L9 | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/diuturnum-illud-1881-la.md` | https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_29061881_diuturnum.html |
| P0 | Leon XIII, `Immortale Dei` | 1885 | Latin | Constitution chretienne des Etats | L5, L6, L7, L8, L9 | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/immortale-dei-1885-la.md` | https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_01111885_immortale-dei.html |
| P0 | Leon XIII, `Libertas praestantissimum` | 1888 | Latin | Vraie liberte, critique du liberalisme | L1, L2, L4, L5, L10, L12 | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/libertas-praestantissimum-1888-la.md` | https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_20061888_libertas.html |
| P0 | Leon XIII, `Sapientiae christianae` | 1890 | Latin | Devoirs publics des catholiques | L1, L5, L10, L12 | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/sapientiae-christianae-1890-la.md` | https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_10011890_sapientiae-christianae.html |
| P0 | Leon XIII, `Au milieu des sollicitudes` | 1892 | Francais | Prudence politique, ralliement, garde-fou | Decharges | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-fr/au-milieu-des-sollicitudes-1892-fr.md` | https://www.vatican.va/content/leo-xiii/fr/encyclicals/documents/hf_l-xiii_enc_16021892_au-milieu-des-sollicitudes.html |
| P0 | Pie X, `Vehementer nos` | 1906 | Latin | Separation Eglise-Etat, droits de l'Eglise | L5, L6, L7, L8 | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/vehementer-nos-1906-la.md` | https://www.vatican.va/content/pius-x/la/encyclicals/documents/hf_p-x_enc_11021906_vehementer-nos.html |
| P0 | Pie X, `Une fois encore` | 1907 | Francais | Suite de la crise francaise de separation | L6, L7, L8 | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-fr/une-fois-encore-1907-fr.md` (copie normative centrale ; l'ancien dump `modernisme/04-analyses/ponctuelles/pie-x/textes-sources/texte-integral-07-une-fois-encore.md` a un texte doctrinal identique) | https://www.vatican.va/content/pius-x/fr/encyclicals/documents/hf_p-x_enc_06011907_une-fois-encore.html |
| P0 | Pie X, `Notre charge apostolique` | 1910 | Francais | Sillon, democratie doctrinale, fraternite sans verite | L1, L3, L9, L12 | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-fr/notre-charge-apostolique-1910-fr.md` (absent de vatican.va/content ; texte AAS 2 (1910), pp. 607-633, collation double OCR, graphies AAS conservees) | https://www.vatican.va/archive/aas/documents/AAS-02-1910-ocr.pdf |
| P0 | Pie XI, `Quas primas` | 1925 | Latin | Royaute sociale du Christ | L5, L6, L12 | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/quas-primas-1925-la.md` | https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_11121925_quas-primas.html |
| P0 | Pie XI, `Mortalium animos` | 1928 | Latin | Faux oecumenisme, indifferentisme | L3, L12 | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/mortalium-animos-1928-la.md` | https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19280106_mortalium-animos.html |
| P0 | Pie XI, `Divini illius magistri` | 1929 | Latin | Education chretienne | L10 | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/divini-illius-magistri-1929-la.md` | https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_31121929_divini-illius-magistri.html |
| P0 | Pie XI, `Casti connubii` | 1930 | Latin | Mariage, famille, divorce | L11 | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/casti-connubii-1930-la.md` | https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19301231_casti-connubii.html |
| P0 | Pie XII, radio-message de Noel 1944 | 1944 | Italien (confirme) | Democratie, droits de la personne, loi morale | Decharges L2, L4, L5, L9 | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-it/radiomessage-noel-1944-it.md` | https://www.vatican.va/content/pius-xii/it/speeches/1944/documents/hf_p-xii_spe_19441224_natale.html |
| P0 | Pie XII, `Ci riesce` | 1953 | Italien (confirme) | Tolerance du mal et ordre juridique international ; reclasse de P1 en P0 par ADR-0002 (2026-07-10) | A determiner | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-it/ci-riesce-1953-it.md` | https://www.vatican.va/content/pius-xii/it/speeches/1953/documents/hf_p-xii_spe_19531206_giuristi-cattolici.html |
| P0 | Vatican II, `Dignitatis humanae` | 1965 | Latin | Texte pivot pour la double colonne post-V2. Hors norme (posterieure a la borne du 11 octobre 1962) : objet d'analyse, jamais source normative | L4, L5, L6 | Latin local (verifie le 2026-07-10) : `sources/magistere/vatican2/langue-reference-latin/13-dignitatis-humanae_lt.md` ; dossier tensions a produire | https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_decl_19651207_dignitatis-humanae_en.html |

## 3. P1 - Sources utiles pour garde-fous et extensions

| Priorite | Texte | Date | Langue de reference | Usage | Statut local | Source de depart |
|---|---:|---:|---|---|---|---|
| P1 | Leon XIII, `Humanum genus` | 1884 | Latin | Naturalisme, secularisation antichretienne, maconnerie | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/humanum-genus-1884-la.md` | https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_18840420_humanum-genus.html |
| P1 | Leon XIII, `Rerum novarum` | 1891 | Latin | Droits naturels, propriete, justice sociale ; garde-fou anti-socialiste | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/rerum-novarum-1891-la.md` | https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_15051891_rerum-novarum.html |
| P1 | Leon XIII, `Graves de communi re` | 1901 | Latin | Democratie chretienne et limites | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/graves-de-communi-re-1901-la.md` (latin absent de vatican.va/content ; ASS 33 (1900-1901), pp. 385-396, OCR brut non corrige) | https://www.vatican.va/archive/ass/documents/ASS-33-1900-1-ocr.pdf |
| P1 | Pie X, `Gravissimo officii munere` | 1906 | Latin | Associations cultuelles, separation francaise | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/gravissimo-officii-munere-1906-la.md` | https://www.vatican.va/content/pius-x/la/encyclicals/documents/hf_p-x_enc_10081906_gravissimo-officii-munere.html |
| P1 | Pie XI, `Quadragesimo anno` | 1931 | Latin | Anti-liberalisme economique sans socialisme | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/quadragesimo-anno-1931-la.md` | https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19310515_quadragesimo-anno.html |
| P1 | Pie XI, `Non abbiamo bisogno` | 1931 | Italien | Etat, jeunesse, droits de l'Eglise | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-it/non-abbiamo-bisogno-1931-it.md` | https://www.vatican.va/content/pius-xi/it/encyclicals/documents/hf_p-xi_enc_19310629_non-abbiamo-bisogno.html |
| P1 | Pie XI, `Acerba animi` | 1932 | Latin | Droits de l'Eglise face a l'Etat | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/acerba-animi-1932-la.md` | https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19320929_acerba-animi.html |
| P1 | Pie XI, `Dilectissima nobis` | 1933 | Latin (confirme : original latin en tete de l'AAS 25) | Etat espagnol, separation et spoliations | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/dilectissima-nobis-1933-la.md` (latin absent de vatican.va/content ; AAS 25 (1933), pp. 261-274, transcription collationnee contre le scan archive.org) | https://www.vatican.va/archive/aas/documents/AAS-25-1933-ocr.pdf |
| P1 | Jean XXIII, `Pacem in terris` | 1963 | Latin | Hors norme - fait de texte, exclue du corpus normatif (ADR-0002) ; droits, devoirs, bien commun, loi naturelle | Present (2026-07-10) : `sources/magistere/preconciliaire/langue-reference-latin/pacem-in-terris-1963-la.md` (hors norme, statut note dans l'en-tete du fichier) | https://www.vatican.va/content/john-xxiii/la/encyclicals/documents/hf_j-xxiii_enc_11041963_pacem.html |

## 4. Dossiers locaux a produire depuis ce manifest

| Dossier ou fichier | Contenu attendu |
|---|---|
| `bibliographie-sources.md` | Liste annotee des sources, URL, langue, edition |
| `langues-reference.md` | Table de controle : langue de reference, traduction de travail, fichier local associe |
| `syllabus-1864-table-l1-l12.md` | Mapping proposition par proposition |
| `extraits-par-critere-l1-l12.md` | Banque de citations courtes par critere |
| `dignitatis-humanae-dossier-tensions.md` | Tableau pre-V2 / DH, points de continuite et tension |
| `*-texte-integral.md` | Textes integraux ou extraits substantiels par document P0 |

## 5. Priorite immediate

Pour fiabiliser les cotations deja commencees, l'ordre minimal est :

1. `Quanta cura` + `Syllabus`
2. `Immortale Dei` + `Libertas`
3. `Dignitatis humanae` dossier tensions
4. `Vehementer nos`
5. `Quas primas`
6. `Mortalium animos`
7. `Divini illius magistri` + `Casti connubii`
8. Pie XII 1944
