# Score corpus - Vatican II selon le référentiel néo-modernisme préconciliaire

Date : 2026-07-09

Statut : fiche corpus, codeur unique, texte latin local contrôlé.

> Révision du 2026-07-10 (suite à la revérification ADR-0004) : classification réénoncée selon les 4 classes canoniques de la matrice — l'ancienne classe « 10-24 : tendances néo-modernistes limitées » devient « 10-24 : tendances néo-modernistes » ; le plancher 12,5/90 et la borne sévère 19,2/90 restent tous deux dans la classe 10-24, classification inchangée ; section drapeaux rouges réécrite selon le régime contraignant (note 3 sur le critère porteur, ou combinaison documentée d'au moins deux des critères N1, N4, N5 cotés >= 2) — aucun déclenchement, au plancher comme à la borne sévère ; formule anti-biais remplacée par la formule canonique ; borne sévère N4 = 1 instruite en prose dans « Points cotés 0 malgré tension ». Aucun score modifié.

## Identification

Corpus analysé : les 16 textes promulgués du concile Vatican II, et seulement ces textes : `Sacrosanctum Concilium`, `Inter Mirifica`, `Lumen Gentium`, `Orientalium Ecclesiarum`, `Unitatis Redintegratio`, `Christus Dominus`, `Perfectae Caritatis`, `Optatam Totius`, `Gravissimum Educationis`, `Nostra Aetate`, `Dei Verbum`, `Apostolicam Actuositatem`, `Dignitatis Humanae`, `Ad Gentes`, `Presbyterorum Ordinis`, `Gaudium et Spes`.

Langue de référence : latin. Les fichiers locaux de référence sont ceux manifestés dans `sources/magistere/vatican2/LANGUES-REFERENCE-VATICAN2.md` ; l'audit de conversion et de notes est celui de `sources/magistere/vatican2/ANNOTATIONS-ET-CORRECTIFS-VATICAN2-SOURCES.md`.[^src-v2]

Périmètre normatif : magistère antérieur à l'ouverture de Vatican II, donc antérieur au 11 octobre 1962. Aucun texte de Vatican II, ni aucun magistère postérieur à Vatican II, ne sert ici de norme à charge ou à décharge. Les textes de Vatican II sont seulement l'objet analysé.

Méthode : passe 1 par lecture plein texte et contrôle lexical des 16 fichiers latins ; passe 2 par instruction des passages candidats en contexte. Le corpus total contrôlé contient 24 933 lignes Markdown locales. Les extraits cités sont conservés dans `textes-sources/extraits-corpus-vatican2-neo-modernisme.md`.

Formule anti-biais : Analyse reconstruite depuis les sources primaires, la langue de référence et la matrice ou le référentiel local applicable ; les connaissances générales du modèle ne sont pas utilisées comme preuve.

## Corpus normatif appliqué

Les sources normatives mobilisées sont celles du skill `analyse-neo-modernisme`, principalement `Humani generis` pour les critères N1-N9 et N14, `Mystici Corporis Christi` pour N11, `Mediator Dei` pour N10-N12, `Divino afflante Spiritu` et `Providentissimus Deus` pour N6-N7, `Ubi Arcano Dei consilio` pour N13, avec les textes antimodernistes classiques comme socle.[^normes]

`Humani generis` définit notamment le faux historicisme comme subversion des fondements de toute vérité et de toute loi absolue ; elle condamne l'irénisme qui va jusqu'à réconcilier des oppositions dogmatiques, la réforme totale de la théologie approuvée, les notions dogmatiques approximatives et toujours changeantes, le mépris de la scolastique et du magistère, le polygénisme et les réductions symboliques de la transsubstantiation.[^hg]

## Contrôles lexicaux

Le contrôle lexical n'est pas une preuve de culpabilité ; il sert à localiser les passages où une note peut être instruite.

| Zone | Occurrences pertinentes | Concentration principale | Usage probatoire |
|---|---:|---|---|
| N1, formules, notions, croissance, adaptation | 117 | `Gaudium et Spes`, `Lumen Gentium`, `Sacrosanctum Concilium`, `Optatam Totius` | localisation des textes sur développement doctrinal et langage |
| N2, histoire, évolution, progrès, signes des temps | 468 | surtout `Gaudium et Spes` | beaucoup d'occurrences sociales ; seules les occurrences doctrinales sont cotées |
| N3, dialogue, irénisme, hiérarchie des vérités, vrai et saint | 50 | `Unitatis Redintegratio`, `Nostra Aetate` | l'occurrence décisive est le rejet explicite du `falsus irenismus` : faux irénisme, traduction de travail |
| N6, inspiration, inerrance, historicité | 11 | `Dei Verbum` | passage central : `nostrae salutis causa ... sine errore` : pour notre salut ... sans erreur, traduction de travail |
| N11, `subsistit`, structure visible, communion hiérarchique | 13 | `Lumen Gentium` | passage central : `subsistit in` : subsiste dans, traduction de travail, et Nota explicativa praevia : note explicative préalable, traduction de travail |
| N12, participation active, innovations, accommodation liturgique | 22 | `Sacrosanctum Concilium` | passages centraux : articles 22-23, 47-49, 62-63 |
| N13, conscience, société, droit, coercition | 249 | `Dignitatis Humanae`, `Gaudium et Spes` | renvoyé en grande partie à la matrice libéralisme ; non chargé ici comme néo-modernisme sauf déplacement doctrinal nécessaire |
| N14, vocabulaire de nouveauté, époque, dialogue | 324 | surtout `Gaudium et Spes` | ne sert qu'à la rhétorique globale non déjà comptée |

## Tableau de cotation

| Critère | Note plancher | Coef. | Points | Borne sévère | Citation de contrôle | Jugement condensé |
|---|---:|---:|---:|---:|---|---|
| N1 - Relativisme dogmatique et formules changeantes | 1 | 4 | 4 | 1 | `Traditio ... proficit` : la Tradition progresse ; `revelata Veritas ... aptius proponi possit` : la Vérité révélée peut être proposée plus adéquatement, traduction de travail | ambiguïté réelle sur croissance, concepts et langages ; verrous forts : dépôt, Magistère, vérité révélée |
| N2 - Faux historicisme | 1 | 3 | 3 | 1 | `signa temporum ... sub Evangelii luce` : les signes des temps ... sous la lumière de l'Évangile ; `historia et evolutione` : histoire et évolution, traduction de travail | méthode historique et pastorale très présente ; pas de réduction nécessaire de la vérité au devenir |
| N3 - Irénisme doctrinal | 0 | 3 | 0 | 1 | `Nil ab oecumenismo tam alienum est quam ille falsus irenismus` : rien n'est aussi étranger à l'oecuménisme que ce faux irénisme, traduction de travail | rejet explicite du faux irénisme ; borne sévère possible par `hierarchia veritatum` : hiérarchie des vérités, traduction de travail, et formules complémentaires |
| N4 - Réforme totale de la théologie | 0 | 3 | 0 | 1 | `sub Ecclesiae Magisterii ductu` : sous la conduite du Magistère de l'Église ; `S. Thoma magistro` : saint Thomas pour maître, traduction de travail | rénovation méthodique, non réforme totale contre l'autorité |
| N5 - Mépris de la scolastique, de saint Thomas et du magistère | 0 | 3 | 0 | 0 | `S. Thoma magistro` : saint Thomas pour maître ; `obsequium ... etiam cum non ex cathedra` : obéissance/hommage religieux ... même quand il ne parle pas ex cathedra, traduction de travail | décharge explicite ; critère non réalisé |
| N6 - Exégèse émancipée ou restriction de l'inerrance | 1 | 3 | 3 | 1 | `nostrae salutis causa ... sine errore` : pour notre salut ... sans erreur ; `historicitatem incunctanter affirmat` : elle affirme sans hésitation l'historicité, traduction de travail | formulation susceptible d'une restriction de l'inerrance ; plusieurs verrous empêchent la note 2 |
| N7 - Sens symbolique contre le sens littéral | 0 | 2 | 0 | 0 | `historicitatem incunctanter affirmat` : elle affirme sans hésitation l'historicité, traduction de travail | historicité évangélique affirmée ; pas de réduction symbolique |
| N8 - Évolutionnisme philosophique ou anti-essentialisme | 0 | 2 | 0 | 0 | occurrences sociales d'`evolutio` : évolution, traduction de travail | pas de monisme, panthéisme, existentialisme anti-métaphysique ni devenir absolu comme thèse |
| N9 - Polygénisme ou péché originel réinterprété | 0 | 3 | 0 | 0 | `lapsis in Adamo` : tombés en Adam ; `originalis culpae labe` : la tache de la faute originelle, traduction de travail | Adam, chute, péché et tache originelle sont présents ; pas de polygénisme |
| N10 - Réduction symbolique des sacrements | 0 | 3 | 0 | 0 | `Sacrificium Eucharisticum ... Sacrificium Crucis ... perpetuaret` : le sacrifice eucharistique ... perpétuerait le sacrifice de la Croix, traduction de travail | sacrifice eucharistique et sacrements affirmés ; pas de réduction au symbole |
| N11 - Erreurs ecclésiologiques visible/institution | 1 | 2 | 2 | 1 | `subsistit in Ecclesia catholica` : subsiste dans l'Église catholique ; `elementa ... extra` : des éléments ... hors de, traduction de travail ; Nota sur communion hiérarchique | tension lexicale réelle ; l'institution visible et la communion juridique sont affirmées |
| N12 - Archéologisme, subjectivisme ou communautarisme liturgique | 1 | 2 | 2 | 1 | `Innovationes ... ne fiant nisi` : que les innovations ne se fassent que si ; `actuose participent` : qu'ils participent activement, traduction de travail | programme d'adaptation large ; verrous d'autorité, sacrifice et croissance organique |
| N13 - Modernisme moral, juridique ou social | 0 | 2 | 0 | 1 | `immunitatem a coercitione` : immunité de coercition ; `integram relinquit traditionalem doctrinam` : laisse entière la doctrine traditionnelle, traduction de travail | objet surtout libéralisme ; pas de soumission nécessaire du droit à la conscience collective |
| N14 - Esprit de nouveauté et vocabulaire flottant | 1 | 1 | 1 | 1 | `nostri temporis` : de notre temps ; `signa temporum` : signes des temps ; `dialogus` : dialogue ; `renovatio` : rénovation, traduction de travail | rhétorique globale de nouveauté et adaptation ; non doublée sur un point doctrinal déjà coté |

Score brut plancher : 15 / 108.

Score normalisé plancher : 15 x 90 / 108 = 12,5 / 90.

Borne sévère maximale défendable : 23 / 108, soit 19,2 / 90.

Classification : stable dans la classe canonique `10-24 : tendances néo-modernistes` (deuxième des quatre classes canoniques de la matrice : 0-9 aucun indice sérieux ; 10-24 tendances néo-modernistes ; 25-44 orientation néo-moderniste caractérisée ; 45-90 système néo-moderniste). Le plancher 12,5 / 90 et la borne sévère 19,2 / 90 tombent tous deux dans la classe 10-24.

## Instruction des notes non nulles

### N1 - Note 1

Constat textuel : `Dei Verbum` affirme que la Tradition apostolique `proficit`, progresse, et que la perception des choses et paroles transmises `crescit`, croît ; `Gaudium et Spes` affirme que l'Église a appris à exprimer le message du Christ avec des concepts et langues divers et que la Vérité révélée peut être `melius intelligi aptiusque proponi`, mieux comprise et proposée plus adéquatement. Ces traductions sont des traductions de travail.[^dv8] [^gs44]

Ce que le texte n'affirme pas : il ne dit pas que le dogme serait une formule naturellement inadéquate, purement approximative ou toujours changeante au sens condamné par `Humani generis`.

Lecture catholique possible : développement homogène de l'intelligence de la Révélation, sous l'assistance du Saint-Esprit, dans le dépôt gardé par le Magistère.

Lecture suspecte possible : déplacement de l'accent vers les langages historiques, concepts culturels et modes d'expression, avec risque de relativisation pratique des formules reçues.

Jugement : note 1. La note 2 serait excessive, car `Dei Verbum` 10 borne l'interprétation par le dépôt et le Magistère, et `Optatam Totius` parle de vérités éternelles de la Révélation.

### N2 - Note 1

Constat textuel : `Gaudium et Spes` fait des `signa temporum`, signes des temps, un objet de discernement et affirme que l'Église reçoit de l'histoire et de l'évolution du genre humain. Traduction de travail.[^gs4] [^gs44]

Ce que le texte n'affirme pas : il ne soutient pas que la vérité ou la loi seraient produites par la situation historique.

Lecture catholique possible : méthode pastorale de discernement, les signes étant interprétés `sub Evangelii luce`, sous la lumière de l'Évangile. Traduction de travail.

Lecture suspecte possible : primat pratique du diagnostic historique, surtout dans les passages où l'évolution du monde et les langages du temps deviennent médiation ordinaire de présentation doctrinale.

Jugement : note 1. La note 2 n'est pas retenue parce que le texte subordonne expressément le discernement à l'Évangile et à la parole divine.

### N6 - Note 1

Constat textuel : `Dei Verbum` 11 professe l'inspiration des livres entiers et de toutes leurs parties, puis formule l'inerrance ainsi : `veritatem, quam Deus nostrae salutis causa ... sine errore docere`, enseigner sans erreur la vérité que Dieu a voulu consigner pour notre salut. Traduction de travail.[^dv11]

Ce que le texte n'affirme pas : il ne dit pas que l'Écriture peut errer dans ce que les hagiographes affirment ; au contraire, il dit que tout ce qu'ils affirment doit être tenu pour affirmé par le Saint-Esprit.

Lecture catholique possible : `nostrae salutis causa`, pour notre salut, qualifie l'intention salvifique de Dieu dans l'Écriture, sans limiter matériellement l'inerrance aux seules propositions de foi et de morale. Traduction de travail.

Lecture suspecte possible : la formule peut être reçue comme restriction de l'inerrance aux vérités utiles au salut, ce que le référentiel préconciliaire encadre strictement.

Jugement : note 1. La note 2 est exclue par les verrous immédiats : livres entiers, toutes leurs parties, Dieu auteur, assertion du Saint-Esprit, et historicité évangélique affirmée sans hésitation en `Dei Verbum` 19.[^dv19]

### N11 - Note 1

Constat textuel : `Lumen Gentium` 8 remplace la simple prédication de l'identité par `subsistit in Ecclesia catholica`, subsiste dans l'Église catholique, et ajoute que des éléments de sanctification et de vérité se trouvent hors de sa `compago`, structure ou assemblage visible. Traduction de travail.[^lg8]

Ce que le texte n'affirme pas : il ne réduit pas l'Église à une communion invisible ; il affirme au contraire `societas organis hierarchicis instructa`, société munie d'organes hiérarchiques, `compago visibilis`, structure visible, le gouvernement par le successeur de Pierre et les évêques, et la pleine incorporation par profession de foi, sacrements, gouvernement ecclésiastique et communion. Traduction de travail.[^lg14]

Lecture catholique possible : affirmation de la permanence de l'unique Église du Christ dans l'Église catholique, tout en reconnaissant des biens réels ordonnés à l'unité catholique hors de ses frontières visibles.

Lecture suspecte possible : ambiguïté sur la relation exacte entre l'unique Église du Christ et l'Église catholique, pouvant être lue comme pluralisation ecclésiologique.

Jugement : note 1. La Nota explicativa praevia, note explicative préalable, en définissant la communion comme réalité organique exigeant une forme juridique, empêche la note 2. Traduction de travail.[^nota]

### N12 - Note 1

Constat textuel : `Sacrosanctum Concilium` ordonne une large réforme et adaptation des rites, avec participation active, vernaculaire possible et accommodation aux peuples et aux temps.[^sc23] [^sc48] [^sc62]

Ce que le texte n'affirme pas : il ne réduit pas la liturgie à l'assemblée, à l'expérience ou à la créativité locale ; il interdit l'initiative privée dans la liturgie et maintient le sacrifice eucharistique comme sacrifice de la Croix perpétué.

Lecture catholique possible : réforme liturgique autorisée par l'autorité suprême, avec utilité vraie de l'Église et croissance organique.

Lecture suspecte possible : programme d'adaptation suffisamment large pour affaiblir, en réception, les verrous de `Mediator Dei` contre l'archéologisme et le communautarisme liturgique.

Jugement : note 1. Pas de note 2, car l'autorité, le sacrifice, les sacrements et la prudence organique sont explicitement affirmés.

### N14 - Note 1

Constat textuel : le corpus emploie fréquemment le vocabulaire de l'époque, du monde contemporain, de la nouveauté, du dialogue, de la rénovation et de l'adaptation. Les concentrations sont les plus fortes dans `Gaudium et Spes`, mais elles apparaissent aussi dans les décrets de formation, de liturgie, de mission et d'oecuménisme.

Ce que le texte n'affirme pas : ce vocabulaire ne prouve pas une thèse condamnée ; il n'est pas coté deux fois quand il porte déjà N1, N2 ou N12.

Lecture catholique possible : langage pastoral d'adresse au monde contemporain.

Lecture suspecte possible : rhétorique globale de déplacement et de nouveauté qui rend certaines limites doctrinales moins saillantes.

Jugement : note 1, coefficient faible, sans drapeau rouge.

## Points cotés 0 malgré tension

N3 reçoit 0 au plancher parce que `Unitatis Redintegratio` déclare : `Integra doctrina lucide exponatur omnino oportet`, il faut absolument exposer clairement toute la doctrine, et rejette comme étranger à l'oecuménisme le `falsus irenismus`, faux irénisme, par lequel la pureté de la doctrine catholique est lésée. Traduction de travail.[^ur11] La borne sévère 1 reste défendable si l'on isole `hierarchia veritatum`, hiérarchie des vérités, les formules qui se complètent, ou `Nostra Aetate` 2 sur ce qui est `vera et sancta`, vrai et saint, dans les religions non chrétiennes ; elle ne devient pas le score plancher parce que le texte maintient l'annonce du Christ, voie, vérité et vie. Traduction de travail.[^na2]

N4 et N5 reçoivent 0 au plancher parce que `Optatam Totius` 16 place les disciplines théologiques `sub Ecclesiae Magisterii ductu`, sous la conduite du Magistère de l'Église, et `S. Thoma magistro`, saint Thomas pour maître. Traduction de travail.[^ot16] `Lumen Gentium` 25 impose en outre l'obsequium, hommage religieux ou obéissance religieuse, au magistère authentique du Pontife romain même non ex cathedra. Traduction de travail.[^lg25]

La borne sévère N4 = 1 portée au tableau est instruite ainsi : `Optatam Totius` 16 réordonne l'enseignement de la théologie dogmatique — les thèmes bibliques d'abord, puis les Pères et l'histoire du dogme, et seulement ensuite la pénétration spéculative `S. Thoma magistro` — puis étend le programme à l'ensemble des disciplines : `ceterae theologicae disciplinae ex vividiore cum Mysterio Christi et historia salutis contactu instaurentur`, que les autres disciplines théologiques soient rénovées à partir d'un contact plus vivant avec le mystère du Christ et l'histoire du salut, et `Theologiae morali perficiendae`, la théologie morale à perfectionner, par une exposition plus nourrie de l'Écriture. Traduction de travail.[^ot16b] Lecture suspecte possible : un programme de rénovation qui touche toutes les disciplines et place la spéculation scolastique en aval des étapes biblique, patristique et historique peut être reçu comme la mise en oeuvre du `retour aux sources` contre la méthode approuvée, profil visé par `Humani generis` — ambiguïté réelle, note 1 défendable. Lecture catholique possible : rénovation méthodique ordonnée par l'autorité compétente, expressément `sub Ecclesiae Magisterii ductu` et `S. Thoma magistro`, donc perfectionnement dans le cadre approuvé, ce que le garde-fou de N4 exclut de coter. C'est cette seconde lecture, textuellement verrouillée, qui maintient le plancher à 0 ; la borne N5 reste 0, la décharge y étant explicite.

N7 reçoit 0 parce que `Dei Verbum` 19 affirme sans hésitation l'historicité des Évangiles.

N8 reçoit 0 parce que les occurrences d'évolution et de progrès sont sociales, culturelles ou scientifiques ; aucune thèse de monisme, panthéisme, existentialisme anti-métaphysique ou devenir absolu n'a été trouvée comme proposition du corpus.

N9 reçoit 0 parce que le corpus parle d'Adam, des premiers parents, de chute et de tache originelle ; aucune thèse polygéniste n'est affirmée.

N10 reçoit 0 parce que `Sacrosanctum Concilium` 47 affirme le sacrifice eucharistique perpétuant le sacrifice de la Croix, et que les usages de `signum`, signe, ou `sacramentum`, sacrement, ne réduisent pas les sacrements au symbole. Traduction de travail.

N13 reçoit 0 au plancher parce que les zones les plus sensibles, surtout `Dignitatis Humanae`, relèvent directement de la matrice du libéralisme et non du néo-modernisme. Sur le seul critère N13, le texte déclare que la liberté religieuse concerne l'immunité de coercition civile et laisse entière la doctrine traditionnelle sur le devoir envers la vraie religion.[^dh] La borne sévère 1 existe seulement si l'on lit l'`evolvere intendit`, entend développer, juridique comme déplacement doctrinal ; cela reste hors de preuve nécessaire dans cette matrice. Traduction de travail.

## Drapeaux rouges

Régime contraignant : un drapeau déclenché impose la classification minimale « orientation néo-moderniste caractérisée », quel que soit le score total. Le déclenchement exige la note 3 sur le critère porteur, ou la combinaison documentée d'au moins deux des trois critères N1, N4, N5 cotés >= 2. Vérification depuis le tableau de cotation, au plancher comme à la borne sévère :

| Drapeau rouge | Constat depuis le tableau de cotation | Résultat |
|---|---|---|
| 1. N1 = 3, relativisme dogmatique explicitement affirmé | N1 = 1 au plancher, 1 à la borne sévère | Non déclenché |
| 2. N6 = 3, N9 = 3 ou N10 = 3, négation directe de l'inerrance, du péché originel ou de la transsubstantiation | N6 = 1 au plancher, 1 à la borne ; N9 = 0 et 0 ; N10 = 0 et 0 | Non déclenché |
| 3. N3 = 3, irénisme conciliant des dogmes contradictoires | N3 = 0 au plancher, 1 à la borne sévère | Non déclenché |
| 4. Combinaison : au moins deux des critères N1, N4, N5 cotés >= 2 | N1 = 1 et 1 ; N4 = 0 au plancher, 1 à la borne ; N5 = 0 et 0 — aucun des trois n'atteint 2 | Non déclenché |

Aucun drapeau rouge n'est déclenché, même à la borne sévère maximale défendable : aucune classification minimale ne s'impose, le score classifie seul.

## Distribution corpus

La fiche ne calcule pas une moyenne de 16 fiches individuelles, car celles-ci n'ont pas été produites dans ce livrable. La distribution textuelle est cependant nette :

| Documents porteurs | Critères surtout engagés | Effet sur score corpus |
|---|---|---|
| `Dei Verbum` | N1, N6, N7 en décharge | source principale de N6 = 1 |
| `Lumen Gentium` | N11, N5 en décharge | source principale de N11 = 1 |
| `Unitatis Redintegratio` | N3 en charge possible et décharge explicite | N3 = 0, borne sévère 1 |
| `Sacrosanctum Concilium` | N10 en décharge, N12 = 1 | source principale de N12 = 1 |
| `Optatam Totius` | N4-N5 en décharge, N1 possible | empêche N4/N5 au plancher |
| `Gaudium et Spes` | N1, N2, N14 | source principale de N1/N2/N14 |
| `Dignitatis Humanae` | N13 possible, mais surtout libéralisme | N13 = 0 au plancher |

## Conclusion

Le corpus Vatican II, jugé seulement comme texte latin promulgué et seulement selon le référentiel néo-modernisme préconciliaire, obtient un score plancher de 15 / 108, soit 12,5 / 90. La borne sévère maximale défendable est 23 / 108, soit 19,2 / 90. La classification reste donc stable : tendances néo-modernistes (classe canonique 10-24).

Ce score est porté par six zones : développement et langage doctrinal, méthode historique et signes des temps, formulation de l'inerrance, ecclésiologie de `subsistit in`, subsiste dans, réforme liturgique et vocabulaire global de nouveauté. Il ne démontre ni une orientation néo-moderniste caractérisée ni un système néo-moderniste, car aucun drapeau rouge n'est déclenché et plusieurs textes donnent des verrous directs : dépôt révélé, Magistère vivant, saint Thomas, magistère non ex cathedra, rejet du faux irénisme, sacrifice eucharistique, Église visible et communion hiérarchique. Traduction de travail.

Ce que la matrice mesure : la correspondance matérielle entre les propositions textuelles de Vatican II et les erreurs ou risques visés par le magistère préconciliaire anti-néo-moderniste.

Ce qu'elle ne mesure pas : le libéralisme, la validité canonique du concile, l'intention des Pères conciliaires, la réception postconciliaire, la prudence pastorale globale, ni la valeur doctrinale totale de Vatican II.

## Limites

Analyse codeur unique, sans fiabilité inter-codeurs. Les 16 textes latins locaux ont été contrôlés par recherche plein texte et par retour aux passages candidats ; les notes, signatures et annexes conservées dans les conversions Markdown sont incluses dans le périmètre local. Aucune source postérieure à Vatican II n'a été utilisée comme norme. Les affirmations de nouveauté conciliaire restent limitées à la comparaison avec le référentiel néo-moderniste local, non à une histoire exhaustive des vingt conciles antérieurs.

[^src-v2]: `sources/magistere/vatican2/LANGUES-REFERENCE-VATICAN2.md`; `sources/magistere/vatican2/ANNOTATIONS-ET-CORRECTIFS-VATICAN2-SOURCES.md`.
[^normes]: `skills/analyse-neo-modernisme/references/corpus-normatif-neo-modernisme.md`; textes latins locaux manifestés dans `neo-modernisme/05-sources/00-MANIFEST-SOURCES-LATINES-NEO-MODERNISME.md`.
[^hg]: Pie XII, `Humani generis`, texte latin local `sources/magistere/preconciliaire/langue-reference-latin/humani-generis-1950-la.md`, lignes 58, 62-69, 71-74, 83, 87-88, 91-92.
[^dv8]: `Dei Verbum` 8, `sources/magistere/vatican2/langue-reference-latin/11-dei-verbum_lt.md`, lignes 133-158.
[^dv11]: `Dei Verbum` 11, même fichier, lignes 205-222.
[^dv19]: `Dei Verbum` 19, même fichier, lignes 338-347.
[^lg8]: `Lumen Gentium` 8, `sources/magistere/vatican2/langue-reference-latin/03-lumen-gentium_lt.md`, lignes 241-261.
[^lg14]: `Lumen Gentium` 14, même fichier, lignes 518-525.
[^lg25]: `Lumen Gentium` 25, même fichier, lignes 850-906.
[^nota]: `Lumen Gentium`, Nota explicativa praevia, même fichier, lignes 2317-2384.
[^ur11]: `Unitatis Redintegratio` 11, `sources/magistere/vatican2/langue-reference-latin/05-unitatis-redintegratio_lt.md`, lignes 399-414.
[^na2]: `Nostra Aetate` 2, `sources/magistere/vatican2/langue-reference-latin/10-nostra-aetate_lt.md`, lignes 52-72.
[^sc23]: `Sacrosanctum Concilium` 22-23, `sources/magistere/vatican2/langue-reference-latin/01-sacrosanctum-concilium_lt.md`, lignes 300-315.
[^sc48]: `Sacrosanctum Concilium` 47-49, même fichier, lignes 551-569.
[^sc62]: `Sacrosanctum Concilium` 62-63, même fichier, lignes 688-704.
[^ot16]: `Optatam Totius` 16, `sources/magistere/vatican2/langue-reference-latin/08-optatam-totius_lt.md`, lignes 377-407.
[^ot16b]: `Optatam Totius` 16, même fichier, lignes 392-413 (théologie dogmatique réordonnée, `instaurentur` des autres disciplines, `Theologiae morali perficiendae`).
[^dh]: `Dignitatis Humanae` 1-2, `sources/magistere/vatican2/langue-reference-latin/13-dignitatis-humanae_lt.md`, lignes 44-61.
[^gs4]: `Gaudium et Spes` 4, `sources/magistere/vatican2/langue-reference-latin/16-gaudium-et-spes_lt.md`, lignes 84-90.
[^gs44]: `Gaudium et Spes` 44, même fichier, lignes 1441-1470.
