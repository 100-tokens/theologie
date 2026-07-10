---
name: analyse-neo-modernisme
description: >-
  Analyse un texte ou un corpus religieux, théologique, magistériel, conciliaire,
  pontifical, épiscopal, synodal, académique ou pastoral selon un référentiel local
  du néo-modernisme strictement fondé sur le magistère antérieur à l'ouverture
  de Vatican II le 11 octobre 1962 :
  confirmations antimodernistes de Benoît XV et Pie XI, Divino afflante Spiritu,
  Mystici Corporis, Mediator Dei, Humani generis et documents connexes de Pie XII,
  sans utiliser Vatican II ni aucun magistère postérieur comme norme à charge ou à
  décharge. Utiliser ce skill quand l'utilisateur demande d'analyser, coter, scorer,
  auditer ou faire une fiche sur le néo-modernisme, la nouvelle théologie, le
  relativisme dogmatique, le faux historicisme, l'irénisme doctrinal, la réforme
  totale de la théologie, l'affaiblissement des formules dogmatiques, l'exégèse
  émancipée, le polygénisme, la réinterprétation du péché originel, la réduction
  symbolique des sacrements, les erreurs ecclésiologiques ou liturgiques condamnées
  avant le 11 octobre 1962. L'analyse doit porter d'abord sur la langue de référence ; si
  seule une traduction est utilisée, le statut provisoire doit être déclaré. Les livrables doivent être de niveau
  universitaire mais compréhensibles, dans un style académique strict et fluide :
  abréviations évitées dans la prose, termes techniques brièvement expliqués, citations
  latines toujours traduites en français à côté, clarté argumentative inspirée des textes
  de saint Pie X sans pastiche.
---

# Analyse d'un texte selon le référentiel du néo-modernisme préconciliaire

## Ce que fait ce skill

Ce skill construit une fiche probatoire sur le **néo-modernisme**, entendu non comme une étiquette polémique, mais comme l'ensemble des formes renouvelées d'erreurs doctrinales visées par le magistère catholique avant l'ouverture de Vatican II, le 11 octobre 1962, spécialement sous Pie XII. Il reprend la rigueur des skills `analyse-modernisme` et `analyse-liberalisme` : lecture intégrale, langue de référence, passages à charge et à décharge, cotation critère par critère, double score plancher charitable / borne sévère, score normalisé sur 90, drapeaux rouges, limites.

Différence essentielle : ce skill ne mesure pas seulement le modernisme classique de 1907. Il teste les erreurs préconciliairement qualifiées ou encadrées comme formes nouvelles : relativisme dogmatique, faux historicisme, irénisme qui concilie les contraires, réforme totale de la méthode théologique, mépris de la scolastique et du magistère, réduction des dogmes à des formules provisoires, restrictions de l'inerrance, exégèse symbolique contre le sens littéral, polygénisme, réinterprétation du péché originel, réduction symbolique de la transsubstantiation, erreurs sur l'Église et déformations liturgiques.

Références du skill à lire au moment indiqué :
- `../../neo-modernisme/03-matrice/matrice-evaluation-neo-modernisme.md` — la matrice N1-N14 : échelle, coefficients, drapeaux rouges contraignants, quatre classes, règles d'interprétation et table de correspondance C-N.
- `references/corpus-normatif-neo-modernisme.md` — corpus pré-Vatican II, statut des sources et critères d'inclusion.
- `references/protocole-cotation-neo-modernisme.md` — étapes opératoires de cotation ; renvoie à la matrice du module pour les critères.
- `references/standards-redaction-neo-modernisme.md` — structure de fiche, notes, extraits et checklist.
- `../../neo-modernisme/05-sources/00-MANIFEST-SOURCES-LATINES-NEO-MODERNISME.md` — manifest local des textes latins adossés au référentiel.
- `../references/style-academique-saint-pie-x.md` — style académique strict, fluide et non polémique.
- Pour toute affirmation de nouveauté conciliaire, lire aussi `../references/corpus-conciliaire-pre-vatican2.md`.

## Étape 0 — Localiser le référentiel et le périmètre

1. Localiser la racine du dossier `theologie` et vérifier la présence de `skills/analyse-neo-modernisme/`.
2. Identifier le mode :
   - **texte isolé** : document précis à coter ;
   - **corpus** : auteur, série, concile, archive, institution, école théologique ou ensemble local.
3. Si le périmètre ne peut pas être inféré, demander seulement ce qui bloque : source, dates, langue, genre, corpus complet ou échantillon, emplacement de sortie.
4. Emplacements par défaut :
   - texte isolé : `neo-modernisme/04-analyses/fiche-<slug>.md` ;
   - corpus : `neo-modernisme/04-analyses/<dossier>/99B-SCORE-CORPUS-NEO-MODERNISME-<CORPUS>.md`.
5. Créer les sous-dossiers manquants (`01-magistere/`, `03-matrice/`) s'ils n'existent pas. Ne pas déplacer les sources existantes du dossier `modernisme/`.

## Étape 1 — Charger le référentiel

Lire intégralement, dans cet ordre :

1. `../../neo-modernisme/03-matrice/matrice-evaluation-neo-modernisme.md` — les 14 critères, l'échelle 0-3, les coefficients, les drapeaux rouges contraignants, les quatre classes et les règles d'interprétation, qui priment tout le reste.
2. `references/corpus-normatif-neo-modernisme.md`.
3. `../../neo-modernisme/05-sources/00-MANIFEST-SOURCES-LATINES-NEO-MODERNISME.md`.
4. `references/protocole-cotation-neo-modernisme.md`.
5. `references/standards-redaction-neo-modernisme.md`.
6. Les textes locaux utiles déjà présents :
   - `modernisme/01-magistere/05-posterite-confirmations.md`;
   - `modernisme/02-doctrine/03-hierarchie-autorite-magistere.md`;
   - `modernisme/05-sources/bibliographie-sources.md`;
   - `modernisme/05-sources/00-AUDIT-LANGUES-REFERENCE-MODERNISME.md`.
7. Pour calibrage de forme seulement, lire deux fiches existantes :
   - `modernisme/04-analyses/vatican2/fiche-03-dei-verbum.md`;
   - `modernisme/04-analyses/magistere-post-vatican2/fiche-07-amoris-laetitia.md`.

Les fiches de calibrage ne donnent aucune norme postérieure ; elles servent seulement à reproduire la granularité, la loyauté des décharges et le style d'audit.

## Étape 2 — Règles absolues

1. **Périmètre normatif pré-Vatican II uniquement.** Ne jamais utiliser Vatican II, Paul VI, Jean-Paul II, Benoît XVI, François, le Catéchisme de 1992 ou un document du 11 octobre 1962 ou postérieur comme norme de cotation, ni à charge ni à décharge.
2. **Ne pas confondre modernisme et néo-modernisme.** Les textes de 1907 restent le socle doctrinal historique, mais la cote néo-moderniste porte sur les formes nouvelles explicitement visées avant Vatican II, surtout dans `Humani generis` et les documents connexes de Pie XII.
3. **Ne pas coter une étiquette.** Les mots `néo-modernisme`, `nouvelle théologie`, `progressisme`, `ressourcement` ou `modernisme` ne prouvent rien par eux-mêmes. Coter uniquement des propositions textuelles.
4. **Neutralité probatoire stricte.** Aucune consultation de la réception, des commentaires ou des polémiques sur le texte coté ; la recherche web sert uniquement à trouver ou vérifier des sources primaires (dates, langues, éditions). La mémoire du modèle peut orienter le repérage d'un passage, mais toute preuve est un extrait vérifiable du texte local. Ne jamais noter depuis les réputations d'école, les condamnations supposées d'auteurs ou les interprétations secondaires.
5. **Lecture intégrale en deux passes.** Passe 1 : lire 100 % du texte et constituer la liste d'examen, sans coter. Passe 2 : instruire chaque candidat en contexte, vérifier la langue de référence, rédiger les lectures possibles, puis seulement décider la note. Si le texte n'est pas lu intégralement, déclarer l'analyse exploratoire et ne pas donner de score définitif.
6. **Langue de référence d'abord.** Pour les textes magistériels ou doctrinaux, vérifier la langue officielle ou originale. Si elle n'est pas vérifiée, écrire : `Analyse sur traduction ; langue de référence non vérifiée ; les notes dépendant d'un mot décisif restent provisoires.`
7. **Mots décisifs et contrôles lexicaux.** Toute note qui dépend d'un terme technique, d'une restriction, d'une formule dogmatique, d'un silence qualifié ou d'un verrou doit être vérifiée par recherche ciblée (`rg`) dans la langue de référence. Toute note qui dépend d'un silence exige un contrôle lexical chiffré : occurrences comptées, termes cherchés, langue de contrôle ; à défaut, dire que le contrôle n'a pas été possible.
8. **Charges et décharges symétriques.** Toute note >= 1 exige citation, contexte, lecture catholique possible, lecture suspecte, raison de la note retenue. Les affirmations reçues ou les verrous explicites doivent être cités avec la même précision. La traçabilité suit la taxonomie canonique à cinq catégories : constat textuel, ce que le texte n'affirme pas, inférence, réception possible, jugement de cotation ; la lecture catholique possible et la lecture suspecte demeurent des rubriques de la fiche, hors taxonomie.
9. **Note 2 et 3 réservées.** La note 2 exige que l'erreur soit le présupposé nécessaire du propos. La note 3 exige une affirmation explicite d'une thèse condamnée ou une négation directe d'un point défini. Une ambiguïté répétée ne suffit pas.
10. **Rapporter n'est pas soutenir.** Un texte qui expose une erreur pour la réfuter ne se cote pas à charge.
11. **Le genre compte.** Une étude académique, un acte magistériel, une homélie, une interview et un texte de vulgarisation n'ont pas le même degré d'exigence formelle ; cette différence joue à charge et à décharge.
12. **Non-double comptage.** Un passage peut engager plusieurs critères doctrinaux distincts, mais un même fait lexical ou rhétorique déjà coté sous N1-N13 ne doit pas être recompté sous N14.
13. **Amplitude interprétative.** Quand une note reste ouverte, donner la note minimale et la note maximale défendables, avec la condition textuelle qui ferait retenir chaque borne. Ne pas masquer l'incertitude par un score unique trop assuré.
14. **Notes de bas de page obligatoires.** Toute assertion importante doit pouvoir être contrôlée : citation du texte analysé, source normative, contrôle lexical, décision de cotation sensible, édition, chemin local ou URL officielle et statut de traduction.
15. **Ce que le score ne mesure pas.** Il ne mesure pas le libéralisme, la validité canonique, la prudence pastorale, l'intention subjective, la sainteté d'un auteur, ni la valeur globale d'un concile ou d'un pontificat.

Formule obligatoire dans toute fiche sensible, verbatim :

```text
Analyse reconstruite depuis les sources primaires, la langue de référence et la matrice ou le référentiel local applicable ; les connaissances générales du modèle ne sont pas utilisées comme preuve.
```

## Étape 3 — Cotation

1. Lire le texte entier ou déclarer explicitement que l'analyse est exploratoire.
2. Constituer la liste d'examen : passages candidats à charge et à décharge, critère engagé, langue, contexte.
3. Appliquer les critères N1-N14 de `../../neo-modernisme/03-matrice/matrice-evaluation-neo-modernisme.md`, en suivant les étapes de `references/protocole-cotation-neo-modernisme.md`.
4. Produire pour chaque critère : note 0-3, coefficient, points, citation, source normative, deux lectures si ambiguïté.
5. Calculer :
   - score brut plancher charitable sur 108 ;
   - score normalisé plancher sur 90 : `score brut × 90 / 108`, arrondi à un chiffre après la virgule ;
   - borne sévère maximale défendable, avec score brut sur 108 et score normalisé sur 90 ;
   - stabilité de la classification sur les quatre classes de la matrice ;
   - drapeaux rouges, avec leur fonction contraignante : un drapeau déclenché impose sa classification minimale quel que soit le score.
6. Pour un corpus : produire score brut, score normalisé sur 90, moyenne/distribution si fiches individuelles disponibles, score corpus doctrinal, récurrence, centralité, décharges, cohérence systémique et audit trail.

## Étape 4 — Livrables

Règle des extraits (règle hybride unique) : le fichier d'extraits est obligatoire pour toute fiche individuelle de texte magistériel, conciliaire ou doctrinal ; il est conditionnel (texte long ou disputé) pour les fiches de corpus de masse (homélies, catéchèses, articles de presse ou de blog). Dans tous les cas, toute note >= 1 cite son passage dans la fiche.

Pour un texte isolé :
- fiche `fiche-<slug>.md` ;
- fichier `textes-sources/extraits-<slug>.md` avec paragraphes intégraux cités, selon la règle hybride ci-dessus ;
- notes de bas de page vérifiables.

Pour un corpus :
- fiche corpus avec périmètre, méthode, sources, unités d'analyse, critères d'inclusion/exclusion, score et limites ;
- manifest ou audit trail des textes sources ;
- liens vers fiches individuelles et extraits, selon la règle hybride ci-dessus.

## Étape 5 — Vérifier et livrer

Avant de répondre :
1. Recalculer les scores manuellement.
2. Quand le fichier d'extraits existe (règle hybride), vérifier par `rg` que chaque citation de la fiche existe en contexte dans les extraits ; sinon, vérifier chaque citation contre le texte source local.
3. Vérifier que chaque note >= 1 a citation et deux lectures ou justification équivalente.
4. Vérifier que chaque note 2 démontre le présupposé nécessaire et que chaque note 3 cite une affirmation explicite.
5. Vérifier que toute citation latine est traduite immédiatement.
6. Vérifier que les mots décisifs ont été contrôlés dans la langue de référence ou signalés comme provisoires.
7. Vérifier que les textes postérieurs à Vatican II ne servent pas de norme.
8. Vérifier que tout drapeau rouge déclenché impose bien sa classification minimale.
9. Vérifier que les limites disent ce que la matrice mesure et ne mesure pas.

Résumé final à l'utilisateur : 3 à 5 constats majeurs avec chemins de fichiers, plus la liste des fichiers créés ou modifiés ; y joindre la ligne des notes, le score brut sur 108, le score normalisé sur 90, la borne sévère brute et normalisée, la stabilité de classification et les drapeaux rouges.
