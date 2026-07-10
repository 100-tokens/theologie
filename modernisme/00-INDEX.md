# DOSSIER DE RÉFÉRENCE — LE MODERNISME
## La critique officielle de l'Église catholique

> « Le rendez-vous de toutes les hérésies. » — saint Pie X, *Pascendi Dominici Gregis*, § 53

> Note 2026-07-09 : pour le corpus Vatican II, la decision corpus courante est `04-analyses/vatican2/99D-REANALYSE-CORPUS-VATICAN-II-MODERNISME-V2-CONCILES.md`. Les anciennes decisions corpus divergentes ont ete supprimees pour eviter la pollution du dossier.
>
> Note 2026-07-10 : migration d'arborescence (ADR-0003). Les anciens rangs 06 a 10 vivent desormais sous `04-analyses/` (`vatican2/`, `magistere-post-vatican2/`, `ponctuelles/`, `trente/`, `vatican1/`) ; les textes sources Vatican II et les textes integraux normatifs ont demenage vers le corpus central `sources/magistere/` ; la vulgarisation a rejoint `communication/vulgarisation/` (dossier retire du projet plus tard le meme jour, perimetre strictement academique). Table de correspondance : `docs/migrations/2026-07-10-table-correspondance.md`. Les analyses produites avant cette date sont dites « avant uniformisation 2026-07 » (ADR-0004).

**Objet du dossier.** Constituer la référence doctrinale permettant d'analyser tout texte soumis à examen quant à son caractère moderniste, sur la base des textes du magistère, hiérarchisés selon leur autorité.

---

## Structure du dossier

### 01-magistere/ — Les textes du magistère (source première)
| Fichier | Document | Autorité |
|---|---|---|
| `01-pascendi-1907.md` | Encyclique *Pascendi Dominici Gregis* (s. Pie X, 8 sept. 1907) — l'exposé systématique | Magistère ordinaire pontifical |
| `02-lamentabili-1907.md` | Décret *Lamentabili Sane Exitu* (Saint-Office, 3 juil. 1907) — les 65 propositions condamnées | Décret du Saint-Office confirmé par le pape |
| `03-serment-antimoderniste-1910.md` | Serment antimoderniste (*Sacrorum Antistitum*, 1er sept. 1910) — texte intégral | Acte disciplinaire à contenu doctrinal |
| `04-contexte-anterieur.md` | *Syllabus* (1864), *Dei Filius* (Vatican I, 1870), *Providentissimus Deus* (1893) | Dont canons dogmatiques infaillibles (Dei Filius) |
| `05-posterite-confirmations.md` | Benoît XV (1914), Pie XI (1922), *Humani Generis* (Pie XII, 1950), sort du serment (1967) | Confirmations du magistère postérieur |

### 02-doctrine/ — Synthèse doctrinale
- `01-systeme-moderniste.md` — Le système moderniste décomposé (les sept « personnages » de Pascendi, concepts clés)
- `02-protagonistes.md` — Loisy, Tyrrell, Buonaiuti, Le Roy ; cas Blondel et Laberthonnière
- `03-hierarchie-autorite-magistere.md` — Niveaux d'autorité du magistère et poids doctrinal de chaque document
- `04-fiche-tradition-vivante.md` — Fiche doctrinale : origine, sens reçu, limites et usages à risque du terme « Tradition vivante »

### 03-matrice/ — Outil d'analyse
- `matrice-evaluation.md` — **La matrice d'évaluation** : 14 critères pondérés, notation 0–3, seuils de classification, drapeaux rouges
- `fiche-analyse-modele.md` — Fiche type à remplir pour chaque texte soumis
- `methode-cotation-corpus.md` — Méthode de cotation au niveau corpus

### 04-analyses/ — Toutes les analyses du module
- `vatican2/` — cycle Vatican II : 16 fiches, 99D (décision corpus courante), manifests ; extraits sous `vatican2/textes-sources/`
- `magistere-post-vatican2/` — cycle 2 : encycliques Benoît XVI / François (9 fiches + méthodologie + synthèse)
- `ponctuelles/` — analyses ponctuelles et grands corpus (papes préconciliaires, homélies, CEF, Synodaler Weg, Mgr Lefebvre, etc.)
  - `mgr-lefebvre-corpus/00-MANIFEST-SOURCES.md` — Manifest des 4 ebooks publics de Mgr Lefebvre récupérés depuis La Porte Latine
  - `mgr-lefebvre-corpus/99A-ANALYSE-CORPUS-MGR-LEFEBVRE.md` — Analyse corpus : anti-libéralisme, anti-modernisme, tensions sur Vatican II et obéissance
  - `mgr-lefebvre-corpus/99D-NOTE-DDF-POINT-DESACCORD-FONDAMENTAL-FSSPX.md` — Note DDF/FSSPX : conditions de pleine communion et point doctrinal fondamental
- `trente/` — concile de Trente ; `vatican1/` — concile Vatican I

### 05-sources/ — Manifests de renvoi (textes dans le corpus central)
- `00-RENVOI-SOURCES-CENTRALES.md` — où vivent les textes : `sources/magistere/` (latins, traductions de travail, Vatican II)
- `00-AUDIT-LANGUES-REFERENCE-MODERNISME.md` — audit clos le 2026-07-10
- `bibliographie-sources.md` — Toutes les sources avec URLs

---

## Règle de hiérarchie des sources (à appliquer dans toute analyse)

1. **Canons dogmatiques infaillibles** : *Dei Filius* (Vatican I), notamment le canon IV, 3 sur l'immutabilité du sens des dogmes (DH 3043). Autorité maximale.
2. **Actes pontificaux du magistère ordinaire** : *Pascendi*, *Providentissimus Deus*, *Humani Generis* — exigent l'assentiment religieux interne (cf. *Humani Generis* sur l'autorité des encycliques ; *Lumen Gentium* 25).
3. **Décrets du Saint-Office confirmés par le pape** : *Lamentabili* (+ sanction d'excommunication *latae sententiae* par le motu proprio *Praestantia Scripturae*, 18 nov. 1907).
4. **Actes disciplinaires à contenu doctrinal** : serment antimoderniste (supprimé comme obligation en 1967, jamais révoqué doctrinalement).
5. **Sources théologiques et historiques** : uniquement en appui, jamais contre les textes ci-dessus.

Détail complet dans `02-doctrine/03-hierarchie-autorite-magistere.md`.

---

## Mode d'emploi pour analyser un texte

1. Lire le texte soumis en entier ; identifier genre, auteur, date, destinataires.
2. Dupliquer `03-matrice/fiche-analyse-modele.md`.
3. Coter les 14 critères de la matrice avec citations du texte à l'appui.
4. Vérifier les drapeaux rouges (défense directe d'une proposition de *Lamentabili*).
5. Calculer le score pondéré, classer, rédiger le jugement motivé en citant le magistère.
# Entrees recentes

- `04-analyses/vatican2/99D-REANALYSE-CORPUS-VATICAN-II-MODERNISME-V2-CONCILES.md` - reanalyse V2 du corpus Vatican II selon la matrice modernisme, avec controle du corpus conciliaire latin pre-Vatican II.
