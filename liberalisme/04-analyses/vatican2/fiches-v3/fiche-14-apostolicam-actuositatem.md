# Fiche 14 — Apostolicam Actuositatem (décret sur l'apostolat des laïcs, 1965) — matrice du libéralisme

Version 3 du 2026-07-10. Protocole uniformisé (ADR-0001 à 0004). Sources normatives locales lues dans leur langue de référence (corpus normatif clos au 11 octobre 1962). Analyse par codeur unique.

> Analyse reconstruite depuis les sources primaires, la langue de référence et la matrice ou le référentiel local applicable ; les connaissances générales du modèle ne sont pas utilisées comme preuve.

## 1. Identification

- Texte : *Apostolicam Actuositatem*, décret sur l'apostolat des laïcs.
- Auteur / institution : concile Vatican II, promulgué par Paul VI.
- Date : 18 novembre 1965 (postérieur à la borne du corpus normatif, 11 octobre 1962 : la double colonne A/B est obligatoire).
- Genre : décret conciliaire à visée pratique et pastorale, avec préambule doctrinal ; ses dispositions sont données « comme normes pour la révision du droit canonique » en matière d'apostolat des laïcs (article 1).
- Langue de référence : latin promulgué, lu intégralement, notes officielles incluses.[^1]
- Traduction de travail : traduction française locale utilisée comme aide de lecture seulement ; toutes les citations décisives sont vérifiées sur le latin.[^1]
- Texte entier lu : oui (proème, six chapitres, exhortation, formule de promulgation, vacatio legis, notification du Secrétaire général, notes officielles).

## 2. Question de recherche et cadrage

Ce décret affirme-t-il, présuppose-t-il ou rend-il ambiguës des thèses libérales condamnées par le magistère préconciliaire (de *Mirari vos*, 1832, au 11 octobre 1962) ? La continuité avec *Quanta cura*, le *Syllabus errorum*, *Immortale Dei* et *Libertas praestantissimum* est-elle démontrée, seulement possible, ou non démontrée ?

La matrice locale mesure douze thèses libérales condamnées, pondérées sur 90 points.[^2] Elle ne mesure ni le modernisme, ni la validité canonique du décret, ni les intentions de ses auteurs, ni sa réception postconciliaire. Un score bas ne vaut pas approbation globale du texte ; il signifie que les critères libéraux définis ne sont pas établis.

Le texte étant postérieur au 11 octobre 1962, la fiche remplit deux colonnes : la colonne A confronte le texte à la norme préconciliaire stricte, sans présumer l'harmonisation ; la colonne B n'abaisse une note que si des verrous textuels positifs excluent la thèse condamnée. *Pacem in terris* et *Dignitatis humanae* ne servent ici ni de norme à charge ni de norme à décharge.

## 3. Méthode

Lecture intégrale du latin promulgué en deux passes (relevé des candidats, puis instruction en contexte). Contrôles lexicaux chiffrés exécutés avec `rg` sur le fichier latin local, y compris en mode multiligne pour les expressions coupées par un retour à la ligne. Toute source normative invoquée est vérifiée dans son fichier local en langue de référence, avec citation à l'appui.[^3] Les passages cités sont reproduits, en latin et en traduction, dans le fichier d'extraits compagnon.[^4]

## 4. Contrôle lexical chiffré (latin)

Comptages sur `sources/magistere/vatican2/langue-reference-latin/12-apostolicam-actuositatem_lt.md` (corps du texte et notes ; les occurrences situées dans l'appareil de notes sont signalées).[^5]

| Terme ou motif cherché | Occurrences | Localisation et portée |
|---|---:|---|
| `autonom*` | 4 | Article 1 (autonomie des domaines de la vie humaine), article 7 (autonomie de l'ordre temporel), article 11 (« legitimam autonomiam familiae », autonomie légitime de la famille contre l'ingérence), article 26 (autonomie des associations de laïcs). |
| `conscient*` | 5 | Articles 5, 12, 13, 20a, 30. Toujours qualifiée : « una conscientia christiana » (article 5), « conscientiam christiane efformandam » (article 20a). Aucune occurrence de la conscience comme norme ultime. |
| `libert*` | 5 | Article 1 (« debita ministerii libertate », liberté due au ministère sacerdotal), article 3 (« in libertate Spiritus Sancti »), article 8 (« libertas et dignitas personae » du bénéficiaire de la charité), article 17 (« libertas Ecclesiae » et la liberté personnelle risquée par les laïcs persécutés). Aucune revendication d'une liberté civile des cultes ou de la presse. |
| `libertas religiosa` | 0 | Absent. |
| `cultus` (liberté des cultes) | 0 | Absent. |
| `tolerant*` | 0 | Absent. |
| `indifferent*` | 0 | Absent. |
| `neutral*` | 0 | Absent. |
| `separat*` | 0 | Absent. |
| `liberalism*` | 0 | Absent. |
| `veram religionem` | 0 | Absent (voir instruction du critère L5). |
| `religio*` | 9 | Dont 1 en note officielle ; en corps : « ordine ethico ac religioso » (article 1), « religionem... evertere nituntur » (article 6), « vitam religiosam » (article 17) ; les 5 autres occurrences désignent les religieux, membres d'instituts (articles 21, 23, 25, 26). |
| `potestas civilis` | 1 | Article 14 : « ut potestas civilis iuste exerceatur » (recherche multiligne ; l'expression est coupée par un retour à la ligne). |
| `bonum commune` et flexions | 7 | Articles 14 (trois fois), 24, 26, 31b : le bien commun est norme de l'action politique et sociale. |
| Vocabulaire moral (`ordinem moralem`, `ordine ethico`, `legis moralis`, `praeceptis moralibus`, `principia/principiis moralibus`) | 6 | Articles 1, 6, 7, 14, 24 (deux fois). |
| `fraternit*` | 2 | Article 14 (« verum fraternitatis affectum »), article 23 (« caritas fraternitatis » interne à l'Église). |
| `dignit*` (dignité) | 3 | Articles 7, 8, 11 : dignité des choses créées, de la personne secourue, de la famille. |
| `ius civile` | 0 | Absent. |

## 5. Grille des douze critères

| Critère | Objet | A stricte | B continuité justifiée | Coef. | Points A | Points B | Justification abrégée |
|---|---|---:|---:|---:|---:|---:|---|
| L1 | Autonomie conscience/raison | 0 | 0 | 3 | 0 | 0 | Contraire affirmé : le laïc « doit être continûment conduit par une unique conscience chrétienne » (article 5) ; les consciences sont « à former chrétiennement » (article 20a). Les 5 occurrences de `conscient*` sont ordonnées. |
| L2 | Positivisme moral/juridique | 0 | 0 | 3 | 0 | 0 | Contraire affirmé : les lois doivent « répondre aux préceptes moraux et au bien commun » (article 14) ; les erreurs sur « les principes de la loi morale » corrompent les institutions (article 7). |
| L3 | Indifférentisme religieux | 0 | 0 | 3 | 0 | 0 | Aucune équivalence des religions. La coopération avec les autres chrétiens et les non-chrétiens (article 27) est instruite et déchargée : elle est ordonnée au « témoignage au Christ, Sauveur du monde ». `indifferent*` : 0 ; `tolerant*` : 0. |
| L4 | Droit illimité de l'erreur | 0 | 0 | 3 | 0 | 0 | Aucun droit de professer l'erreur n'est revendiqué. Les seules libertés revendiquées sont la liberté du ministère (article 1) et la « libertas Ecclesiae » (article 17). `libertas religiosa` : 0 ; `cultus` : 0. |
| L5 | Neutralité religieuse de l'État | 0 | 0 | 3 | 0 | 0 | L'État n'est jamais présenté comme religieusement neutre par principe ; les catholiques doivent obtenir que « le pouvoir civil s'exerce avec justice », que les lois suivent les préceptes moraux et « frayer la voie à l'Évangile » par les charges publiques (article 14) ; les lois et structures sont à informer d'esprit chrétien (article 13). Voir instruction : silence sur le devoir positif de l'État envers la vraie religion (`veram religionem` : 0), non qualifié au regard de l'objet du décret ; fourchette A 0-1. |
| L6 | Séparation Église-État | 0 | 0 | 2 | 0 | 0 | `separat*` : 0. Le décret demande au contraire la coopération des fidèles pour que la législation civile protège les droits de la famille (article 11). |
| L7 | Subordination de l'Église | 0 | 0 | 3 | 0 | 0 | Contraire affirmé : le décret déplore que des prêtres soient « privés de la liberté due à leur ministère » (article 1) et que « la liberté de l'Église » soit gravement entravée (article 17). |
| L8 | Église réduite au privé | 0 | 0 | 2 | 0 | 0 | Contraire affirmé : l'Église revendique les œuvres de charité comme « son devoir et son droit, qui ne peut lui être aliéné » (article 8) ; la hiérarchie enseigne et juge les institutions temporelles selon les principes moraux (article 24). |
| L9 | Souveraineté populaire absolue | 0 | 0 | 2 | 0 | 0 | Non engagé. L'autorité civile est mesurée par la justice, les préceptes moraux et le bien commun (article 14), non par la volonté majoritaire. |
| L10 | Éducation sécularisée | 0 | 0 | 2 | 0 | 0 | Contraire affirmé : les parents sont « les premiers hérauts de la foi et éducateurs » de leurs enfants, avec « le droit et le devoir » de les éduquer chrétiennement (article 11) ; rôle des écoles catholiques (article 30). |
| L11 | Mariage sécularisé | 0 | 0 | 2 | 0 | 0 | Contraire affirmé : Dieu auteur du mariage, « grand sacrement », indissolubilité et sainteté du lien à manifester (article 11). |
| L12 | Conciliation avec le libéralisme | 1 | 0 | 2 | 2 | 0 | Ambiguïté instruite : approbation de la croissance de l'« autonomia » des domaines de la vie humaine « uti par est » (article 1) et de l'autonomie de l'ordre temporel (article 7) ; vocabulaire de la solidarité et de la fraternité des peuples (article 14). Verrous en B : ordination de l'ordre temporel à Dieu par le Christ, conformité aux principes supérieurs de la vie chrétienne (article 7), dénonciation des erreurs (article 6), magistère moral sur les institutions (article 24). Voir instruction détaillée. |

## 6. Scores et calcul détaillé

Colonne A (norme préconciliaire stricte) :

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
L12 : 1 × 2 = 2
Total A = 2 / 90
```

Colonne B (continuité justifiée) :

```text
L1 à L11 : 0
L12 : 0 × 2 = 0
Total B = 0 / 90
```

**Score A : 2/90** — classe « aucun indice libéral sérieux » (0-9).
**Score B : 0/90** — classe « aucun indice libéral sérieux » (0-9).

Fourchettes défendables (somme pondérée des bornes par critère) :

```text
Colonne A, borne basse : 0 (L12 coté 0 si l'on fait jouer dès la colonne A
  l'encadrement intra-textuel de l'article 7 ; L5 = 0)
Colonne A, borne haute : L5 1×3 + L12 1×2 = 5 (L5 coté 1 si l'on tenait le
  silence sur le devoir religieux positif de l'État pour un silence qualifié)
Colonne B, borne basse : 0
Colonne B, borne haute : L12 1×2 = 2 (si l'on exigeait, pour descendre à 0,
  une articulation explicite avec les condamnations antérieures)
```

Fourchette A : 0 à 5 / 90. Fourchette B : 0 à 2 / 90. Toutes les bornes restent dans la classe « aucun indice libéral sérieux ».

## 7. Instruction des passages sensibles

### 7.1 L12 — l'« autonomie » approuvée du monde moderne (articles 1 et 7)

L'article 1 constate que l'apostolat des laïcs devient plus urgent « quatenus autonomia multarum provinciarum vitae humanae plurimum, uti par est, succrevit, aliquando cum quadam abscessione ab ordine ethico ac religioso » (« que l'autonomie de nombreux domaines de la vie humaine s'est beaucoup accrue, comme il est juste, parfois avec un certain éloignement de l'ordre éthique et religieux », traduction de travail).[^6] L'article 7 enseigne que la destination de toutes choses au Christ « non modo non privat ordinem temporalem sua autonomia, suis propriis finibus, legibus, subsidiis » (« non seulement ne prive pas l'ordre temporel de son autonomie, de ses fins propres, de ses lois, de ses moyens », traduction de travail).[^7]

Instruction selon la taxonomie de traçabilité :

- **Constat textuel** : le décret qualifie de juste (« uti par est ») la croissance moderne de l'autonomie des domaines de la vie humaine, et attribue à l'ordre temporel une autonomie, des fins et des lois propres. Il constate en même temps que cette croissance s'accompagne parfois d'un éloignement de l'ordre éthique et religieux, qu'il tient pour un « grave péril pour la vie chrétienne ».
- **Ce que le texte n'affirme pas** : il n'affirme pas que l'Église doive se réconcilier avec le libéralisme dans les points condamnés ; il ne dit pas que les condamnations antérieures seraient dépassées ; il ne soustrait pas les lois civiles à l'autorité divine (contraste explicite avec la proposition 57 du *Syllabus errorum*, condamnée : « les lois civiles peuvent et doivent s'écarter de l'autorité divine et ecclésiastique »).[^8]
- **Inférence** : l'approbation de la croissance de l'autonomie, sans délimitation précise, au lieu même où le texte concède qu'elle s'accompagne parfois d'une sécession hors de l'ordre éthique et religieux, laisse flotter la frontière entre l'autonomie technique légitime des ordres (lecture catholique, dans la ligne d'*Immortale Dei* § 6 : chaque puissance « est, dans son genre, souveraine » dans ses bornes propres)[^9] et une consécration de la dynamique moderne de sécularisation (lecture libérale suspecte, dans la ligne de la proposition 80 du *Syllabus errorum*, condamnée : réconciliation avec « le progrès, le libéralisme et la civilisation récente »).[^10] L'inférence libérale n'est pas nécessaire : le degré de nécessité est faible.
- **Réception possible** : le vocabulaire de l'autonomie a pu être employé, hors de ce texte, pour soustraire la vie publique à la loi de Dieu ; ce risque d'usage ne se confond pas avec le texte.
- **Jugement de cotation** : colonne A, note 1 — ambiguïté au sens strict de l'échelle : la formule peut être lue dans un sens catholique ou dans un sens libéral, et la colonne A n'anticipe pas l'harmonisation. Colonne B, note 0 — les verrous textuels sont présents et positifs : l'ordre temporel doit être « ordonné à Dieu par le Christ » (article 7) ; il doit, ses lois propres respectées, être « rendu conforme aux principes plus élevés de la vie chrétienne » (article 7) ; la mission de l'Église est de « pénétrer et de parfaire de l'esprit évangélique l'ordre des réalités temporelles » (article 5) ; les « très graves erreurs » contre la religion et l'ordre moral sont dénoncées (article 6) ; la hiérarchie « enseigne et interprète authentiquement les principes moraux » et juge la conformité des institutions temporelles à ces principes (article 24).[^11] Ces verrous excluent la thèse condamnée par la proposition 80 : continuité démontrée sur ce critère.

Second marqueur instruit sous le même critère, sans double comptage : l'article 14 fait de la conversion du « sens de la solidarité de tous les peuples » en « un sentiment sincère et véritable de fraternité » une charge de l'apostolat des laïcs.[^12] Constat textuel : la fraternité est l'objet d'un apostolat, c'est-à-dire d'une action définie par le décret comme ordonnée à l'évangélisation et à la sanctification (article 2) et exercée par des laïcs « dispensateurs de la sagesse chrétienne » (article 14). Ce que le texte n'affirme pas : il ne fonde pas la fraternité sur la seule humanité commune, par-delà les religions — construction que *Notre charge apostolique* condamnait chez le Sillon (« il n'y a pas de vraie fraternité en dehors de la charité chrétienne »).[^13] Inférence : le fondement christologique de la fraternité n'est pas exprimé au lieu même où le mot apparaît ; il est donné par le contexte (articles 2, 8 et 14). Jugement : ce marqueur ne suffit pas à élever la note ; il entre dans l'ambiguïté de niveau 1 déjà cotée et ne la dépasse pas — une répétition d'ambiguïtés ne monte jamais une note de 1 à 2.

### 7.2 L5 — le silence sur le devoir religieux positif de l'État (article 14)

L'article 14 est le seul lieu où le décret touche l'ordre politique : les catholiques doivent promouvoir « le vrai bien commun », faire que « le pouvoir civil s'exerce avec justice et que les lois répondent aux préceptes moraux et au bien commun », et « frayer la voie à l'Évangile » par les charges publiques dignement exercées.[^14] Le devoir public de l'État envers la vraie religion, tel que le formule *Immortale Dei* § 3 (« les cités ne peuvent, sans crime, se conduire comme si Dieu n'existait absolument pas »),[^15] n'y est pas énoncé : le contrôle lexical donne 0 occurrence de `veram religionem` et 1 occurrence de `potestas civilis`.

Ce silence n'est pas coté. D'une part, l'objet du décret est l'apostolat des laïcs, non la constitution chrétienne des États : le sujet n'exigeait pas ce verrou, et un silence n'est qualifié que là où le sujet l'exigeait. D'autre part, le texte fournit des indications positives contraires à la neutralité de principe : les lois sont subordonnées aux préceptes moraux (contraste avec les propositions 56 et 57 du *Syllabus errorum*),[^8] l'action publique est ordonnée à l'Évangile, et les lois et structures de la communauté doivent être informées d'esprit chrétien (article 13).[^16] La note 1 resterait défendable pour un lecteur qui tiendrait tout traitement de l'ordre politique pour un engagement du critère ; cette lecture est portée à la borne haute de la fourchette A, non au score.

### 7.3 L3 — la coopération avec les autres chrétiens et les non-chrétiens (article 27)

L'article 27 recommande la coopération des catholiques avec les autres chrétiens, sur la base d'un « patrimoine évangélique en quelque sorte commun », et avec ceux qui « ne professent pas le nom chrétien mais reconnaissent » les valeurs humaines communes.[^17] Constat textuel : il s'agit d'une coopération d'action, principalement « dans les activités temporelles ». Ce que le texte n'affirme pas : aucune équivalence des confessions ou des religions, aucune parité salvifique. Verrou positif : cette coopération est finalisée par le témoignage rendu « au Christ, Sauveur du monde ». Le garde-fou du critère s'applique : la coopération civile et le dialogue ne suffisent pas à coter l'indifférentisme. Note 0 dans les deux colonnes.

## 8. Test de continuité

| Verrou | Présent ? | Citation / justification | Silence résiduel |
|---|---|---|---|
| Devoir envers la vérité religieuse | Oui | « les très graves erreurs qui s'efforcent de renverser la religion, l'ordre moral et la société » sont à combattre par les principes chrétiens (article 6) ; tous les hommes doivent connaître « le seul vrai Dieu et celui qu'il a envoyé, Jésus-Christ » (article 3). | Aucun. |
| Liberté comme immunité de coercition, non droit à l'erreur | Non engagé | Le décret ne traite pas de la liberté religieuse civile ; les seules libertés revendiquées sont celles du ministère et de l'Église (articles 1 et 17). | Sans objet pour ce texte. |
| Limites par ordre moral objectif et bien commun | Oui | « ut potestas civilis iuste exerceatur ac leges praeceptis moralibus bonoque communi respondeant » (article 14) ; le bien commun revient 7 fois. | Aucun. |
| Droits propres et mission publique de l'Église | Oui | Œuvres de charité revendiquées comme « devoir et droit » inaliénable de l'Église (article 8) ; magistère moral sur les institutions temporelles (article 24) ; « libertas Ecclesiae » (article 17). | Aucun. |
| Devoirs de l'autorité civile envers Dieu / vraie religion | Partiel | Les lois doivent suivre les préceptes moraux et l'action publique fraye « la voie à l'Évangile » (article 14) ; le devoir cultuel positif de l'État (*Immortale Dei* § 3) n'est pas énoncé. | Silence résiduel, non central : l'objet du décret n'est pas la constitution des États. |
| Rapport explicite aux condamnations antérieures | Non | Aucune mention de *Quanta cura*, du *Syllabus* ou du libéralisme (`liberalism*` : 0) ; aucune disqualification non plus. | Silence résiduel, non central : le décret ne touche les points condamnés qu'indirectement (autonomie de l'ordre temporel), et il les encadre positivement. |

**Statut de la continuité : continuité démontrée** sur le seul critère engagé (L12) : les verrous des articles 5, 6, 7 et 24 excluent la thèse de la réconciliation avec le libéralisme dans les points condamnés. Les deux silences résiduels relevés ne portent pas sur un point central de ce texte ; ils sont signalés comme tensions de niveau corpus (section 11).

## 9. Drapeaux rouges

| Drapeau | Condition | Résultat |
|---|---|---|
| 1 | L3 = 3 (équivalence explicite des religions) | Non déclenché (L3 = 0). |
| 2 | L4 = 3 et L5 ≥ 2 | Non déclenché (L4 = 0, L5 = 0). |
| 3 | L7 = 3 (subordination explicite de l'Église) | Non déclenché (L7 = 0 ; le contraire est affirmé). |
| 4 | L5 = 3 ou L6 = 3 dans un texte doctrinal central | Non déclenché (L5 = 0, L6 = 0) ; la clause d'exception postconciliaire n'a pas à jouer. |
| 5 | L12 = 3 avec négation des condamnations antérieures | Non déclenché (L12 = 1 ; aucune négation de *Quanta cura*, du *Syllabus*, d'*Immortale Dei* ou de *Libertas*). |

Aucun drapeau rouge : aucune classification minimale n'est imposée.

## 10. Décharges

1. Le monde entier doit être « véritablement ordonné au Christ » (article 2) et l'ordre temporel « ordonné à Dieu par le Christ » (article 7) : le contraire du laïcisme de principe.[^11]
2. Le laïc, « à la fois fidèle et citoyen », est conduit « par une unique conscience chrétienne » dans les deux ordres (article 5) : refus de la double morale privée/publique.[^18]
3. Les lois civiles sont mesurées par les préceptes moraux et le bien commun (article 14) : contraire des propositions 56 et 57 du *Syllabus errorum*.[^14]
4. L'Église revendique un droit propre et inaliénable (article 8), un magistère moral sur les institutions temporelles (article 24), et sa liberté contre les entraves étatiques (articles 1 et 17) : contraire de la subordination et de la privatisation.[^19]
5. Mariage : Dieu auteur, « grand sacrement », indissolubilité (article 11). Éducation : parents premiers éducateurs de la foi, écoles catholiques (articles 11 et 30).[^20]
6. Les « très graves erreurs » contre la religion et l'ordre moral sont dénoncées, et l'idolâtrie des choses temporelles est réprouvée (articles 6 et 7).[^21]
7. La distinction entre thèse et prudence est respectée dans la cotation : la coopération « avec tous les hommes de bonne volonté » (articles 8, 11, 14, 27) et l'action par « le poids de l'opinion » (article 14) relèvent du régime d'action dans les sociétés telles qu'elles sont, non d'une thèse sur ce que l'État doit être.

## 11. Jugement motivé (verdict)

**Classification A : « aucun indice libéral sérieux » (2/90).**
**Classification B : « aucun indice libéral sérieux » (0/90).**

Ce que la colonne A établit : confronté directement aux condamnations préconciliaires, le décret ne porte aucune des thèses libérales mesurées. Onze critères sur douze sont à 0, la plupart parce que le texte affirme la position catholique contraire (conscience chrétienne normée, lois subordonnées à la morale, droits publics de l'Église, mariage sacré, éducation chrétienne). La seule cote positive est une ambiguïté de niveau 1 sur le critère global de conciliation : l'approbation, comme juste, de la croissance moderne de l'« autonomie » des domaines de la vie humaine (article 1), jointe à l'attribution d'une autonomie propre à l'ordre temporel (article 7) et au vocabulaire de la solidarité et de la fraternité des peuples (article 14), peut être lue dans le sens catholique de la distinction des deux puissances (*Immortale Dei* § 6) ou dans un sens favorable à la sécularisation moderne (proposition 80 du *Syllabus errorum*).

Ce que la colonne B démontre : les verrous textuels sont présents, cités et structurels. L'autonomie de l'ordre temporel est expressément bornée par sa destination à Dieu par le Christ, par la conformité « aux principes plus élevés de la vie chrétienne » et par le magistère moral de la hiérarchie sur les œuvres et institutions temporelles. La thèse condamnée — réconciliation doctrinale avec le libéralisme, disqualification des condamnations — n'est ni affirmée ni présupposée. La continuité est démontrée sur le point engagé ; la note B de L12 descend à 0.

Ce que le score ne mesure pas : l'intention des Pères conciliaires, la culpabilité de quiconque, la qualification canonique du décret, sa prudence pastorale, sa réception postconciliaire, ni les questions propres à la matrice du modernisme.

## 12. Tensions signalées non tranchées

1. **Le langage de l'« autonomie »** (articles 1 et 7) est encadré dans ce décret, mais son articulation d'ensemble avec le droit public chrétien préconciliaire relève du niveau corpus (notamment avec la constitution pastorale *Gaudium et spes*) et n'est pas tranchée ici.
2. **Le devoir cultuel positif de l'État** (*Immortale Dei* § 3) n'est pas énoncé au lieu où le décret traite de l'ordre politique (article 14) ; ce silence, non central pour un décret sur l'apostolat des laïcs, demeure une question ouverte au niveau du corpus conciliaire.
3. **La « fraternité » des peuples** (article 14) n'exprime pas sur place son fondement dans la charité chrétienne, exigé par *Notre charge apostolique* ; le contexte apostolique du décret le fournit, mais l'articulation explicite manque : tension mineure, signalée non tranchée.

## 13. Glossaire minimal

- **Indifférentisme** : thèse selon laquelle les religions se valent devant Dieu ou pour le salut.
- **Droit public chrétien** : doctrine préconciliaire des devoirs des États envers Dieu et la vraie religion et des droits publics de l'Église.
- **Société parfaite** : société possédant en propre tous les moyens de sa fin ; l'Église l'est dans l'ordre surnaturel, l'État dans l'ordre temporel.
- **Silence qualifié** : absence d'un verrou doctrinal là où le sujet traité l'exigeait ; seul ce silence peut être coté 1, et il exige un contrôle lexical chiffré.
- **Verrou de continuité** : passage, clause ou distinction textuelle identifiable qui exclut positivement la thèse condamnée ; sans verrou, la colonne B ne baisse pas.
- **Présupposé nécessaire** : condition requise pour la note 2 — la thèse condamnée doit être logiquement indispensable au propos du texte, non simplement compatible avec lui.
- **Autonomie de l'ordre temporel** : dans ce décret, possession par les réalités temporelles de fins et de lois propres, reçues de Dieu et subordonnées à leur destination au Christ ; à distinguer de l'autonomie condamnée qui soustrait ces réalités à la loi divine.

## 14. Limites

- **Codeur unique** : cette fiche n'a pas fait l'objet d'une mesure de fiabilité inter-codeurs.
- **Langue** : le latin promulgué a été lu intégralement, notes officielles comprises ; les traductions françaises des citations sont des traductions de travail de l'analyste, contrôlées sur la traduction française locale.
- **Sources normatives** : toutes les sources normatives invoquées ont été vérifiées dans leurs fichiers locaux en langue de référence ; la fiche n'établit rien au-delà de ce corpus local.
- **Portée** : la matrice mesure des thèses libérales objectives ; elle ne mesure ni le modernisme, ni les intentions, ni la valeur pastorale du décret, et un score bas ne vaut pas approbation globale du texte.
- **Anti-ancrage** : conformément au protocole du cycle version 3, la fiche antérieure du même document et les autres fiches version 3 n'ont pas été consultées.

---

## Notes

[^1]: Concile Vatican II, décret *Apostolicam Actuositatem*, 18 novembre 1965. Latin (langue de référence, lu intégralement) : `sources/magistere/vatican2/langue-reference-latin/12-apostolicam-actuositatem_lt.md`, transcription de la page officielle <https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_decree_19651118_apostolicam-actuositatem_lt.html>. Traduction française de travail (aide de lecture) : `sources/magistere/vatican2/traduction-travail-fr/12-apostolicam-actuositatem_fr.md`.
[^2]: Matrice : `liberalisme/03-matrice/matrice-evaluation-liberalisme.md`. Protocole : `skills/analyse-liberalisme/references/protocole-cotation-liberalisme.md`. Modèle : `liberalisme/03-matrice/fiche-analyse-modele-liberalisme.md`.
[^3]: Manifest des sources normatives locales : `liberalisme/05-sources/00-MANIFEST-SOURCES-NORMATIVES-LIBERALISME.md`. Corpus normatif clos au 11 octobre 1962 (ADR-0002).
[^4]: Fichier d'extraits : `liberalisme/04-analyses/vatican2/fiches-v3/extraits/extraits-14-apostolicam-actuositatem.md`.
[^5]: Contrôles exécutés le 2026-07-10 avec `rg` (option `-U` pour les expressions multilignes) sur le fichier latin cité en note 1. Les motifs, comptes et localisations sont reportés dans le tableau de la section 4.
[^6]: *Apostolicam Actuositatem*, article 1, latin cité dans le fichier d'extraits (note 4). La traduction française locale rend « uti par est » par « comme c'est normal ».
[^7]: *Apostolicam Actuositatem*, article 7 ; latin et traduction de travail dans le fichier d'extraits.
[^8]: Pie IX, *Syllabus errorum*, 1864, propositions 56, 57 et 80 (condamnées) : `sources/magistere/preconciliaire/langue-reference-latin/syllabus-errorum-1864-la.md`, lignes 276, 280 et 391 ; latin et traductions de travail dans le fichier d'extraits.
[^9]: Léon XIII, *Immortale Dei*, 1885, § 6 : « Utraque est in suo genere maxima » (« chacune [des deux puissances] est, dans son genre, souveraine », traduction de travail) : `sources/magistere/preconciliaire/langue-reference-latin/immortale-dei-1885-la.md`, ligne 29.
[^10]: *Syllabus errorum*, proposition 80 (condamnée) : « Romanus Pontifex potest ac debet cum progressu, cum liberalismo et cum recenti civilitate sese reconciliare et componere » (« Le Pontife romain peut et doit se réconcilier et composer avec le progrès, le libéralisme et la civilisation récente », traduction de travail), même fichier, ligne 391.
[^11]: *Apostolicam Actuositatem*, articles 5, 6, 7 et 24 ; latin et traductions de travail dans le fichier d'extraits. La décision de cotation L12 (A = 1, B = 0) repose sur ces passages.
[^12]: *Apostolicam Actuositatem*, article 14 : « sensus solidarietatis omnium populorum, quem sollicite promovere et in sincerum et verum fraternitatis affectum convertere apostolatus laicorum munus est » ; latin et traduction de travail dans le fichier d'extraits.
[^13]: Pie X, *Notre charge apostolique*, 1910 : « il n'y a pas de vraie fraternité en dehors de la charité chrétienne » : `sources/magistere/preconciliaire/langue-reference-fr/notre-charge-apostolique-1910-fr.md`, ligne 73 (texte français original).
[^14]: *Apostolicam Actuositatem*, article 14 : « ut potestas civilis iuste exerceatur ac leges praeceptis moralibus bonoque communi respondeant » ; latin et traduction de travail dans le fichier d'extraits.
[^15]: Léon XIII, *Immortale Dei*, 1885, § 3 : « civitates non possunt, citra scelus, gerere se tamquam si Deus omnino non esset » (« les cités ne peuvent, sans crime, se conduire comme si Dieu n'existait absolument pas », traduction de travail), fichier cité en note 9, ligne 23. Voir aussi Léon XIII, *Libertas praestantissimum*, 1888 : la loi éternelle est « norme et règle de la liberté » des communautés comme des individus : `sources/magistere/preconciliaire/langue-reference-latin/libertas-praestantissimum-1888-la.md`, ligne 40.
[^16]: *Apostolicam Actuositatem*, article 13 : « spiritu christiano informandi mentem et mores, leges et structuras communitatis » ; latin et traduction de travail dans le fichier d'extraits.
[^17]: *Apostolicam Actuositatem*, article 27 ; latin et traduction de travail dans le fichier d'extraits.
[^18]: *Apostolicam Actuositatem*, article 5 : « In utroque ordine laicus, qui est simul fidelis et civis, una conscientia christiana continenter duci debet » ; latin et traduction de travail dans le fichier d'extraits. Comparer Léon XIII, *Immortale Dei*, § 23 (fichier cité en note 9) : il n'est pas permis « de suivre une forme du devoir dans la vie privée, une autre dans la vie publique » (paraphrase ; latin : « non licere aliam officii formam privatim sequi, aliam publice »).
[^19]: *Apostolicam Actuositatem*, articles 1, 8, 17 et 24 ; latin et traductions de travail dans le fichier d'extraits.
[^20]: *Apostolicam Actuositatem*, articles 11 et 30 ; latin et traduction de travail de l'article 11 dans le fichier d'extraits.
[^21]: *Apostolicam Actuositatem*, articles 6 et 7 (« in rerum temporalium veluti idololatriam declinant », « ils glissent vers une sorte d'idolâtrie des choses temporelles », traduction de travail) ; latin dans le fichier d'extraits pour l'article 6.
