---
name: analyse-liberalisme
description: >-
  Analyse un texte ou un corpus religieux, théologique, magistériel, conciliaire,
  pontifical, épiscopal, politique ou institutionnel selon la matrice du libéralisme
  doctrinal et politique du dossier « theologie » : 12 critères pondérés sur /90,
  fondés sur le magistère préconciliaire contre le libéralisme, corpus normatif clos
  au 11 octobre 1962, ouverture de Vatican II — de Mirari Vos 1832 au 11 octobre 1962,
  Ci riesce 1953 incluse, Pacem in terris 11 avril 1963 hors norme — (Mirari Vos,
  Quanta Cura, Syllabus, Diuturnum illud, Immortale Dei, Libertas, Sapientiae christianae,
  Vehementer nos, Notre charge apostolique, Quas primas, Mortalium animos,
  radio-message de Noël 1944, Ci riesce), avec
  distinction entre libéralisme philosophique, doctrinal, politique, juridico-institutionnel
  et catholicisme libéral. Utiliser ce skill dès que l'utilisateur demande d'analyser,
  coter, noter, scorer, passer à la matrice, faire une fiche, vérifier ou double-checker
  un texte ou corpus « contre le libéralisme », « selon le Syllabus », « vs Quanta Cura »,
  sur la liberté religieuse, laïcité, liberté des cultes, droit public chrétien, séparation
  Église-État, neutralité de l'État, indifférentisme, œcuménisme civil, démocratie,
  droits de l'homme, pluralisme religieux ou rapport au monde libéral. Pour les textes
  postérieurs à Vatican II, utiliser obligatoirement la double colonne A norme
  préconciliaire stricte / B continuité justifiée. L'analyse doit porter d'abord sur la
  langue de référence du texte ; si seule une traduction est utilisée, cela doit être
  indiqué explicitement dans la fiche et dans les limites. Les livrables doivent avoir
  un niveau universitaire, tout en restant compréhensibles, dans un style académique
  strict et fluide : abréviations évitées dans la prose, termes techniques brièvement
  expliqués, toute citation latine traduite en français à côté, clarté argumentative
  inspirée des textes de saint Pie X sans pastiche.
---

# Analyse d'un texte selon la matrice du libéralisme

## Ce que fait ce skill

Il applique la matrice locale `liberalisme/03-matrice/matrice-evaluation-liberalisme.md` à un texte isolé ou à un corpus. L'étalon est distinct de la matrice moderniste : il mesure les thèses libérales condamnées dans le magistère préconciliaire, notamment liberté illimitée de l'erreur, indifférentisme, neutralité religieuse de l'État, séparation Église-État érigée en principe, subordination de l'Église au pouvoir civil, souveraineté populaire absolutisée, sécularisation de l'éducation ou du mariage, et conciliation doctrinale avec le libéralisme moderne. Le corpus normatif est clos au 11 octobre 1962 (ouverture de Vatican II) : il inclut tout Pie XII, dont le radio-message de Noël 1944 et Ci riesce (1953) ; Pacem in terris (11 avril 1963) est hors norme et ne peut être qu'un fait de texte ou un objet d'analyse.

Pour tout texte postérieur à Vatican II qui touche à liberté religieuse, pluralisme, droits de l'homme, laïcité, démocratie, œcuménisme civil ou rapports Église-État, la méthode impose une **double colonne** :
- **A — norme préconciliaire stricte** : confrontation directe aux condamnations préconciliaires, sans présumer l'harmonisation.
- **B — continuité justifiée** : baisse de note seulement si des verrous textuels positifs excluent la thèse libérale condamnée.

Références du skill à lire au moment indiqué :
- `references/protocole-cotation-liberalisme.md` — questions et garde-fous pour les douze critères.
- `references/standards-redaction-liberalisme.md` — niveau de rédaction et checklist finale.
- `../references/style-academique-saint-pie-x.md` — règles de style lisible, académique, sans abréviations pénibles, à appliquer à toute fiche rédigée.
- Pour toute analyse de Vatican II qui affirme ou teste une nouveauté, une rupture ou une absence de précédent conciliaire, lire aussi `../references/corpus-conciliaire-pre-vatican2.md`.

## Étape 0 — Localiser le référentiel et le périmètre

1. Localiser la racine du dossier en cherchant `liberalisme/03-matrice/matrice-evaluation-liberalisme.md`. Si introuvable, demander à l'utilisateur de connecter le dossier `theologie`.
2. Identifier le mode :
   - **texte isolé** : un document précis ;
   - **corpus** : plusieurs textes, une série, un auteur, une institution, un concile, un corpus local, ou une demande cumulative.
3. Si le périmètre n'est pas inférable, demander uniquement ce qui bloque : texte/source, corpus, dates, langue, emplacement de sortie.
4. Emplacements par défaut :
   - texte isolé : `liberalisme/04-analyses/<dossier>/fiche-<slug>.md` ;
   - corpus : `liberalisme/04-analyses/<dossier>/99B-SCORE-CORPUS-LIBERALISME-<CORPUS>.md`.

## Étape 1 — Charger le référentiel

Lire intégralement, dans cet ordre :
1. `liberalisme/03-matrice/matrice-evaluation-liberalisme.md`.
2. `liberalisme/01-magistere/base-normative-liberalisme.md`.
3. `liberalisme/03-matrice/fiche-analyse-modele-liberalisme.md`.
4. Pour une demande corpus : `liberalisme/03-matrice/methode-cotation-corpus-liberalisme.md`.
5. Calibrage minimal : `liberalisme/04-analyses/vatican2/99E-REANALYSE-CORPUS-VATICAN-II-LIBERALISME-V2-CONCILES.md` si le sujet touche Vatican II, liberté religieuse, droits civils ou rapport Église-État.
6. Les deux références du skill : `references/protocole-cotation-liberalisme.md` et `references/standards-redaction-liberalisme.md`, puis `../references/style-academique-saint-pie-x.md`.

## Étape 2 — Règles absolues

1. **La matrice libéralisme ne mesure pas le modernisme.** Si le texte pose aussi des questions modernistes, signaler qu'il faut une fiche séparée avec `analyse-modernisme`.
2. **Distinguer prudence et thèse.** Accepter un régime de fait, tolérer civilement un mal, participer à une élection, défendre la paix civile ou protéger des minorités ne suffit pas à coter du libéralisme doctrinal.
3. **Distinguer liberté de l'acte de foi et droit à l'erreur.** La foi ne doit pas être forcée ; cela ne fonde pas par soi un droit moral ou social illimité de professer l'erreur.
4. **Distinguer tolérance et approbation.** La tolérance des cultes faux pour éviter un mal plus grand n'est pas l'indifférentisme.
5. **Distinguer démocratie et souveraineté populaire absolue.** Une forme démocratique peut être légitime si l'autorité reste ordonnée à Dieu, à la loi naturelle et au bien commun.
6. **Post-Vatican II : double colonne obligatoire.** Ne jamais réduire la colonne B au seul motif que le texte est conciliaire, postconciliaire, pastoral, ou qu'il emploie le mot dignité. La continuité doit être démontrée par verrous.
7. **Note 2 et 3 exigent la preuve.** La note 2 exige que la thèse condamnée soit le présupposé nécessaire ; la note 3 exige une affirmation explicite.
8. **Langue de référence d'abord.** Pour tout texte magistériel, conciliaire, pontifical ou doctrinal, analyser en priorité la langue de référence (latin promulgué, original vernaculaire, ou édition typique). Les traductions servent d'aide de lecture. Si la langue de référence est indisponible ou non consultée, la fiche doit le dire dans l'identification, dans les lignes concernées et dans les limites.
9. **Mots décisifs vérifiés.** Toute note qui dépend d'un terme technique, d'une modalité juridique, d'une restriction, d'une note ou d'une clause de continuité doit être vérifiée dans la langue de référence ou signalée comme fondée seulement sur traduction.
10. **Niveau universitaire accessible.** L'analyse doit être défendable académiquement : méthode explicite, sources identifiables, citations contrôlées, raisonnement pas à pas, objections et décharges. Mais le vocabulaire doit rester lisible : expliquer brièvement tout terme technique rare à sa première occurrence ou dans un mini-glossaire.
11. **Latin toujours traduit.** Toute citation latine doit être suivie immédiatement d'une traduction française, entre parenthèses ou dans une ligne `Traduction : ...`. Si la traduction est de l'analyste, le signaler par `traduction de travail`.
12. **Neutralité probatoire stricte.** Ne pas importer un jugement préalable issu de la mémoire du modèle, d'une réception théologique connue, d'une polémique ou d'une lecture apologétique. Pendant la cotation, ne consulter ni la réception, ni les commentaires, ni les polémiques sur le texte coté ; la recherche web sert uniquement à trouver ou vérifier des sources primaires (dates, langues, éditions). La mémoire du modèle peut orienter le repérage d'un passage, mais toute preuve est un extrait vérifiable du texte local. La note se reconstruit depuis le texte lu, la matrice locale et les sources normatives locales. Exception documentée : le skill `developper-tension-theologique`, où la recherche académique est constitutive, tracée, et jamais utilisée comme preuve de cotation. Toute fiche porte la formule obligatoire, verbatim : « Analyse reconstruite depuis les sources primaires, la langue de référence et la matrice ou le référentiel local applicable ; les connaissances générales du modèle ne sont pas utilisées comme preuve. »
13. **Verrous comme preuves, non comme présomptions.** Un verrou de continuité n'est valide que s'il est présent dans le texte analysé ou dans une note officielle du texte. Ne pas écrire "à lire en continuité" comme argument autonome. Pour chaque verrou invoqué, distinguer : `constat textuel`, `ce que le texte n'affirme pas`, `inférence`, `réception possible`, `jugement de continuité`.
14. **Amplitude interprétative.** Quand une cotation reste ouverte, indiquer la note minimale et la note maximale défendables, avec la condition qui ferait monter ou baisser la note. Ne pas masquer l'incertitude par un score unique trop assuré.
15. **Nouveauté conciliaire : corpus pré-Vatican II requis.** Pour Vatican II, ne jamais écrire qu'un terme, une formule, une thèse juridico-doctrinale ou une structure est "nouvelle", "sans précédent conciliaire" ou "en rupture avec les conciles antérieurs" sans vérifier les conciles pré-Vatican II dans leur langue officielle ou dans une édition critique de référence. Si ce corpus n'est pas présent localement, produire un audit de sources et formuler seulement : `hypothèse de nouveauté à vérifier`. L'absence de précédent local ne suffit jamais à coter du libéralisme.
16. **Style académique lisible.** Rédiger dans une prose fluide, ferme et ordonnée, inspirée de la clarté argumentative de saint Pie X sans pastiche. Les abréviations et sigles ne doivent jamais rendre la lecture pénible : développer les titres de documents et les noms de critères dans la prose, réserver les codes courts aux tableaux et aux calculs.
17. **Notes de bas de page obligatoires.** Toute assertion importante doit pouvoir être contrôlée. Ajouter des notes de bas de page pour les citations, paraphrases doctrinales, références normatives, contrôles lexicaux, décisions de cotation sensibles et affirmations historiques. La note doit indiquer la source précise, le paragraphe ou la section quand ils existent, le chemin local ou l'URL officielle, et le statut de la traduction.
18. **Corpus normatif clos au 11 octobre 1962.** La norme de cotation va de Mirari Vos (1832) à l'ouverture de Vatican II (11 octobre 1962) ; elle inclut tout Pie XII, dont le radio-message de Noël 1944 et Ci riesce (1953). Pacem in terris (11 avril 1963) est hors norme : elle ne sert ni de norme à décharge ni de grief à charge ; elle ne peut être qu'un fait de texte ou un objet d'analyse.
19. **Drapeaux rouges contraignants.** Un drapeau déclenché impose une classification minimale quel que soit le score. Le déclenchement se fait à la note 3 sur le critère porteur, ou par une combinaison explicitement documentée dans la matrice. Le nombre de cinq drapeaux est un choix voulu, propre à la matière libérale ; il diffère légitimement des autres matrices du dossier.

## Étape 3 — Cotation

1. Lire le texte entier. Pour les textes magistériels, inclure notes, préambules, annexes et langue de référence. Si l'analyse se fait à défaut sur traduction, inscrire, verbatim : « Analyse sur traduction ; langue de référence non vérifiée ; les notes dépendant d'un mot décisif restent provisoires. »
2. Constituer les passages candidats pour les douze critères, à charge et à décharge.
3. Pour chaque critère, appliquer `references/protocole-cotation-liberalisme.md`. Pour toute note ≥ 1, documenter la chaîne probatoire : passage exact, traduction, ce que le texte affirme, ce qu'il n'affirme pas, lecture catholique possible, lecture libérale suspecte, raison de la note retenue.
4. Produire :
   - tableau des douze critères avec note A, note B si applicable, coefficient, points, citations, sources normatives ;
   - score A et score B sur /90 ;
   - drapeaux rouges ;
   - verrous et décharges ;
   - jugement motivé ;
   - tensions signalées non tranchées ;
   - glossaire bref si plus de trois termes techniques sont employés ;
   - limites.
5. Pour un corpus, appliquer `liberalisme/03-matrice/methode-cotation-corpus-liberalisme.md` : score brut, score moyen et distribution si fiches individuelles disponibles, score corpus doctrinal dans les deux colonnes, indices de récurrence, de centralité, de décharge et de continuité, cohérence systémique.

## Étape 4 — Livrables

Pour un texte isolé :
- fiche `fiche-<slug>.md` ;
- fichier d'extraits `textes-sources/extraits-<slug>.md` avec les passages cités en contexte : obligatoire pour toute fiche individuelle de texte magistériel, conciliaire ou doctrinal ; conditionnel (texte long ou disputé) pour les fiches issues d'un corpus de masse (homélies, catéchèses, articles de presse ou de blog). Dans tous les cas, toute note ≥ 1 cite son passage dans la fiche ;
- notes de bas de page dans la fiche pour contrôler les citations, sources normatives et assertions sensibles.

Pour un corpus :
- fiche corpus avec périmètre, méthode, tableau des douze critères, scores dans les deux colonnes, drapeaux rouges, test de continuité, cohérence, conclusion ;
- liens vers textes sources, manifest, fiches individuelles et extraits quand ils existent.

## Étape 5 — Vérifier et livrer

Avant de répondre :
1. Recalculer les scores à la main.
2. Vérifier que chaque note ≥ 1 a citation et deux lectures ou justification.
3. Vérifier que les baisses A→B sont justifiées par des verrous textuels.
4. Vérifier les drapeaux rouges.
5. Dire explicitement ce que le score ne mesure pas : intention, culpabilité, qualification canonique, validité globale du texte.

Résumé final à l'utilisateur : score A, score B, stabilité, drapeaux rouges, 3 à 5 constats majeurs avec chemins de fichiers, plus la liste des fichiers créés ou modifiés.
