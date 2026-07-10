# Fiche v3 — Sacrosanctum Concilium selon la matrice du libéralisme

Version 3 du 2026-07-10 — protocole uniformisé (ADR-0001 à 0004).
Sources normatives : corpus préconciliaire local en langue de référence (`sources/magistere/preconciliaire/`, manifest `liberalisme/05-sources/00-MANIFEST-SOURCES-NORMATIVES-LIBERALISME.md`), clos au 11 octobre 1962.

> Analyse reconstruite depuis les sources primaires, la langue de référence et la matrice ou le référentiel local applicable ; les connaissances générales du modèle ne sont pas utilisées comme preuve.

## 1. Identification

- Texte : *Sacrosanctum Concilium*, constitution sur la sainte liturgie.
- Auteur / institution : concile Vatican II, promulguée par Paul VI avec les Pères conciliaires.
- Date : 4 décembre 1963 (postérieure au 11 octobre 1962 : la double colonne A/B est obligatoire).
- Genre : constitution conciliaire, matière principalement disciplinaire et doctrinale sur le culte.
- Langue de référence : latin promulgué, lu intégralement (préface, articles 1 à 130, appendice sur la révision du calendrier, formule de promulgation, *vacatio legis*, notes officielles 1 à 42).
- Traduction de travail : version française locale, utilisée comme aide de lecture seulement.
- Texte entier lu : oui, sur le latin.[^1]

## 2. Question de recherche et cadrage

Ce texte affirme-t-il, présuppose-t-il ou rend-il ambiguës des thèses libérales condamnées par le magistère préconciliaire (de *Mirari vos*, 1832, à l'ouverture de Vatican II, 11 octobre 1962) ? La continuité est-elle démontrée, seulement possible, ou non démontrée ?

La matrice locale mesure douze critères pondérés sur 90 points : autonomie de la conscience contre Dieu, positivisme moral ou juridique, indifférentisme religieux, droit illimité de l'erreur, neutralité religieuse de l'État, séparation de l'Église et de l'État comme principe, subordination de l'Église au pouvoir civil, négation de l'Église comme société parfaite, souveraineté populaire absolutisée, éducation sécularisée, mariage sécularisé, conciliation doctrinale avec le libéralisme moderne.[^2] Elle ne mesure pas le modernisme, ni la validité canonique du texte, ni la prudence pastorale de la réforme liturgique, ni les intentions des auteurs.

La cotation distingue soigneusement cinq notions voisines : la tolérance civile (supporter un mal pour éviter un mal plus grand), l'immunité de coercition (protection négative contre une contrainte injuste), l'approbation morale (juger une chose bonne), le droit à l'erreur (prétendu droit moral ou civil de professer le faux) et l'indifférentisme (traiter les religions comme équivalentes devant Dieu). Seules les trois dernières, affirmées ou présupposées, engagent les critères.

*Pacem in terris* (11 avril 1963) et *Dignitatis humanae* (1965) sont hors norme : elles ne servent ici ni à charge ni à décharge.[^3]

Formule anti-biais canonique, verbatim : « Analyse reconstruite depuis les sources primaires, la langue de référence et la matrice ou le référentiel local applicable ; les connaissances générales du modèle ne sont pas utilisées comme preuve. »

Traçabilité : pour chaque point instruit, la fiche distingue le constat textuel, ce que le texte n'affirme pas, l'inférence, la réception possible et le jugement de cotation ou de continuité.

## 3. Contrôle lexical chiffré sur le latin

Le texte est une constitution liturgique : la plupart des critères de la matrice reposent ici sur des silences. Tout silence coté exige un contrôle lexical chiffré. Les comptes suivants ont été obtenus par recherche insensible à la casse (`rg -i`) sur le fichier latin local intégral.[^4]

| Critère concerné | Termes cherchés (latin) | Occurrences | Observation |
|---|---|---:|---|
| L1 | `conscientia` (toutes formes du substantif) | 0 | Le mot « conscience » (norme morale) est absent. |
| L1 | `consci*` (`conscia`, `consciam`, `conscie`, `conscii`) | 4 | Toutes qualifient la participation « consciente » des fidèles à la liturgie (art. 11, 14, 48, 79), aucune ne porte sur la conscience comme norme. |
| L2 | `positivism*`, `maioritas`, `opinio publica` | 0 | Aucune thèse sur la source du droit. |
| L3 | `religio` (substantif seul, toutes formes) | 0 | Les 21 occurrences de la chaîne `religio` relèvent de `religiosus`, `religiose` (vie religieuse, sens religieux) ; le texte ne compare jamais des religions. |
| L3 | `indifferent*` | 0 | — |
| L3 | `seiunct*` | 2 | Une occurrence rituelle (art. 74) ; une pour les « frères séparés de la communion du Siège apostolique » (appendice). |
| L4 | `libertas`, `libertatis`, `libertatem` | 0 | Aucune liberté civile n'est revendiquée. |
| L4 | `liberum`, `liber` (adjectif, mot entier) | 1 | Art. 123 : libre exercice de l'art dans l'Église, sous condition (`dummodo`). |
| L4 | `tolerant*` | 0 | — |
| L5-L6 | `civil*` | 3 | Art. 32 (honneurs dus aux autorités civiles) ; appendice (société civile, calendrier, deux fois). |
| L5-L6 | `separat*`, `neutral*` | 0 | Aucune thèse de séparation ou de neutralité. |
| L7 | `Ecclesiae auctoritate unice` | 1 | Art. 22 § 1 : la liturgie dépend uniquement de l'autorité de l'Église. |
| L9 | `democrat*`, `suffrag*`, `maioritas` | 0 | `populus` (mot entier, 7 occurrences) désigne toujours le peuple chrétien en liturgie. |
| L10 | `educatio*` | 0 | La formation (clercs, musiciens) relève de `institutio`, toujours sous autorité ecclésiastique. |
| L11 | `matrimoni*` | 4 | Art. 77-78 : révision du rite du mariage. `divort*` : 0 ; `contract*` : 0 (hormis `contrahentium consensum`, le consentement des contractants reçu par le prêtre). |
| L12 | `liberalis*`, `modern*` | 0 | Le mot « libéralisme » et l'adjectif « moderne » sont absents. |
| L12 | `accommod*` / `aptat*` / `instaurat*` / `nostrae aetatis` / `hodiern*` / `progress*` | 12 / 9 / 13 / 4 / 2 / 3 | Vocabulaire d'adaptation abondant, dont l'objet est toujours rituel ou disciplinaire (voir point instruit n° 1). |

## 4. Grille des douze critères

Colonne A : norme préconciliaire stricte. Colonne B : continuité justifiée par verrous textuels. Fourchette : notes minimale et maximale défendables.

| Critère | Objet | A | Fourchette A | B | Fourchette B | Coef. | Points A | Points B | Justification résumée |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| L1 | Autonomie conscience/raison | 0 | 0 | 0 | 0 | 3 | 0 | 0 | Sujet absent (contrôle lexical : `conscientia` 0) ; les fidèles doivent accorder leur âme à la voix de la liturgie et coopérer à la grâce (art. 11). |
| L2 | Positivisme moral/juridique | 0 | 0 | 0 | 0 | 3 | 0 | 0 | Sujet absent ; la partie immuable de la liturgie est d'institution divine (art. 21). |
| L3 | Indifférentisme religieux | 0 | 0 | 0 | 0 | 3 | 0 | 0 | Contraire affirmé : annonce du seul vrai Dieu, conversion et pénitence demandées à tous (art. 9) ; appel de tous dans le sein de l'Église (art. 1) ; exclusion des superstitions et erreurs (art. 37). |
| L4 | Droit illimité de l'erreur | 0 | 0 | 0 | 0 | 3 | 0 | 0 | Aucune liberté civile revendiquée (`libertas` 0) ; le seul « droit » des personnes est le droit baptismal, intra-ecclésial, de participation (art. 14). |
| L5 | Neutralité religieuse de l'État | 0 | 0 | 0 | 0 | 3 | 0 | 0 | Sujet absent ; faits de texte contraires à une neutralité principielle : honneurs liturgiques dus aux autorités civiles (art. 32), prière publique pour les gouvernants (art. 53). |
| L6 | Séparation Église-État en principe | 0 | 0 | 0 | 0 | 2 | 0 | 0 | Sujet absent (`separat*` 0) ; l'appendice sur le calendrier civil est une non-opposition conditionnée, non un principe (point instruit n° 2). |
| L7 | Subordination de l'Église | 0 | 0 | 0 | 0 | 3 | 0 | 0 | Contraire affirmé : la liturgie dépend « uniquement » (`unice`) de l'autorité de l'Église — Siège apostolique, évêques (art. 22) ; aucune instance civile dans la chaîne d'autorité. |
| L8 | Église réduite au privé | 0 | 0 | 0 | 0 | 2 | 0 | 0 | Contraire affirmé : le culte public intégral est exercé par le Corps mystique (art. 7) ; les actions liturgiques ne sont pas des actions privées (art. 26). |
| L9 | Souveraineté populaire absolue | 0 | 0 | 0 | 0 | 2 | 0 | 0 | Sujet absent ; la « participation active » du peuple est liturgique, jamais politique (garde-fou de la matrice respecté). |
| L10 | Éducation sécularisée | 0 | 0 | 0 | 0 | 2 | 0 | 0 | Sujet absent ; la formation liturgique (séminaires, écoles) reste entièrement sous autorité ecclésiastique (art. 14-19, 115). |
| L11 | Mariage sécularisé | 0 | 0 | 0 | 0 | 2 | 0 | 0 | Contraire supposé et affirmé : le mariage est sacrement conférant la grâce (art. 77), célébré dans la messe (art. 78), consentement reçu par le prêtre selon la règle ferme (`firma lege`) ; `divort*` 0. |
| L12 | Conciliation avec le libéralisme | 0 | 0-1 | 0 | 0 | 2 | 0 | 0 | Le programme d'adaptation vise les seules parties mutables de la discipline liturgique, sous verrous textuels immédiats (art. 1, 4, 21, 23, 37) ; ni le libéralisme ni les condamnations antérieures ne sont mentionnés (point instruit n° 1). |

Lecture de la fourchette du critère L12, colonne A : la borne haute 1 ne serait défendable que si l'on traitait le vocabulaire récurrent d'adaptation (`accommod*` 12, `aptat*` 9, `instaurat*` 13, `nostrae aetatis` 4) comme un vocabulaire flottant doctrinalement significatif malgré son objet exclusivement rituel et disciplinaire. Cette condition échoue : les verrous sont textuels, immédiats et répétés (voir point instruit n° 1). La note retenue est 0. Toutes les autres fourchettes sont stables à 0.

## 5. Scores et calcul

Calcul de la colonne A (note × coefficient, critère par critère) :

```text
L1  : 0 × 3 = 0
L2  : 0 × 3 = 0
L3  : 0 × 3 = 0
L4  : 0 × 3 = 0
L5  : 0 × 3 = 0
L6  : 0 × 2 = 0
L7  : 0 × 3 = 0
L8  : 0 × 2 = 0
L9  : 0 × 2 = 0
L10 : 0 × 2 = 0
L11 : 0 × 2 = 0
L12 : 0 × 2 = 0
Total A = 0 / 90
```

Calcul de la colonne B : mêmes notes, mêmes coefficients.

```text
Total B = 0 / 90
```

Fourchette globale : colonne A de 0 à 2 / 90 (borne haute : L12 coté 1 × 2 sous la condition écartée ci-dessus) ; colonne B de 0 à 0 / 90.

Classification A : **aucun indice libéral sérieux** (0-9).
Classification B : **aucun indice libéral sérieux** (0-9).

## 6. Drapeaux rouges

| Drapeau | Condition de déclenchement | Résultat |
|---|---|---|
| 1 | L3 = 3 (équivalence explicite des religions) | Non déclenché (L3 = 0). |
| 2 | L4 = 3 et L5 ≥ 2 | Non déclenché (L4 = 0, L5 = 0). |
| 3 | L7 = 3 (subordination explicite de l'Église) | Non déclenché (L7 = 0) ; le contraire est affirmé (art. 22 § 1). |
| 4 | L5 = 3 ou L6 = 3 dans un texte doctrinal central | Non déclenché (L5 = 0, L6 = 0) ; la clause d'exception postconciliaire n'a pas à être examinée. |
| 5 | L12 = 3 avec négation des condamnations antérieures | Non déclenché (L12 = 0) ; aucune condamnation antérieure n'est mentionnée ni disqualifiée. |

Aucun drapeau rouge n'est activé ; aucune classification minimale n'est imposée.

## 7. Points instruits (taxonomie de traçabilité)

### Point n° 1 — le programme d'adaptation « aux nécessités de notre époque » (critère L12)

- Constat textuel : le concile se propose « eas institutiones quae mutationibus obnoxiae sunt, ad nostrae aetatis necessitates melius accommodare » (« de mieux adapter aux nécessités de notre époque celles des institutions qui sont sujettes à des changements », art. 1) ; la liturgie « constat parte immutabili, utpote divinitus instituta, et partibus mutationi obnoxiis » (« comporte une partie immuable, celle qui est d'institution divine, et des parties sujettes au changement », art. 21) ; les innovations ne se font que « nisi vera et certa utilitas Ecclesiae id exigat » (« que si l'utilité de l'Église les exige vraiment et certainement »), avec croissance organique depuis les formes existantes (art. 23) ; la révision des rites se fait « ad mentem sanae traditionis » (« dans l'esprit d'une saine tradition », art. 4) ; ce qui est lié « superstitionibus erroribusque » (« à des superstitions et à des erreurs ») est exclu de l'admission des coutumes (art. 37).[^5]
- Ce que le texte n'affirme pas : il ne dit pas que l'Église doive se réconcilier avec le libéralisme moderne (`liberalis*` : 0 occurrence) ; il ne dit pas que les condamnations magistérielles antérieures seraient dépassées ; il n'érige pas l'adaptation au monde en norme de la doctrine publique — l'objet de chaque adaptation est un rite, un livre, une rubrique ou une discipline.
- Inférence : le texte fait de l'adaptation un principe de réforme liturgique, non un principe doctrinal ; l'inférence vers la proposition condamnée 80 du *Syllabus* (« le Pontife romain peut et doit se réconcilier avec le progrès, le libéralisme et la civilisation récente »)[^6] n'est pas nécessaire, ni même naturelle, puisque le domaine visé est expressément le mutable disciplinaire.
- Réception possible : un usage extensif du vocabulaire d'adaptation pourrait, hors du texte, servir un programme d'accommodation doctrinale ; cette réception n'est pas portée par le texte, qui la verrouille (art. 4, 21, 23, 37).
- Jugement de cotation : note 0 dans les deux colonnes ; le garde-fou du critère (user d'institutions modernes n'est pas coté si les principes condamnés sont rejetés ou encadrés) s'applique pleinement.

### Point n° 2 — la déclaration sur le calendrier civil (critères L5 et L6)

- Constat textuel : le concile « declarat se non obsistere inceptis quae conferant ad calendarium perpetuum in societatem civilem inducendum » (« déclare qu'il ne s'oppose pas aux projets qui visent à introduire dans la société civile un calendrier perpétuel »), mais seulement pour les systèmes « quae hebdomadam septem dierum cum dominica servant et tutantur » (« qui observent et sauvegardent la semaine de sept jours avec le dimanche »), sauf raisons très graves « de quibus Apostolica Sedes iudicium ferat » (« dont le Siège apostolique aurait à juger », appendice).[^7]
- Ce que le texte n'affirme pas : il n'affirme aucune indifférence religieuse de la société civile ; il ne cède aucune compétence sur le culte au pouvoir civil.
- Inférence : la non-opposition est une tolérance prudentielle conditionnée ; l'Église garde le jugement sur la matière religieuse du calendrier (le dimanche) et réserve la décision finale au Siège apostolique.
- Réception possible : nulle lecture sérieuse ne peut tirer de ce passage une neutralité religieuse de l'État ; la condition posée protège précisément l'institution religieuse du dimanche dans la société civile.
- Jugement de cotation : note 0 dans les deux colonnes pour les critères L5 et L6.

### Point n° 3 — l'union des croyants dans le Christ et les « frères séparés » (critère L3)

- Constat textuel : le concile veut favoriser « quidquid ad unionem omnium in Christum credentium conferre potest » (« tout ce qui peut contribuer à l'union de tous ceux qui croient au Christ ») et, dans la même phrase, fortifier « quidquid ad omnes in sinum Ecclesiae vocandos conducit » (« tout ce qui concourt à appeler tous les hommes dans le sein de l'Église », art. 1) ; l'appendice désigne les non-catholiques intéressés à la date de Pâques comme « fratribus ab Apostolicae Sedis communione seiunctis » (« frères séparés de la communion avec le Siège apostolique ») ; l'article 9 affirme que l'Église annonce le salut aux non-croyants « ut omnes homines solum Deum verum... cognoscant et a viis suis convertantur » (« pour que tous les hommes connaissent le seul vrai Dieu... et se convertissent de leurs voies »).[^8]
- Ce que le texte n'affirme pas : il ne dit nulle part que les religions ou confessions seraient équivalentes ; le substantif `religio` n'apparaît même pas (contrôle lexical, section 3).
- Inférence : le vocabulaire de fraternité est subordonné au constat de séparation (« seiunctis ») et à la finalité de l'appel de tous dans l'Église.
- Réception possible : une lecture œcuméniste extensive du terme « frères » resterait extérieure au texte, qui n'accorde ici qu'un assentiment pratique sur une date.
- Jugement de cotation : note 0 dans les deux colonnes ; conformément au protocole, la reconnaissance d'un lien avec des chrétiens séparés ne suffit pas à coter l'indifférentisme, surtout quand la conversion est prêchée par ailleurs (art. 9).

### Point n° 4 — le libre exercice de l'art de notre temps dans l'Église (critères L4 et L12)

- Constat textuel : « Nostrorum etiam temporum atque omnium gentium et regionum ars liberum in Ecclesia exercitium habeat, dummodo sacris aedibus sacrisque ritibus debita reverentia debitoque honore inserviat » (« Que l'art de notre époque... ait lui aussi, dans l'Église, liberté de s'exercer, pourvu qu'il serve les édifices et les rites sacrés avec le respect et l'honneur qui leur sont dus », art. 123) ; les évêques doivent écarter des lieux saints les œuvres « quae fidei et moribus, ac christianae pietati repugnent » (« qui répugnent à la foi et aux mœurs, et à la piété chrétienne », art. 124).[^9]
- Ce que le texte n'affirme pas : il n'affirme aucun droit de l'erreur ni aucune liberté d'expression illimitée ; la « liberté » concerne les styles artistiques au service du culte.
- Inférence : la clause « dummodo » (« pourvu que ») et le pouvoir épiscopal d'exclusion font de cette liberté une admission conditionnée par l'autorité de l'Église, l'inverse structurel d'un droit illimité.
- Réception possible : un usage laxiste de l'article 123 en matière d'art sacré relèverait de l'application, non du texte.
- Jugement de cotation : note 0 dans les deux colonnes.

## 8. Test de continuité

| Verrou | Présent ? | Citation / justification | Silence résiduel |
|---|---|---|---|
| Devoir envers la vérité religieuse | Présent | Art. 9 : le seul vrai Dieu doit être connu de tous, conversion et pénitence ; art. 37 : exclusion des superstitions et des erreurs. | Aucun. |
| Liberté comme immunité de coercition, non droit à l'erreur | Non topique | Aucune liberté civile n'est revendiquée (`libertas` : 0) ; le sujet n'exigeait pas de verrou. | Silence non qualifié (hors sujet). |
| Limites par ordre moral objectif et bien commun | Présent dans l'ordre propre du texte | Art. 37 : la foi et le bien de toute la communauté limitent l'adaptation ; art. 124 : exclusion des œuvres contraires à la foi et aux mœurs. | Aucun. |
| Droits propres et mission publique de l'Église | Présent | Art. 22 § 1 : la liturgie dépend uniquement de l'autorité de l'Église ; art. 7 : culte public intégral du Corps mystique. | Aucun. |
| Devoirs de l'autorité civile envers Dieu / vraie religion | Non topique | Le texte ne traite pas du statut civil de la religion ; faits de texte compatibles avec l'ordre chrétien : honneurs liturgiques aux autorités civiles (art. 32), prière pour les gouvernants (art. 53), sauvegarde du dimanche dans le calendrier civil (appendice). | Silence non qualifié (hors sujet). |
| Rapport explicite aux condamnations antérieures | Non topique | Le texte n'aborde aucun point condamné ; aucun rapport n'était requis. | Silence non qualifié (hors sujet). |

Statut de la continuité : **continuité démontrée**. Aucune thèse condamnée n'est affirmée, présupposée ni rendue ambiguë ; sur les marges où le texte touche au monde contemporain (adaptation, calendrier civil, art moderne), les verrous sont présents dans le texte même et cités ci-dessus. Les silences constatés sont des silences non qualifiés : une constitution liturgique n'exigeait pas de traiter la liberté religieuse civile ni le régime de l'État.

## 9. Jugement motivé

**Ce que la colonne A établit.** Confronté directement à la norme préconciliaire stricte — sans présomption d'harmonisation —, le texte n'engage aucun des douze critères. Trois critères reçoivent la note 0 par affirmation du contraire : l'indifférentisme est contredit par l'annonce du seul vrai Dieu et l'appel de tous à la conversion et dans le sein de l'Église (art. 1, 9) ; la subordination de l'Église est contredite par la dépendance exclusive de la liturgie envers l'autorité ecclésiastique (art. 22) ; la réduction de l'Église au privé est contredite par le culte public intégral du Corps mystique (art. 7, 26). Les autres critères reçoivent la note 0 par absence de la matière, établie par contrôle lexical chiffré (section 3). Les quatre candidats sérieux à charge — programme d'adaptation, calendrier civil, frères séparés, liberté de l'art — ont été instruits un par un (section 7) : chacun porte son verrou dans le texte même.

**Ce que la colonne B démontre ou ne démontre pas.** Aucune baisse n'était à justifier, la colonne A étant déjà à zéro. La colonne B constate que les verrous existent positivement : distinction de l'immuable d'institution divine et du mutable (art. 21), critère de l'utilité vraie et certaine de l'Église et de la croissance organique (art. 23), esprit de la saine tradition (art. 4), exclusion des superstitions et erreurs (art. 37), condition de révérence pour l'art (art. 123-124), sauvegarde du dimanche et jugement du Siège apostolique pour le calendrier (appendice).

**Sources normatives par rang.** Les normes des critères engagés par les candidats instruits ont été vérifiées dans les fichiers locaux en langue de référence : la proposition condamnée 80 du *Syllabus errorum* pour la conciliation avec le libéralisme[^6], et *Mirari vos* pour l'indifférentisme et la fausse « liberté de conscience »[^10]. Aucune de ces thèses condamnées n'est affirmée, présupposée ni approchée par le texte.

**Conclusion nuancée.** Selon la matrice locale du libéralisme, *Sacrosanctum Concilium* obtient 0/90 dans les deux colonnes : aucun indice libéral sérieux. Ce score signifie exactement ceci : les thèses libérales condamnées par le magistère préconciliaire ne sont ni affirmées, ni présupposées, ni rendues ambiguës par le texte latin promulgué. Il ne signifie pas une approbation globale du document : la matrice ne mesure ni le modernisme, ni l'opportunité prudentielle des réformes rituelles décidées, ni leur mise en œuvre postérieure.

## 10. Tensions signalées non tranchées

1. La valorisation du mouvement liturgique comme « signe des dispositions providentielles de Dieu sur le temps présent » (art. 43) donne à un phénomène contemporain une qualification providentielle forte. Ce fait de texte ne relève d'aucun critère de la matrice libéralisme (il ne concerne ni l'État, ni les libertés civiles, ni les religions) ; son examen éventuel relèverait d'une autre grille. Signalé, non tranché.
2. L'ampleur des délégations d'adaptation aux autorités ecclésiastiques territoriales (art. 22 § 2, 36, 39-40, 44, 63, 77, 128) est une question de gouvernement ecclésial et de prudence disciplinaire, hors du périmètre de la matrice. Signalée, non tranchée.

## 11. Glossaire minimal

- **Indifférentisme** : erreur qui tient les religions pour équivalentes devant Dieu ou également salvifiques.
- **Silence qualifié** : silence coté (note 1) parce que le sujet traité exigeait un verrou que le texte ne donne pas ; il se distingue du silence non qualifié, hors sujet, qui ne se cote pas.
- **Verrou de continuité** : passage, clause ou distinction identifiable du texte qui exclut positivement la thèse condamnée ; il ne se présume pas.
- **Immunité de coercition** : protection négative contre une contrainte injuste ; à distinguer d'un droit positif de professer l'erreur.
- **Tolérance civile** : fait de supporter un mal sans l'approuver, pour éviter un mal plus grand ou obtenir un bien ; à distinguer de l'approbation morale.
- **Société parfaite** : société qui possède en propre tous les moyens de sa fin ; qualification traditionnelle de l'Église (et de l'État dans son ordre) dans le droit public chrétien.
- **Vacatio legis** : délai entre la promulgation d'une loi et son entrée en vigueur.

## 12. Limites

- Codeur unique ; aucune fiabilité inter-codeurs n'a été mesurée.
- Langue de référence lue intégralement : latin promulgué (fichier local transcrit de vatican.va). La traduction française locale n'a servi que d'aide de lecture ; aucun point de cotation ne repose sur elle seule.
- Le corpus normatif est le corpus préconciliaire local (clos au 11 octobre 1962) ; seules les sources effectivement citées ont été vérifiées ligne à ligne (*Syllabus* 80, *Mirari vos*) ; les autres critères, restés à 0 par absence de matière, n'ont pas requis de confrontation normative détaillée.
- Anti-ancrage : la fiche antérieure de ce texte (`textes-individuels/`) n'a pas été lue. Le document de calibrage de forme imposé (`99E-REANALYSE-CORPUS-VATICAN-II-LIBERALISME-V2-CONCILES.md`) contient un tableau récapitulatif mentionnant ce texte ; ce tableau n'a pas été utilisé comme source : la cotation ci-dessus est reconstruite intégralement depuis le latin et les contrôles lexicaux reproduits en section 3.
- La matrice ne mesure pas le modernisme (une fiche séparée relèverait du protocole `analyse-modernisme`), ni la validité ou l'opportunité canonique et pastorale de la réforme liturgique, ni les intentions ou la culpabilité de personnes ; aucun jugement canonique ni psychologique n'est porté.

## Notes

[^1]: Texte latin analysé : `sources/magistere/vatican2/langue-reference-latin/01-sacrosanctum-concilium_lt.md` (transcription de la page officielle, URL en tête de fichier : https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19631204_sacrosanctum-concilium_lt.html ; SHA256 du HTML archivé noté dans l'en-tête). Traduction de travail : `sources/magistere/vatican2/traduction-travail-fr/01-sacrosanctum-concilium_fr.md`. Tous les extraits cités : `liberalisme/04-analyses/vatican2/fiches-v3/extraits/extraits-01-sacrosanctum-concilium.md`.
[^2]: Matrice locale : `liberalisme/03-matrice/matrice-evaluation-liberalisme.md` ; protocole de cotation : `skills/analyse-liberalisme/references/protocole-cotation-liberalisme.md` ; standards de rédaction : `skills/analyse-liberalisme/references/standards-redaction-liberalisme.md`.
[^3]: Borne du corpus normatif : décision ADR-0002 (`docs/adr/0002-vatican2-exclu-des-normes-corpus-clos-par-matiere.md`) ; manifest des sources normatives : `liberalisme/05-sources/00-MANIFEST-SOURCES-NORMATIVES-LIBERALISME.md`.
[^4]: Méthode : recherches `rg -i` (motifs simples et motifs à frontières de mots pour `ius`, `liber`, `religio`, `populus`, `status`) sur le fichier latin cité en note 1, le 2026-07-10. Les 116 occurrences brutes de la chaîne `ius` se réduisent, à frontières de mots, à 1 `ius` (art. 14), 1 `iuris` (art. 22 § 1) et 9 `iure` (dont art. 4, rites « aequo iure », et art. 22 § 2, « potestate a iure concessa »).
[^5]: *Sacrosanctum Concilium*, art. 1, 4, 21, 23, 37 ; latin et traductions dans le fichier d'extraits (note 1). Les traductions citées sont la traduction de travail locale, sauf mention « traduction de travail de l'analyste ».
[^6]: Pie IX, *Syllabus errorum* (1864), proposition condamnée 80 : « Romanus Pontifex potest ac debet cum progressu, cum liberalismo et cum recenti civilitate sese reconciliare et componere » (« Le Pontife romain peut et doit se réconcilier et s'accommoder avec le progrès, avec le libéralisme et avec la civilisation récente », traduction de travail de l'analyste). Fichier local : `sources/magistere/preconciliaire/langue-reference-latin/syllabus-errorum-1864-la.md`, ligne 391.
[^7]: *Sacrosanctum Concilium*, appendice « De calendario recognoscendo declaratio » ; latin et traduction dans le fichier d'extraits (note 1).
[^8]: *Sacrosanctum Concilium*, art. 1, art. 9 et appendice ; latin et traductions dans le fichier d'extraits (note 1).
[^9]: *Sacrosanctum Concilium*, art. 123-124 ; latin et traduction dans le fichier d'extraits (note 1).
[^10]: Grégoire XVI, *Mirari vos* (1832) : « Atque ex hoc putidissimo indifferentismi fonte absurda illa fluit ac erronea sententia... asserendam esse ac vindicandam cuilibet "libertatem conscientiae" » (« Et de cette source infecte de l'indifférentisme découle cette opinion absurde et erronée... qu'il faut affirmer et revendiquer pour n'importe qui la "liberté de conscience" », traduction de travail de l'analyste). Fichier local : `sources/magistere/preconciliaire/langue-reference-latin/mirari-vos-1832-la.md`, ligne 55.
