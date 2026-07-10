# Fiche 04 — Gaudium et spes (version 3)

Version 3 du 2026-07-10 — protocole uniformisé (ADR-0001 à ADR-0004).
Sources normatives : locales, en langue de référence (`sources/magistere/preconciliaire/`, manifest `liberalisme/05-sources/00-MANIFEST-SOURCES-NORMATIVES-LIBERALISME.md`).
Cycle : neutralité probatoire stricte, sans recherche web ni donnée de réception ; comparaison inter-versions exclue au niveau de la fiche (anti-ancrage).

> Analyse reconstruite depuis les sources primaires, la langue de référence et la matrice ou le référentiel local applicable ; les connaissances générales du modèle ne sont pas utilisées comme preuve.

## 1. Identification

- Texte : *Gaudium et spes*, constitution pastorale sur l'Église dans le monde de ce temps.
- Auteur / institution : Concile Vatican II, promulguée par Paul VI.
- Date : 7 décembre 1965.
- Genre : constitution pastorale. La note officielle (1) du texte précise que la constitution, « appuyée sur des principes doctrinaux », doit être interprétée « selon les normes générales de l'interprétation théologique, en tenant compte, surtout dans sa seconde partie, des circonstances changeantes » auxquelles les matières traitées sont liées par nature (« Interpretanda est igitur Constitutio iuxta normas generales theologicae interpretationis, et quidem ratione habita, praesertim in secunda eius parte, adiunctorum mutabilium cum quibus res de quibus agitur natura sua connectuntur », traduction de travail). Ce fait de texte module la portée des chapitres de la seconde partie, dont le chapitre politique.[^1]
- Langue de référence : latin promulgué, lu intégralement (93 articles, notes officielles incluses).
- Aide de lecture : traduction de travail française locale, consultée ponctuellement pour les passages décisifs.[^2]
- Texte entier lu : oui (prooemium, exposition introductive, parties I et II, conclusion, notes officielles 1 à 171).
- Statut chronologique : texte conciliaire postérieur au 11 octobre 1962 ; la double colonne A/B est donc obligatoire.

## 2. Cadrage et question de recherche

La matrice locale du libéralisme mesure douze thèses libérales condamnées par le magistère préconciliaire (corpus normatif clos au 11 octobre 1962, de *Mirari vos* 1832 à *Ci riesce* 1953 ; *Pacem in terris*, 11 avril 1963, est hors norme et ne sert ici ni à charge ni à décharge).[^3] Elle ne mesure ni le modernisme, ni la validité du texte, ni les intentions de ses auteurs, ni leur qualification canonique.

Question de recherche : *Gaudium et spes* affirme-t-elle, suppose-t-elle ou rend-elle ambiguës des thèses libérales condamnées ? Pour la colonne B : la continuité avec *Quanta cura*, le *Syllabus errorum*, *Immortale Dei* et *Libertas praestantissimum* est-elle démontrée, seulement possible, ou non démontrée ?

> Analyse reconstruite depuis les sources primaires, la langue de référence et la matrice ou le référentiel local applicable ; les connaissances générales du modèle ne sont pas utilisées comme preuve.

## 3. Contrôles lexicaux chiffrés (latin)

Tout silence coté exige un contrôle lexical chiffré. Les recherches ont été effectuées avec `rg`/`grep` sur le fichier latin local, texte aplati pour neutraliser les retours de ligne (langue de la recherche : latin).[^4]

| Motif cherché | Occurrences | Portée probatoire |
|---|---:|---|
| `veram religionem` / `vera religio` / `verae religioni` | 0 | Le devoir des sociétés envers la « vraie religion » n'est nulle part formulé : silence qualifié pour le critère L5, le chapitre IV traitant pourtant ex professo de la communauté politique. |
| `libertas religiosa` (syntagme) | 0 | La constitution ne construit pas de doctrine de la « liberté religieuse » ; elle emploie « libertatem civilem vel religiosam » (1 occ., § 73) et « religionem privatim publiceque profitendi » (1 occ., § 73). |
| `immunitat-` | 0 | Le verrou technique « immunité de coercition » est absent du texte. |
| `coercitione` | 0 | Idem ; « coactione » apparaît 2 fois (§ 17 : la dignité exclut la « mera externa coactione » ; § 52 : ne pas contraindre au mariage), jamais pour définir la liberté en matière religieuse. |
| `iustam libertatem etiam in re religiosa` | 1 | § 26 : la « juste liberté, même en matière religieuse », est comptée parmi les conditions d'une vie vraiment humaine. |
| `separatio-` | 0 | Le mot « séparation » (Église-État) n'apparaît pas. |
| `independentes et autonomae` | 1 | § 76, formule sensible pour L6. |
| `sanam cooperationem` | 1 | § 76, verrou de coopération. |
| `autonom-` | 14 | Vocabulaire flottant récurrent (§§ 20, 36 ×4, 41 ×2, 55, 56, 59, 71, 75, 76). |
| `conscienti-` | 39 | Lexique central du texte ; la question décisive est le statut doctrinal donné à la conscience. |
| `leg- divin-` (loi divine) | 6 | §§ 41, 42, 50, 51, 87, 89 : la loi divine demeure norme explicite. |
| `lege aeterna` | 1 | § 78 : le bien commun du genre humain est « réglé en premier lieu par la loi éternelle ». |
| `iuris naturalis` / `lex naturalis` | 2 | §§ 79 et 74 : droit naturel des gens ; loi naturelle comme limite de la résistance à l'abus d'autorité. |
| `Quanta cura` / `Syllabus` / `liberalism-` | 0 | Aucun rapport explicite, ni positif ni négatif, aux condamnations antilibérales antérieures : silence qualifié pour L12. |

## 4. Grille des douze critères

Colonne A : norme préconciliaire stricte. Colonne B : continuité justifiée par verrous textuels. Les codes L1 à L12 sont réservés au tableau ; la prose développe les noms.

| Critère | Objet | A | Fourchette A | B | Fourchette B | Coef. | Points A | Points B | Justification abrégée |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| L1 | Autonomie conscience/raison | 1 | 0–1 | 0 | 0 | 3 | 3 | 0 | Vocabulaire flottant récurrent (autonomia ×14, « novum humanismum » § 55, « liberam decisionem » § 41) ; verrous §§ 16-17, 36, 41. |
| L2 | Positivisme moral/juridique | 0 | 0 | 0 | 0 | 3 | 0 | 0 | Contraire affirmé : §§ 74, 78, 79. |
| L3 | Indifférentisme religieux | 0 | 0 | 0 | 0 | 3 | 0 | 0 | Contraire affirmé : §§ 10, 28 ; garde-fou de la matrice sur les « éléments » religieux (§ 92). |
| L4 | Droit illimité de l'erreur | 1 | 1–2 | 1 | 0–1 | 3 | 3 | 3 | §§ 26 et 73 : droits civils en matière religieuse sans définition du fondement ni des limites ; verrous partiels (« iustam », « rectam »). |
| L5 | Neutralité religieuse de l'État | 1 | 1–2 | 1 | 0–1 | 3 | 3 | 3 | Silence qualifié : « veram religionem » 0 occurrence dans un chapitre politique ex professo ; verrous indirects §§ 74, 42, 78. |
| L6 | Séparation Église-État | 1 | 0–1 | 0 | 0–1 | 2 | 2 | 0 | § 76 « independentes et autonomae » ; verrous : « in proprio campo », « sanam cooperationem », jugement moral public. |
| L7 | Subordination de l'Église | 0 | 0 | 0 | 0 | 3 | 0 | 0 | Contraire affirmé : § 76 (liberté de l'Église partout et toujours). |
| L8 | Église réduite au privé | 0 | 0 | 0 | 0 | 2 | 0 | 0 | Contraire affirmé : §§ 40, 76, 89. |
| L9 | Souveraineté populaire absolue | 0 | 0 | 0 | 0 | 2 | 0 | 0 | Contraire affirmé : § 74 (ordre prédéfini par Dieu) ; conformité à *Diuturnum illud*. |
| L10 | Éducation sécularisée | 0 | 0 | 0 | 0 | 2 | 0 | 0 | Contraire affirmé : §§ 52, 61, 87. |
| L11 | Mariage sécularisé | 0 | 0 | 0 | 0 | 2 | 0 | 0 | Contraire affirmé : §§ 47-52 (Dieu auteur du mariage, indissolubilité, Magistère). |
| L12 | Conciliation avec le libéralisme | 1 | 1–2 | 1 | 0–1 | 2 | 2 | 2 | Assomption des catégories modernes (§§ 41, 44, 55, 92) sans articulation avec les condamnations (contrôle : 0 occurrence) ; verrous de purification. |

## 5. Scores et calcul détaillé

Calcul de la colonne A (norme préconciliaire stricte) :

```text
L1  : 1 × 3 = 3
L4  : 1 × 3 = 3
L5  : 1 × 3 = 3
L6  : 1 × 2 = 2
L12 : 1 × 2 = 2
Autres critères : 0
Total A = 3 + 3 + 3 + 2 + 2 = 13 / 90
```

Calcul de la colonne B (continuité justifiée) :

```text
L4  : 1 × 3 = 3
L5  : 1 × 3 = 3
L12 : 1 × 2 = 2
Autres critères : 0
Total B = 3 + 3 + 2 = 8 / 90
```

Fourchettes, par somme pondérée des bornes des fourchettes par critère :

```text
A, borne basse : L4 1×3 + L5 1×3 + L12 1×2 = 8
A, borne haute : L1 1×3 + L4 2×3 + L5 2×3 + L6 1×2 + L12 2×2 = 3+6+6+2+4 = 21
B, borne basse : 0 (continuité jugée démontrée sur L4, L5 et L12)
B, borne haute : L4 1×3 + L5 1×3 + L6 1×2 + L12 1×2 = 3+3+2+2 = 10
```

Classification (grille 0-9 / 10-24 / 25-44 / 45-90) :

- **Score A : 13 / 90 — « tendances libérales »** (borne basse 8 : « aucun indice libéral sérieux » ; borne haute 21 : « tendances libérales »).
- **Score B : 8 / 90 — « aucun indice libéral sérieux »**, avec tensions résiduelles (borne haute 10 : « tendances libérales »).

## 6. Drapeaux rouges

Fonction contraignante : un drapeau déclenché impose une classification minimale quel que soit le score. Déclenchement : note 3 sur le critère porteur, ou combinaison documentée.

| Drapeau | Condition | Résultat |
|---|---|---|
| 1 | L3 = 3 (indifférentisme explicite) | Non déclenché (L3 = 0). |
| 2 | L4 = 3 et L5 ≥ 2 | Non déclenché (L4 = 1 ; L5 = 1). |
| 3 | L7 = 3 (subordination explicite de l'Église) | Non déclenché (L7 = 0). |
| 4 | L5 = 3 ou L6 = 3 dans un texte doctrinal central | Non déclenché (L5 = 1 ; L6 = 1). La clause d'exception postconciliaire (cadre de l'immunité de coercition avec verrous) n'a pas à être invoquée, aucune note 3 n'étant atteinte. |
| 5 | L12 = 3 avec négation explicite des condamnations antérieures | Non déclenché (L12 = 1 ; aucune négation : contrôle lexical, 0 occurrence). |

Aucun drapeau rouge n'est activé, ni au score principal ni aux bornes hautes des fourchettes (la borne haute de L4 et L5 est 2, non 3).

## 7. Test de continuité (colonne B)

| Verrou | Présent ? | Citation / justification | Silence résiduel |
|---|---|---|---|
| Devoir envers la vérité religieuse | Présent | § 16 : fidélité à la conscience pour « chercher la vérité » (« ad veritatem inquirendam ») et résoudre les problèmes moraux « dans la vérité » ; § 28 : la charité ne rend « nullement indifférents envers la vérité et le bien » ; § 92 : dialogue conduit « par la seule charité envers la vérité ».[^5] | Non. |
| Liberté comme immunité de coercition, non droit à l'erreur | Partiel | § 26 : « iustam libertatem etiam in re religiosa » (liberté qualifiée de juste) ; § 26 : agir « iuxta rectam suae conscientiae normam » (selon la norme droite de sa conscience) ; § 28 : l'erreur « semper reiciendum » (toujours à rejeter). Mais aucune définition du droit visé : « immunitas » et « coercitio » (au sens juridique religieux) sont absents (0 occurrence). | Oui : le sens précis du droit affirmé aux §§ 26 et 73 n'est pas défini dans le texte. |
| Limites par ordre moral objectif et bien commun | Présent | § 74 : l'exercice de l'autorité « semper intra fines ordinis moralis » ; § 59 : « morali ordine communique utilitate servatis » ; § 26 : primauté du bien commun ; § 78 : le bien commun « lege aeterna regatur ».[^6] | Non. |
| Droits propres et mission publique de l'Église | Présent | § 76 : « Semper autem et ubique ei fas sit cum vera libertate fidem praedicare... necnon iudicium morale ferre, etiam de rebus quae ordinem politicum respiciunt » ; § 89 : présence de l'Église dans la communauté des nations « par ses institutions publiques ».[^7] | Non. |
| Devoirs de l'autorité civile envers Dieu / la vraie religion | Non trouvé | « veram religionem » : 0 occurrence. Équivalents indirects seulement : § 74, la communauté politique appartient « ad ordinem a Deo praefinitum » (à l'ordre prédéfini par Dieu) ; § 42, la mission religieuse de l'Église sert à constituer la communauté humaine « secundum Legem divinam » (selon la loi divine). Le devoir public de la société envers le vrai culte, tel qu'*Immortale Dei* § 3 le formule, n'est pas énoncé. | Oui, central pour le critère L5. |
| Rapport explicite aux condamnations antérieures | Faible | Aucune mention de *Quanta cura*, du *Syllabus* ou du libéralisme (0 occurrence). Faits de texte partiels : note officielle 142 citant *Libertas praestantissimum* à l'appui du § 65 contre les doctrines qui, « sous l'apparence d'une fausse liberté » (« specie falsae libertatis »), font obstacle aux réformes ; § 21 : l'Église réprouve les doctrines athées « comme elle les a réprouvées par le passé » (« sicut antehac reprobavit »).[^8] | Oui, pour les critères L4, L5 et L12. |

**Statut de la continuité : tension non résolue.** La continuité est démontrée pour l'autonomie de la conscience (L1) et pour la distinction Église-État (L6), dont les verrous sont présents et cités ; elle demeure non résolue pour la liberté en matière religieuse (L4), la neutralité religieuse de l'État (L5) et le rapport au libéralisme moderne (L12), où un verrou spécifique manque ; sur le verrou du devoir de l'autorité civile envers la vraie religion, elle est non démontrée, et la note B du critère L5 reprend en conséquence la note A.

## 8. Jugement motivé

### 8.1 Autonomie de la conscience ou de la raison (L1 : A = 1 ; B = 0)

- **Constat textuel.** Le § 16 définit la conscience : « In imo conscientiae legem homo detegit, quam ipse sibi non dat, sed cui obedire debet » (« Au fond de sa conscience, l'homme découvre une loi qu'il ne se donne pas à lui-même, mais à laquelle il doit obéir », traduction de travail) ; elle est « nucleus secretissimus atque sacrarium hominis, in quo solus est cum Deo » (« le noyau le plus secret et le sanctuaire de l'homme, où il est seul avec Dieu »). Le § 41 dit que l'Évangile « dignitatem conscientiae eiusque liberam decisionem sancte veretur » (« révère saintement la dignité de la conscience et sa libre décision »). Le § 55 salue un « novum humanismum..., in quo homo imprimis sua responsabilitate erga suos fratres historiamque definitur » (« un nouvel humanisme, où l'homme se définit avant tout par sa responsabilité envers ses frères et envers l'histoire »). Le lexique de l'autonomie revient quatorze fois.[^9]
- **Ce que le texte n'affirme pas.** Il n'affirme nulle part que la conscience serait norme ultime indépendamment de Dieu ; il affirme le contraire : la loi n'est pas auto-donnée (§ 16), les personnes doivent se conformer « aux normes objectives de la moralité » (§ 16 : « normis obiectivis moralitatis »), la vraie liberté est ordonnée à Dieu et chacun rendra compte « ante tribunal Dei » (§ 17), et le § 41 dénonce comme ruineuse la tentation de croire nos droits pleinement sauvés « cum ab omni norma Legis divinae solvimur » (« quand nous sommes déliés de toute norme de la loi divine »).
- **Inférence.** La récurrence du lexique (conscience, dignité, autonomie, nouvel humanisme) crée, si on l'isole de ses verrous, un climat pouvant être lu au sens de l'autonomie condamnée par le *Syllabus* 3 et *Libertas* ; degré de nécessité faible.
- **Réception possible.** Usage des formules « dignité de la conscience » et « libre décision » comme fondement d'une autonomie morale, contre le sens du texte.
- **Jugement de cotation.** Colonne A : 1 — vocabulaire flottant doctrinalement significatif dans un texte central ; borne 0 défendable si l'on tient les affirmations contraires des §§ 16-17 pour décisives dès la lecture stricte. Colonne B : 0 — verrous présents, cités et structurels (§§ 16, 17, 36, 41) ; continuité démontrée.[^10]

### 8.2 Liberté en matière religieuse (L4 : A = 1 ; B = 1)

- **Constat textuel.** Le § 26 compte parmi les conditions nécessaires d'une vie vraiment humaine le droit d'agir « iuxta rectam suae conscientiae normam » et « ad iustam libertatem etiam in re religiosa » (« à une juste liberté, y compris en matière religieuse »). Le § 73 approuve l'effort d'instaurer un ordre politico-juridique protégeant les droits de la personne, dont celui « proprias opiniones exprimendi ac religionem privatim publiceque profitendi » (« d'exprimer ses opinions propres et de professer sa religion en privé et en public »), et réprouve « quaecumque formae politicae... quae libertatem civilem vel religiosam praepediunt » (« toutes les formes politiques... qui entravent la liberté civile ou religieuse »).[^11]
- **Ce que le texte n'affirme pas.** Aucun droit moral à l'erreur ; la liberté est dite « juste » (« iustam »), la conscience « droite » (« rectam ») ; l'erreur reste « semper reiciendum » (§ 28) ; le texte ne juridicise pas le contenu du droit (pas de « ius civile » défini, pas d'« immunité de coercition » : 0 occurrence).
- **Inférence.** L'approbation d'un ordre juridique garantissant à chacun la profession publique de « sa religion », sans distinction entre religion vraie et cultes faux, tend vers une immunité civile universelle en matière religieuse ; confrontée à la norme stricte — *Quanta cura* condamnant la thèse selon laquelle « libertatem conscientiæ et cultuum esse proprium cuiuscumque hominis ius, quod lege proclamari et asseri debet in omni recte constituta societate » (« la liberté de conscience et des cultes est un droit propre de chaque homme, qui doit être proclamé et garanti par la loi dans toute société bien constituée », traduction de travail), et *Syllabus* 78-79 — cette orientation demeure difficile à articuler. Le degré de nécessité reste toutefois inférieur au présupposé strict : le passage décrit et approuve une aspiration, dans un contexte visant les régimes qui multiplient « les victimes des passions et des crimes politiques ».[^12]
- **Réception possible.** Lecture du § 73 comme consécration doctrinale du droit civil de tout culte, au sens des propositions 78-79 du *Syllabus*.
- **Jugement de cotation.** Colonne A : 1 — ambiguïté et silence qualifié sur la distinction entre immunité négative et droit positif de l'erreur (contrôles : « immunitat- » 0, « coercitione » 0, « libertas religiosa » 0) ; borne haute 2 si l'on juge que l'immunité universelle est le présupposé nécessaire du § 73. Colonne B : 1 — verrous partiels (« iustam », « rectam », ordre moral § 74, erreur à rejeter § 28) excluant la lecture d'un droit illimité, mais verrou spécifique du sens du droit manquant : tension non résolue, la note ne descend pas à 0 ; borne 0 si l'on tient le qualificatif « iustam » et le contexte pour suffisants.

### 8.3 Neutralité religieuse de l'État (L5 : A = 1 ; B = 1)

- **Constat textuel.** Le chapitre IV de la seconde partie (§§ 73-76) traite ex professo de la communauté politique. Le § 74 fonde la communauté politique et l'autorité publique « in natura humana » et les rattache « ad ordinem a Deo praefinitum » (« à l'ordre prédéfini par Dieu ») ; le bien commun y est défini comme « summam... earum vitae socialis condicionum, quibus homines... suam ipsorum perfectionem plenius atque expeditius consequi possint » (« l'ensemble des conditions de vie sociale qui permettent aux hommes d'atteindre plus pleinement et plus aisément leur propre perfection »). Le § 76 déclare que l'Église « ne place pas son espoir dans les privilèges offerts par l'autorité civile » et renoncera à l'exercice de certains droits légitimement acquis si son témoignage l'exige.
- **Ce que le texte n'affirme pas.** Il n'affirme jamais que l'État n'a pas de devoir envers Dieu, ni que la religion relève du domaine purement privé : il défend au contraire la profession publique de la religion (§ 73) et la pleine liberté publique de l'Église (§ 76). Mais il n'énonce pas non plus le devoir public des sociétés envers la vraie religion.
- **Inférence.** Le silence sur ce devoir — contrôle chiffré : « veram religionem » 0 occurrence, « cultus Dei » public 0 — là où le sujet l'appelait selon la norme stricte d'*Immortale Dei* § 3 : « civitates non possunt, citra scelus, gerere se tamquam si Deus omnino non esset... omninoque debent eum in colendo numine morem usurpare modumque, quo coli se Deus ipse demonstravit velle » (« les cités ne peuvent pas, sans crime, se comporter comme si Dieu n'existait pas... et elles doivent adopter, dans le culte de la divinité, la manière dont Dieu lui-même a montré qu'il veut être honoré », traduction de travail), constitue un silence qualifié.[^13]
- **Réception possible.** Lecture d'un État religieusement neutre par principe, la « saine coopération » se réduisant à une neutralité bienveillante.
- **Jugement de cotation.** Colonne A : 1 — silence qualifié, contrôlé lexicalement ; borne haute 2 si l'on estime que la définition purement « conditionnelle » du bien commun et la renonciation aux privilèges présupposent l'État religieusement indifférent — lecture que bloquent le § 74 (« ordinem a Deo praefinitum ») et le § 42 (« secundum Legem divinam »). Colonne B : le verrou n° 5 du test de continuité manque sur un point central du chapitre : continuité non démontrée sur ce point, la note B reprend la note A, soit 1 ; borne 0 si l'on tient les équivalents indirects (§§ 42, 74, 78) pour un substitut matériel suffisant du devoir public envers la vraie religion.

### 8.4 Distinction ou séparation de l'Église et de la communauté politique (L6 : A = 1 ; B = 0)

- **Constat textuel.** § 76 : « Communitas politica et Ecclesia in proprio campo ab invicem sunt independentes et autonomae » (« Sur leur propre terrain, la communauté politique et l'Église sont indépendantes l'une de l'autre et autonomes ») ; et aussitôt : « ambae melius sanam cooperationem inter se colunt » (« toutes deux cultiveront d'autant mieux entre elles une saine coopération »).
- **Ce que le texte n'affirme pas.** Le mot « séparation » n'apparaît pas (0 occurrence) ; la séparation n'est ni prônée comme norme ni présentée comme idéal ; la coopération est prescrite ; l'homme « aeternam suam vocationem integre servat » (« conserve intégralement sa vocation éternelle »), ce qui maintient l'ordination de l'ordre temporel à la fin ultime de la personne.
- **Inférence.** « Independentes » est un mot plus fort que la « distinction » léonine ; sans rappel explicite de l'ordination des fins — *Immortale Dei* § 6 : « Utraque est in suo genere maxima... inter utramque potestatem quaedam intercedat necesse est ordinata colligatio » (« Chacune des deux est souveraine en son genre... il faut nécessairement entre les deux puissances une liaison ordonnée », traduction de travail) —, il peut être tiré vers la séparation de principe condamnée par *Syllabus* 55 et *Vehementer nos* ; nécessité faible, car « in proprio campo » circonscrit l'indépendance au domaine propre, ce qui est la doctrine de la distinction.[^14]
- **Réception possible.** Emploi du § 76 comme slogan séparatiste, contre le texte qui prescrit la coopération.
- **Jugement de cotation.** Colonne A : 1 — mot décisif ambigu dans un passage doctrinal sensible ; borne 0 si l'on tient « in proprio campo » et la coopération pour levant l'ambiguïté dès la lecture stricte. Colonne B : 0 — verrous présents et cités (« in proprio campo », « sanam cooperationem », service des mêmes hommes, vocation éternelle, jugement moral public de l'Église) ; continuité démontrée ; borne 1 si l'on exige en outre l'énoncé explicite de la subordination indirecte des fins, absent du texte. La norme préconciliaire ultime confirme le cadre : *Ci riesce* déclare que l'Église « per principio, ossia in tesi, non può approvare la completa separazione fra i due Poteri » (« par principe, c'est-à-dire en thèse, ne peut approuver la séparation complète des deux pouvoirs », traduction de travail) — or *Gaudium et spes* ne professe pas cette séparation complète et prescrit la coopération.[^15]

### 8.5 Conciliation avec le libéralisme moderne (L12 : A = 1 ; B = 1)

- **Constat textuel.** § 41 : « Ecclesia ergo, vi Evangelii sibi concrediti, iura hominum proclamat et hodierni temporis dynamismum, quo haec iura undique promoventur, agnoscit et magni aestimat » (« L'Église, en vertu de l'Évangile qui lui est confié, proclame les droits des hommes, et elle reconnaît et estime grandement le dynamisme de notre temps qui promeut partout ces droits »). § 44 : l'Église reconnaît « quantum ex humani generis historia et evolutione acceperit » (« tout ce qu'elle a reçu de l'histoire et de l'évolution du genre humain »). § 92 : dialogue qui « n'exclut personne ». Ces marqueurs sont propres au critère et distincts des faits déjà cotés sous L4-L6 (règle de non-double comptage).
- **Ce que le texte n'affirme pas.** Il ne déclare nulle part que l'Église doive se réconcilier avec le libéralisme dans les points condamnés, ni que les condamnations seraient dépassées : « Quanta cura », « Syllabus », « liberalism- » : 0 occurrence ; le § 21 réprouve les doctrines contraires « sicut antehac reprobavit » ; le § 37 rappelle « Nolite conformari huic saeculo » (« Ne vous conformez pas à ce siècle ») ; le § 44 précise que l'Église reçoit du monde « non quasi aliquid in constitutione a Christo sibi data deesset » (« non que quelque chose manque à la constitution que le Christ lui a donnée »).
- **Inférence.** L'assomption ample des catégories modernes (droits de l'homme, dynamisme du temps, nouvel humanisme, dialogue universel) sans articulation explicite avec les condamnations de *Syllabus* 80 — « Romanus Pontifex potest ac debet cum progressu, cum liberalismo et cum recenti civilitate sese reconciliare et componere » (proposition condamnée : « Le Pontife romain peut et doit se réconcilier et transiger avec le progrès, le libéralisme et la civilisation moderne ») — laisse indéterminé le rapport du texte aux points condamnés.[^16]
- **Réception possible.** Lecture de la constitution comme « réconciliation avec le monde moderne » au sens de la proposition 80.
- **Jugement de cotation.** Colonne A : 1 — silence qualifié sur l'articulation, contrôlé lexicalement ; borne haute 2 si l'on juge que le programme de dialogue présuppose la caducité des condamnations, lecture que le § 21 et le § 37 empêchent d'établir. Colonne B : 1 — verrous de purification présents (§ 41 : le mouvement des droits doit être « adversus omnem speciem falsae autonomiae tutandus », « protégé contre toute espèce de fausse autonomie » ; § 58 : l'Évangile « purifie et élève sans cesse les mœurs des peuples » ; note officielle 142 citant *Libertas praestantissimum* contre les doctrines « specie falsae libertatis »), mais rapport explicite aux condamnations politico-religieuses absent : tension non résolue ; borne 0 si l'on tient ces verrous pour équivalents à l'articulation requise.

### 8.6 Critères non engagés (notes 0 dans les deux colonnes)

- **Positivisme moral ou juridique (L2).** Le contraire est affirmé : l'autorité appartient « ad ordinem a Deo praefinitum » (§ 74) ; le bien commun est « réglé en premier lieu par la loi éternelle » (§ 78 : « primaria quidem sua ratione lege aeterna regatur ») ; le droit naturel des gens a une « valeur permanente » et les actes qui lui contreviennent délibérément sont « scelesta », des crimes, sans que l'obéissance aveugle excuse (§ 79).
- **Indifférentisme (L3).** Le contraire est affirmé : « nec aliud nomen sub caelo datum esse hominibus, in quo oporteat eos salvos fieri » (§ 10, citant Actes 4, 12 : « aucun autre nom sous le ciel n'a été donné aux hommes, par lequel il faille être sauvés ») ; « Haec sane caritas et benignitas nequaquam indifferentes erga veritatem et bonum nos reddere debent... inter errorem, semper reiciendum, et errantem » (§ 28 : la charité ne rend « nullement indifférents envers la vérité », il faut distinguer « l'erreur, toujours à rejeter, et l'errant »). Le § 92 (« pretiosa elementa religiosa » dans les traditions non chrétiennes) relève du garde-fou de la matrice : la reconnaissance d'éléments de vérité ne se cote pas.
- **Subordination de l'Église (L7) et Église réduite au privé (L8).** Le contraire est affirmé : l'Église est « in hoc mundo ut societas constituta et ordinata » (§ 40, reprenant *Lumen gentium* 8) ; « Semper autem et ubique ei fas sit cum vera libertate fidem praedicare, socialem suam doctrinam docere, munus suum inter homines expedite exercere necnon iudicium morale ferre, etiam de rebus quae ordinem politicum respiciunt » (§ 76) ; présence dans la communauté des nations par ses « institutiones publicas » (§ 89). La renonciation volontaire à l'exercice de certains droits acquis (§ 76) suppose ces droits légitimes et n'est pas une thèse sur leur inexistence.
- **Souveraineté populaire absolutisée (L9).** Le § 74 laisse « la détermination du régime et la désignation des gouvernants » à la libre volonté des citoyens tout en fondant l'autorité dans l'ordre divin : c'est le cadre de *Diuturnum illud*, qui admet que les gouvernants « posse in quibusdam caussis voluntate iudicioque deligi multitudinis, non adversante neque repugnante doctrina catholica » (« peuvent en certains cas être choisis par la volonté et le jugement de la multitude, sans que la doctrine catholique s'y oppose », traduction de travail).[^17]
- **Éducation (L10).** Droit des parents (§ 52), famille « mère et nourrice » de l'éducation (§ 61), exigence d'une « formatio religiosa vel saltem integra moralis institutio » (§ 87). Rien ne soustrait l'éducation à l'Église.
- **Mariage (L11).** « Ipse vero Deus est auctor matrimonii » (§ 48 : « Dieu lui-même est l'auteur du mariage ») ; le lien sacré « non ex humano arbitrio pendet » (« ne dépend pas de l'arbitre humain ») ; l'amour conjugal ratifié par le sacrement est « indissolubiliter fidelis » et « ab omni adulterio et divortio alienus » (§ 49) ; le divorce est compté parmi les défigurations (§ 47 : « divortii lue », « la peste du divorce ») ; les époux doivent se conformer « à la loi divine, dociles envers le Magistère de l'Église » (§ 50) ; le pouvoir civil doit reconnaître et protéger « la vraie nature » du mariage (§ 52). Verrous complets ; aucune sécularisation.

### 8.7 Conclusion rédigée

- **Ce que la colonne A établit.** Confrontée sans présomption d'harmonisation à la norme préconciliaire stricte, la constitution présente cinq ambiguïtés de niveau 1, aucune thèse condamnée de niveau 2 ou 3 : un climat lexical d'autonomie et de conscience (L1), des droits civils en matière religieuse affirmés sans définition (L4), le silence sur le devoir public des sociétés envers la vraie religion dans un chapitre politique ex professo (L5), la formule « indépendantes et autonomes » (L6), et l'assomption des catégories modernes sans articulation avec les condamnations antérieures (L12). Score 13/90, classe « tendances libérales », près du seuil bas de cette classe.
- **Ce que la colonne B démontre ou ne démontre pas.** Les verrous textuels démontrent la continuité pour la conscience (loi reçue, normes objectives, loi divine) et pour la distinction des deux communautés (domaine propre, saine coopération, mission publique de l'Église). Ils ne suffisent pas à démontrer la continuité pour la liberté en matière religieuse (sens du droit non défini), pour le devoir religieux de l'État (verrou absent) et pour le rapport au libéralisme moderne (articulation absente) : tension non résolue, score 8/90, classe « aucun indice libéral sérieux » avec tensions résiduelles.
- Ce score ne mesure ni les intentions des Pères conciliaires, ni la validité du texte, ni sa qualification canonique, ni sa réception ; il dit seulement ce que la matrice locale permet d'établir sur le texte latin lu.

## 9. Tensions signalées non tranchées

1. **§ 73 et propositions 78-79 du *Syllabus*.** L'approbation d'un ordre politico-juridique garantissant la profession publique de « sa religion » demande une articulation avec la condamnation de la « liberté civile de tout culte » ; cette articulation relève du dossier *Dignitatis humanae* (texte auquel la présente fiche ne recourt pas comme verrou, faute de renvoi dans *Gaudium et spes*) et d'une herméneutique magistérielle qui excède la matrice.
2. **Silence du chapitre IV sur le devoir public envers la vraie religion et *Immortale Dei* § 3.** Le texte fonde l'autorité en Dieu mais ne reprend pas le devoir du culte public ; savoir si l'omission vaut abandon, réserve pastorale ou déplacement de perspective n'est pas tranchable par la seule cotation.
3. **« Independentes et autonomae » (§ 76) et « ordinata colligatio » (*Immortale Dei* § 6).** La coopération saine recouvre-t-elle la liaison ordonnée des deux puissances et l'ordination indirecte des fins ? Le texte ne le précise pas.
4. **Portée doctrinale différenciée.** La note officielle (1) soumet la seconde partie — où se trouvent les passages cotés L4, L5, L6 — à la prise en compte des « circonstances changeantes » ; la pondération entre énoncé de principe et orientation pastorale contingente reste une question d'interprétation théologique, non de cotation.

## 10. Glossaire minimal

- **Indifférentisme** : doctrine selon laquelle les religions se valent devant Dieu ou conduisent également au salut.
- **Droit public chrétien** : doctrine préconciliaire des devoirs publics des sociétés et des États envers Dieu et la vraie religion.
- **Immunité de coercition** : protection négative contre la contrainte extérieure en matière religieuse ; à distinguer d'un droit positif de professer l'erreur.
- **Droit à l'erreur** : prétendu droit moral ou civil illimité de professer et propager l'erreur religieuse ; thèse condamnée, distincte de la tolérance civile et de l'immunité de coercition.
- **Tolérance civile** : fait de ne pas empêcher un mal (ici l'exercice d'un culte faux) en vue d'un bien supérieur ou pour éviter un mal plus grand ; elle n'implique aucune approbation morale.
- **Société parfaite** : société possédant en propre tous les moyens de sa fin ; l'Église et la communauté politique le sont chacune dans leur ordre.
- **Silence qualifié** : absence, lexicalement contrôlée, d'un verrou doctrinal à l'endroit où le sujet traité l'exigeait ; il fonde une note 1.
- **Verrou de continuité** : passage, clause ou distinction textuellement identifiable qui exclut la thèse condamnée.
- **Présupposé nécessaire** : thèse non énoncée mais sans laquelle le propos du texte ne tient pas ; il fonde une note 2.

## 11. Limites

- **Codeur unique** : analyse à codeur unique, sans mesure de fiabilité inter-codeurs.
- **Langue** : langue de référence latine lue intégralement ; les traductions données sont des traductions de travail (la traduction française locale a servi d'aide de lecture) ; aucun mot décisif n'a été tranché sur traduction.
- **Genre** : constitution pastorale dotée d'une clause herméneutique officielle (note 1) ; la cotation traite les énoncés comme faits de texte sans trancher leur degré d'engagement doctrinal respectif.
- **Ce que la matrice ne mesure pas** : le modernisme (fiche séparée requise le cas échéant), la validité ou l'autorité canonique du texte, les intentions et la culpabilité des personnes, la réception postconciliaire, et l'herméneutique d'ensemble entre Vatican II et le magistère antérieur, qui relève d'un dossier de tensions.
- **Bornes des fourchettes** : les bornes hautes (A 21, B 10) sont des bornes de lecture sévère, non des scores ; les conditions de chaque borne sont indiquées critère par critère.

## Notes

[^1]: Concile Vatican II, constitution pastorale *Gaudium et spes*, 7 décembre 1965, texte latin officiel : `sources/magistere/vatican2/langue-reference-latin/16-gaudium-et-spes_lt.md` (transcription de la page officielle vatican.va, <https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19651207_gaudium-et-spes_lt.html>) ; note officielle (1) en fin de document. Extraits rassemblés dans `liberalisme/04-analyses/vatican2/fiches-v3/extraits/extraits-04-gaudium-et-spes.md`.
[^2]: Traduction de travail française locale : `sources/magistere/vatican2/traduction-travail-fr/16-gaudium-et-spes_fr.md`, consultée pour les §§ 26, 73, 74 et 76.
[^3]: Matrice : `liberalisme/03-matrice/matrice-evaluation-liberalisme.md`. Base normative : `liberalisme/01-magistere/base-normative-liberalisme.md`. Manifest des sources normatives locales : `liberalisme/05-sources/00-MANIFEST-SOURCES-NORMATIVES-LIBERALISME.md`. Borne du corpus : décision ADR-0002 (2026-07-10).
[^4]: Contrôles exécutés le 2026-07-10 sur `sources/magistere/vatican2/langue-reference-latin/16-gaudium-et-spes_lt.md` ; motifs et comptes reproduits dans le tableau ; les localisations d'articles ont été vérifiées à la lecture.
[^5]: *Gaudium et spes* §§ 16, 28, 92 ; texte latin local cité, traductions de travail dans le fichier d'extraits.
[^6]: *Gaudium et spes* §§ 26, 59, 74, 78.
[^7]: *Gaudium et spes* §§ 76 et 89.
[^8]: *Gaudium et spes* § 21 et § 65 avec note officielle 142, laquelle cite Léon XIII, *Libertas praestantissimum*, 20 juin 1888 : ASS 20 (1887-88), p. 597 ss. — fichier local : `sources/magistere/preconciliaire/langue-reference-latin/libertas-praestantissimum-1888-la.md`.
[^9]: Comptes : « autonom- » 14 occurrences ; « conscienti- » 39 occurrences (voir section 3).
[^10]: Sources normatives du critère : *Syllabus errorum*, propositions 3-4 et 15 (local : `sources/magistere/preconciliaire/langue-reference-latin/syllabus-errorum-1864-la.md`, la proposition 15 y est : « Liberum cuique homini est eam amplecti ac profiteri religionem, quam rationis lumine quis ductus veram putaverit ») ; Léon XIII, *Libertas praestantissimum* (fichier local cité note 8), sur la loi éternelle comme fondement de la loi naturelle.
[^11]: *Gaudium et spes* §§ 26 et 73 ; latin et traductions dans le fichier d'extraits, sections §§ 26 et 73.
[^12]: Pie IX, *Quanta cura*, 8 décembre 1864, fichier local : `sources/magistere/preconciliaire/langue-reference-latin/quanta-cura-1864-la.md` (passage sur le « deliramentum », vérifié) ; *Syllabus errorum*, propositions 77-79, fichier local cité note 10 (propositions vérifiées : 77 « Aetate hac nostra non amplius expedit, religionem Catholicam haberi tamquam unicam status religionem... » ; 78 « ...liceat publicum proprii cuiusque cultus exercitium habere » ; 79 « ...civilem cuiusque cultus libertatem... »).
[^13]: Léon XIII, *Immortale Dei*, 1er novembre 1885, § 3, fichier local : `sources/magistere/preconciliaire/langue-reference-latin/immortale-dei-1885-la.md` (passage vérifié) ; voir aussi Pie XI, *Quas primas* (1925), local : `sources/magistere/preconciliaire/langue-reference-latin/quas-primas-1925-la.md`, pour la royauté sociale du Christ.
[^14]: *Syllabus errorum*, proposition 55 (vérifiée au fichier local : « Ecclesia a Statu, Statusque ab Ecclesia seiungendus est », « L'Église doit être séparée de l'État, et l'État de l'Église ») ; Pie X, *Vehementer nos* (1906), local : `sources/magistere/preconciliaire/langue-reference-latin/vehementer-nos-1906-la.md` ; Léon XIII, *Immortale Dei* § 6 (passage vérifié, cité dans le fichier d'extraits).
[^15]: Pie XII, *Ci riesce*, 6 décembre 1953, fichier local : `sources/magistere/preconciliaire/langue-reference-it/ci-riesce-1953-it.md` (passage vérifié ; italien, langue de référence confirmée). Le même discours fonde la distinction tolérance/approbation : « ciò che non risponde alla verità e alla norma morale, non ha oggettivamente alcun diritto nè all'esistenza, nè alla propaganda, nè all'azione », et « il non impedirlo... può nondimeno essere giustificato nell'interesse di un bene superiore e più vasto » (traductions de travail au fichier d'extraits).
[^16]: *Syllabus errorum*, proposition 80, vérifiée au fichier local : « Romanus Pontifex potest ac debet cum progressu, cum liberalismo et cum recenti civilitate sese reconciliare et componere. »
[^17]: Léon XIII, *Diuturnum illud*, 29 juin 1881, fichier local : `sources/magistere/preconciliaire/langue-reference-latin/diuturnum-illud-1881-la.md` (passage vérifié : « Quo sane delectu designatur princeps, non conferuntur iura principatus », « par ce choix est désigné le prince, mais ne sont pas conférés les droits du principat »).
