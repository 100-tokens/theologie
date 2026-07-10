# Methode de cotation academique d'un corpus

## 1. Objet

La matrice principale note un texte sur 90. Un corpus ne doit pas etre note par simple addition des scores individuels : le total brut augmente mecaniquement avec le nombre de textes et ne peut pas etre compare aux seuils 0-9, 10-24, 25-44, 45-90.

Cette methode ajoute donc une cotation de corpus, utilisable lorsqu'un ensemble de textes forme un programme, un cycle, une serie magisterielle, une archive institutionnelle ou un mouvement doctrinal.

La methode est une analyse de contenu qualitative deductive : les 14 categories sont donnees a priori par la matrice antimoderniste 1864-1950, puis appliquees systematiquement aux textes. Elle doit etre reproductible, auditable et honnete sur ses limites.

## 2. Ancrage methodologique

La methode reprend les exigences classiques de l'analyse de contenu :

1. **Unites d'analyse explicites** : document, paragraphe, passage cite, critere doctrinal et corpus comme macro-texte.
2. **Cadre de codage stable** : definitions des categories, regles de decision, exemples positifs et negatifs.
3. **Preparation, organisation, rapport** : collecte du corpus, lecture/codage, puis reporting des resultats.
4. **Fiabilite** : les decisions doivent pouvoir etre refaites par un autre codeur ; si plusieurs codeurs participent, mesurer l'accord.
5. **Validite** : les categories doivent vraiment mesurer ce qu'elles pretendent mesurer ; ici, le modernisme au sens du corpus normatif 1864-1950, et rien d'autre.
6. **Audit trail** : conserver les sources, dates, scripts, manifests, extraits et justifications de cotation.

References methodologiques utiles :

- Klaus Krippendorff, *Content Analysis: An Introduction to Its Methodology* : analyse de contenu, unites, fiabilite et validite.
- Kimberly A. Neuendorf, *The Content Analysis Guidebook* : codebook, echantillonnage, validite, fiabilite inter-codeurs, reporting.
- Satu Elo et Helvi Kyngas, "The qualitative content analysis process" : phases de preparation, organisation et reporting.
- Satu Elo et al., "Qualitative Content Analysis: A Focus on Trustworthiness" : credibilite, dependabilite, confirmabilite, transferabilite.
- Margrit Schreier, *Qualitative Content Analysis in Practice* : cadre de codage, validite de contenu, evaluation du coding frame.
- Philipp Mayring, travaux sur la qualitative content analysis : procedure pas-a-pas, categories, regles de codage, revision pilote avant stabilisation.

## 3. Conditions minimales de validite

Une fiche corpus n'est valide que si elle declare :

1. **Question de recherche** : par exemple, "Ce corpus presente-t-il des marqueurs modernistes selon la matrice 1864-1950 ?"
2. **Perimetre** : auteur, institution, dates, genres, langues, sources officielles, version des textes.
3. **Principe d'unite** : pourquoi ces textes forment un corpus et non une collection arbitraire.
4. **Mode de collecte** : recensement integral, echantillon raisonne, echantillon stratifie ou corpus local disponible.
5. **Criteres d'inclusion/exclusion** : ce qui entre, ce qui sort, et pourquoi.
6. **Unites de codage** : texte entier pour la note individuelle ; passage/paragraphe pour la preuve ; critere C1-C14 pour la note ; corpus entier pour la cotation macro.
7. **Traçabilite** : manifest des sources, dates de recuperation, liens officiels, fichiers d'extraits, scripts eventuels.
8. **Limites** : textes manquants, traductions, genres heterogenes, corpus ouvert ou instable.

Si l'un de ces elements manque, le resultat doit etre presente comme **exploratoire**.

## 4. Trois mesures obligatoires

### 4.1 Score cumule brut

Somme des scores individuels.

Usage : mesurer l'exposition totale du lecteur aux marqueurs du corpus.

Limite : ne jamais appliquer directement les classes 0-9, 10-24, 25-44, 45-90 a ce total si le denominateur depasse 90.

### 4.2 Score moyen et distribution

Score cumule / nombre de textes.

Usage : mesurer la densite moyenne de marqueurs modernistes dans le corpus.

Toujours ajouter la distribution :

- nombre de textes par classe de score ;
- maximum individuel ;
- textes outliers ;
- proportion de textes a 0 ;
- proportion de textes franchissant 10, 25 ou 45.

Limite : un score moyen faible peut masquer un programme fragmente, ou chaque texte porte une partie du systeme.

### 4.3 Score corpus doctrinal

Le corpus est traite comme un macro-texte. Pour chaque critere C1-C14, on retient la note maximale doctrinalement defendable a partir de l'ensemble du corpus, sans compter deux fois le meme passage.

Formule :

```text
Score corpus doctrinal = somme des notes corpus par critere x coefficient du critere
```

Les seuils 0-9, 10-24, 25-44, 45-90 redeviennent applicables, car le resultat est de nouveau sur 90.

## 5. Regles de cotation corpus

La note doctrinale par critere reste l'echelle 0-3 de la matrice :

| Note | Niveau corpus |
|---:|---|
| 0 | Critere absent, ou contredit par le corpus dans ses textes porteurs |
| 1 | Ambiguite recurrente ou localement centrale, avec lecture catholique encore naturelle |
| 2 | La these condamnee devient le presuppose necessaire d'un ensemble coherent de textes |
| 3 | Affirmation explicite de la these condamnee dans un texte central ou dans plusieurs textes convergents |

Regles :

1. La repetition d'une meme ambiguite n'augmente pas la note d'un critere au-dela du niveau doctrinal reellement atteint.
2. Un critere ne peut monter de 1 a 2 que si, a l'echelle du corpus, la these condamnee devient le presuppose necessaire du programme.
3. Un critere ne peut monter a 3 que si le corpus affirme explicitement la these condamnee en substance.
4. La recurrence se note separement ; elle ne remplace pas la preuve doctrinale.
5. Les textes centraux pesent davantage que les textes marginaux, mais ils ne dispensent jamais de citer les passages.
6. Le genre des textes reste decisif : homelies, discours diplomatiques, decrets disciplinaires et constitutions doctrinales ne portent pas le meme niveau de precision attendu.
7. Non-double comptage : un meme fait lexical ou rhetorique deja cote sous C1-C13 ne se recompte pas sous C14 (miroir de la regle N14 de la matrice neo-modernisme).

## 6. Indices non pondérés

Les indices suivants n'ajoutent aucun point. Ils documentent la robustesse de la cotation.

### 6.1 Recurrence R0-R3

| Indice | Definition |
|---|---|
| R0 | absent |
| R1 | isole ou marginal |
| R2 | recurrent dans plusieurs textes ou dans un texte central |
| R3 | structurant pour le corpus, avec fonction programmatique |

### 6.2 Centralite T0-T3

| Indice | Definition |
|---|---|
| T0 | aucun texte porteur |
| T1 | textes secondaires, circonstanciels ou pastoraux |
| T2 | textes importants pour le corpus, mais non constitutifs de son programme |
| T3 | textes fondateurs, normatifs ou programmatiques |

### 6.3 Decharge D0-D3

| Indice | Definition |
|---|---|
| D0 | aucune decharge notable |
| D1 | decharges locales |
| D2 | decharges recurrentes |
| D3 | decharges structurelles qui encadrent le corpus |

Une note corpus doit toujours mentionner les decharges. Un corpus n'est pas plus rigoureusement analyse parce qu'on maximise les griefs ; il l'est parce qu'on montre aussi ce qui les limite.

## 7. Cohérence systémique

Apres le score, qualifier la coherence d'ensemble :

| Niveau | Definition |
|---|---|
| Faible | criteres disperses, sans dependance interne claire |
| Moyenne | plusieurs criteres convergent, mais sans former une methode globale |
| Forte | les criteres se soutiennent mutuellement et forment une logique doctrinale ou pratique reconnaissable |

La coherence forte exige au moins :

- un principe de methode recurrent, par exemple C2, C3, C7 ou C14 ;
- une consequence doctrinale ou ecclesiologique, par exemple C4, C10 ou C11 ;
- une recurrence R2 ou R3 sur plusieurs textes centraux ;
- une absence de decharges structurelles suffisantes pour neutraliser la lecture systemique.

## 8. Fiabilite et statut academique

### 8.1 Analyse par un seul codeur

Si un seul codeur intervient, le resultat peut etre rigoureux mais doit etre qualifie comme **analyse codeur unique**. Il faut alors renforcer :

- audit trail complet ;
- citations et extraits complets ;
- explicitation des deux lectures pour chaque note 1 ;
- contre-exemples et decharges ;
- recodage differe d'un echantillon sensible si possible.

### 8.2 Analyse multi-codeurs

Pour un usage academique fort, utiliser au moins deux codeurs formes a la matrice.

Procedure minimale :

1. Stabiliser le codebook avant le codage final.
2. Faire un pilote sur 5 a 10 % du corpus, ou au moins 10 textes si le corpus est petit.
3. Comparer les notes C1-C14 par texte et les notes corpus.
4. Discuter les divergences et corriger seulement les regles, pas les resultats ad hoc.
5. Refaire le codage final.
6. Rapporter la fiabilite inter-codeurs.

Mesure recommandee : alpha de Krippendorff, parce qu'il accepte plusieurs codeurs, des donnees manquantes et des niveaux de mesure differents. Pour les notes 0-3, utiliser une metrique ordinale.

Seuils indicatifs :

- alpha >= 0,80 : fiabilite solide ;
- 0,667 <= alpha < 0,80 : conclusions provisoires acceptables avec prudence ;
- alpha < 0,667 : revoir codebook, formation ou unite de codage.

Si la fiabilite n'est pas calculee, le rapport doit le dire explicitement.

## 9. Drapeaux rouges de corpus

Les drapeaux rouges de la matrice s'appliquent aussi au corpus :

1. affirmation explicite, dans au moins un texte, d'une proposition de *Lamentabili* en substance ;
2. C4 = 3 dans au moins un texte ou a l'echelle du corpus ;
3. combinaison C1 ou C2 >= 2 avec C4 >= 2 a l'echelle du corpus.

Fonction contraignante : un drapeau declenche impose la classification minimale prevue par la matrice, quel que soit le score. Le declenchement se fait a la note 3 sur le critere porteur, ou par une combinaison explicitement documentee (drapeau 3). Un drapeau rouge local suffit. Une simple recurrence de notes 1 ne suffit pas. Le nombre de drapeaux (trois) est un choix voulu, propre a la matiere moderniste (voir la matrice, section 4).

## 10. Format obligatoire de fiche corpus

Une fiche corpus doit contenir :

1. **Identification et perimetre** : corpus, dates, genres, langues, sources, mode de collecte, inclusion/exclusion.
2. **Statut methodologique** : recensement integral ou echantillon ; codeur unique ou multi-codeurs ; fiabilite calculee ou non.
3. **Resultat mecanique** : brut, moyen, distribution, outliers.
4. **Score corpus doctrinal** : tableau C1-C14 avec note plancher, borne severe, R, T, D, textes porteurs et justification.
5. **Drapeaux rouges**.
6. **Cohérence systemique**.
7. **Decharges structurelles**.
8. **Comparaison prudente** avec d'autres corpus deja cotes, seulement si les perimetres sont comparables.
9. **Limites et textes a developper** en fiche detaillee.

## 11. Formulation des conclusions

La conclusion doit separer :

- ce que le score etablit ;
- ce qu'il suggere seulement ;
- ce qu'il ne mesure pas ;
- ce qui exigerait une analyse complementaire.

Formules obligatoires si necessaire :

- "Corpus ouvert : resultat valable au [date] pour les textes recuperes."
- "Analyse codeur unique : fiabilite inter-codeurs non mesuree."
- "Score bas ne vaut pas quitus doctrinal general ; la matrice mesure uniquement le modernisme selon le corpus normatif 1864-1950."
- "Une recurrence de notes 1 ne suffit pas a prouver une these de niveau 2."
