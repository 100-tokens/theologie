# Fiche 07 — Gravissimum Educationis (déclaration sur l'éducation chrétienne, 1965) — matrice du libéralisme

Version 3 du 2026-07-10 — protocole uniformisé (ADR-0001 à 0004 : neutralité probatoire stricte unifiée ; corpus normatif clos par matière, Vatican II exclu des normes ; corpus magistériel central `sources/magistere/` ; statut rétroactif des analyses antérieures).[^1]
Sources normatives : locales, en langue de référence, selon le manifest `liberalisme/05-sources/00-MANIFEST-SOURCES-NORMATIVES-LIBERALISME.md`.

> Analyse reconstruite depuis les sources primaires, la langue de référence et la matrice ou le référentiel local applicable ; les connaissances générales du modèle ne sont pas utilisées comme preuve.

## 1. Identification

- Texte : Gravissimum Educationis, déclaration du concile Vatican II sur l'éducation chrétienne.
- Auteur / institution : Paul VI avec les Pères du concile Vatican II.
- Date : 28 octobre 1965.
- Genre : déclaration conciliaire (type `decl`).
- Langue de référence : latin promulgué ; texte latin local lu intégralement, notes officielles comprises.[^2]
- Traduction d'aide à la lecture : traduction française officielle de vatican.va, conservée localement avec statut de traduction de travail.[^3]
- Texte entier lu : oui (préambule, articles 1 à 12, conclusion, formule de promulgation, notes officielles 1 à 36).
- Statut : texte postérieur au 11 octobre 1962 → double colonne A/B obligatoire.
- Fichier d'extraits : `liberalisme/04-analyses/vatican2/fiches-v3/extraits/extraits-07-gravissimum-educationis.md` (tous les passages cités, latin et traduction, localisés par article).

## 2. Cadrage

La matrice locale du libéralisme mesure douze thèses libérales condamnées par le magistère préconciliaire, de Mirari vos (1832) à l'ouverture de Vatican II (11 octobre 1962), Ci riesce (1953) incluse ; Pacem in terris (11 avril 1963) est hors norme et ne peut être qu'un fait de texte.[^4] La matrice ne mesure ni le modernisme, ni la validité canonique du texte, ni la prudence pastorale, ni les intentions des auteurs.

Question de recherche : la déclaration Gravissimum Educationis affirme-t-elle, présuppose-t-elle ou rend-elle ambiguës des thèses libérales condamnées, notamment en matière d'éducation sécularisée (critère L10), de liberté religieuse (critère L4) et de neutralité religieuse de l'État (critère L5) ? Pour ce texte postérieur à l'ouverture du concile, la colonne A applique la norme préconciliaire stricte sans présumer l'harmonisation ; la colonne B ne baisse une note que sur verrous textuels positifs.

Rappel de la formule obligatoire :

> Analyse reconstruite depuis les sources primaires, la langue de référence et la matrice ou le référentiel local applicable ; les connaissances générales du modèle ne sont pas utilisées comme preuve.

## 3. Contrôle lexical chiffré (latin, fichier local intégral, notes officielles comprises)

Recherches effectuées avec `rg` sur `sources/magistere/vatican2/langue-reference-latin/09-gravissimum-educationis_lt.md`, motifs insensibles à la casse, blancs normalisés pour les locutions coupées par un saut de ligne.[^5]

| Motif cherché | Occurrences | Observation |
|---|---:|---|
| `veram religionem` / `vera religio` | 0 | Aucune mention du devoir envers la vraie religion. |
| famille `religio-` (religiosam, religiosae, religiosa, religiosi, religiosos, religiosas) | 9 | Toutes visent l'éducation ou la vie religieuse (dont 3 désignent des personnes religieuses) ; aucune ne porte sur un devoir religieux de l'État. |
| `libertati religiosae` | 1 | Article 7 : `debitae libertati religiosae consulentes`. |
| `tolera-` | 0 | Le vocabulaire de la tolérance est absent. |
| `immunita-` | 0 | La liberté religieuse n'est pas définie comme immunité de coercition dans ce texte. |
| `coercit-` | 0 | Idem : aucun appareil définitionnel de la coercition. |
| famille `conscientia-` | 3 | Article 1 (`recta conscientia`), article 6 (`secundum conscientiam suam`), article 8 (`libertati... conscientiae`). |
| `pluralism-` | 2 | Articles 6 et 7. |
| `monopol-` | 1 | Article 6 (`quovis excluso scholarum monopolio`). |
| `Divini Illius Magistri` | 12 | Notes officielles : ancrage massif dans l'encyclique de Pie XI sur l'éducation chrétienne. |
| `Non abbiamo bisogno` | 2 | Notes officielles 14 et 21. |
| `Mit brennender Sorge` | 1 | Note officielle 11. |
| `Quanta cura` / `Syllabus` / `Immortale Dei` | 0 | Les condamnations générales du libéralisme ne sont pas citées. |
| `Pacem in` (terris) | 6 | Notes officielles : fait de texte, hors norme (ADR-0002). |

## 4. Grille des douze critères

Codes courts réservés au tableau ; la prose développe les noms des critères. Fourchettes selon la règle d'amplitude interprétative du protocole.

| Critère | Objet | A stricte | Fourchette A | B continuité | Fourchette B | Coef. | Points A | Points B | Justification courte |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| L1 | Autonomie conscience/raison | 0 | 0-1 | 0 | 0 | 3 | 0 | 0 | `recta conscientia` ordonnée aux valeurs morales et à Dieu (art. 1) ; liberté de recherche encadrée par l'unité de la foi et de la raison et par saint Thomas (art. 10). Borne 1 : lecture du choix scolaire « selon leur conscience » (art. 6) comme norme ultime ; écartée, l'objet est la non-coercition du choix, non le statut véritatif de la conscience. |
| L2 | Positivisme moral/juridique | 0 | 0 | 0 | 0 | 3 | 0 | 0 | Éducation ordonnée à la fin ultime (art. 1), rôles prescrits par la providence divine (art. 8) ; ni loi civile ni majorité érigées en source du droit. |
| L3 | Indifférentisme religieux | 0 | 0 | 0 | 0 | 3 | 0 | 0 | Contraire affirmé : mission d'annoncer « la voie du salut à tous les hommes » (art. 3), le Christ « unique Maître » (art. 8) ; le dialogue (art. 11) relève du garde-fou. |
| L4 | Droit illimité de l'erreur | 1 | 1-2 | 1 | 0-1 | 3 | 3 | 3 | Art. 6 (subventions selon la conscience des parents) et art. 7 (éloge des autorités attentives à la « liberté religieuse due ») : ambiguïté instruite en section 5.1 ; verrous partiels seulement (statut : tension non résolue). |
| L5 | Neutralité religieuse de l'État | 1 | 0-1 | 0 | 0-1 | 3 | 3 | 0 | Silence qualifié sur le devoir de la société civile envers la vraie religion (contrôle lexical : 0 occurrence) dans un texte traitant longuement de l'office scolaire de l'État ; verrous positifs cités en section 5.2 (statut : continuité démontrée avec silence résiduel). |
| L6 | Séparation Église-État | 0 | 0 | 0 | 0 | 2 | 0 | 0 | Non traitée comme principe ; coopération des trois sociétés éducatrices (art. 3, 5, 12). |
| L7 | Subordination de l'Église | 0 | 0 | 0 | 0 | 3 | 0 | 0 | Contraire affirmé : droit de l'Église de fonder et diriger librement des écoles « proclamé à nouveau » (art. 8). La vigilance de l'État sur les maîtres (art. 6) reste dans le cadre que Divini illius magistri accorde elle-même à l'État.[^6] |
| L8 | Église réduite au privé | 0 | 0 | 0 | 0 | 2 | 0 | 0 | Contraire affirmé : mission divine d'enseigner tous les hommes (art. 3) ; « présence publique, stable et universelle » de la pensée chrétienne (art. 10). |
| L9 | Souveraineté populaire absolue | 0 | 0 | 0 | 0 | 2 | 0 | 0 | Matière absente du texte. |
| L10 | Éducation sécularisée | 0 | 0-1 | 0 | 0 | 2 | 0 | 0 | Contraire affirmé : fin ultime (art. 1), mystère du salut (art. 2), parents premiers éducateurs (art. 3), droit scolaire de l'Église (art. 8). Borne 1 : le syntagme `educatione sexuali` (art. 1) rapproché de Divini illius magistri ; écartée par le garde-fou des méthodes pédagogiques et le qualificatif `prudenti` ; voir Tensions. |
| L11 | Mariage sécularisé | 0 | 0 | 0 | 0 | 2 | 0 | 0 | Contraire affirmé : grâce et devoir du « sacrement de mariage » (art. 3), vocations des sexes selon la providence divine (art. 8). |
| L12 | Conciliation avec le libéralisme | 0 | 0-1 | 0 | 0 | 2 | 0 | 0 | Les renvois des notes officielles aux déclarations onusiennes (notes 3 et 5) et l'argument du pluralisme (art. 6) relèvent du garde-fou (user d'institutions modernes) ; aucune disqualification des condamnations antérieures ; ancrage massif dans Divini illius magistri (12 citations). Borne 1 : si l'on tenait l'appel non qualifié aux documents publics modernes pour un vocabulaire flottant significatif. |

## 5. Instruction des critères engagés

### 5.1 Critère L4 — liberté de conscience et de culte comme droit illimité de l'erreur

Passages porteurs (extraits E10, E13) :

- Article 6 : « Potestas publica igitur cuius est civium libertates tueri et defendere, iustitiae distributivae consulens curare debet, ut subsidia publica ita erogentur ut parentes pro filiis suis scholas, secundum conscientiam suam, vere libere selegere valeant » (« Les pouvoirs publics, dont le rôle est de protéger et de défendre les libertés des citoyens, doivent veiller à la justice distributive en répartissant l'aide des fonds publics de telle sorte que les parents puissent jouir d'une authentique liberté dans le choix de l'école de leurs enfants selon leur conscience », traduction de travail locale).[^7]
- Article 7 : « Propterea Ecclesia illas auctoritates et societates civiles dilaudat, quae pluralismi hodiernae societatis ratione habita et debitae libertati religiosae consulentes, familias adiuvant ut educatio filiorum in omnibus scholis secundum propria familiarum principia moralia et religiosa impertiri possit » (« C'est pourquoi l'Église loue hautement les autorités et les sociétés civiles qui, tenant compte du pluralisme de la société actuelle et veillant à la liberté religieuse due, aident les familles pour que l'éducation des enfants puisse être donnée, dans toutes les écoles, selon les principes moraux et religieux propres aux familles », traduction de travail).[^8]

Chaîne probatoire selon la taxonomie à cinq items :

1. **Constat textuel.** Le texte demande que le financement public suive la conscience de tous les parents, et loue (`dilaudat`, verbe intensif) les autorités civiles qui, par égard pour le pluralisme et pour la « liberté religieuse due », aident toutes les familles à donner à leurs enfants, dans toutes les écoles, une éducation conforme à leurs propres principes moraux et religieux — y compris, par la généralité du propos, les familles non catholiques.
2. **Ce que le texte n'affirme pas.** Il n'affirme pas que l'erreur religieuse ait un droit ; il ne déclare pas les religions équivalentes ; il ne dit pas la liberté illimitée ; le latin qualifie la liberté par `debita` (« due », donc mesurée) et ne contient pas le mot `ius` dans ce membre de phrase — contrairement à la traduction française officielle, qui introduit « droit à la liberté religieuse » ; le mot décisif est tranché sur le latin.[^9]
3. **Inférence.** Le dispositif suppose une liberté civile des familles, positivement aidée par l'État, de déterminer la formation religieuse de leurs enfants. L'inférence d'un droit moral ou social à professer l'erreur n'est pas nécessaire : le même dispositif se justifie par le droit éducatif naturel des parents, antérieur à l'État, que la norme préconciliaire enseigne elle-même (Divini illius magistri ; Quanta cura condamne l'opinion faisant dériver de la seule loi civile les droits des parents), et par le cadre de tolérance de Ci riesce (ne pas empêcher l'erreur peut se justifier en vue d'un bien supérieur).[^10]
4. **Réception possible.** Le passage peut être utilisé pour soutenir un droit positif universel de l'éducation religieuse erronée ; cette réception n'est pas le texte, qui ne formule ni « droit » ni « illimité ».
5. **Jugement de cotation (A) et de continuité (B).** Colonne A : note 1 — ambiguïté réelle : la « liberté religieuse due » n'est pas définie dans le texte (contrôle lexical : `immunita-` 0, `coercit-` 0, `tolera-` 0 occurrence) ; l'éloge `dilaudat` excède le langage de simple tolérance sans que la distinction entre tolérance et approbation soit articulée. Fourchette 1-2 : la borne 2 supposerait que l'aide de l'État à l'éducation religieuse dissidente n'est justifiable que par un droit à l'erreur ; elle est écartée parce que la justification par le droit parental naturel et la tolérance ordonnée au bien commun suffit, et que Divini illius magistri fait elle-même de l'emploi équitable des ressources communes un devoir de justice de l'État envers les familles.[^11] Colonne B : verrous cherchés selon le protocole — liberté définie comme immunité de coercition injuste : verrou non trouvé ; refus explicite d'un droit moral à l'erreur : verrou non trouvé ; limites par l'ordre moral et le bien commun : verrou partiel (`debita` ; bien commun invoqué aux articles 3, 6 et 12, mais non appliqué expressément à cette liberté) ; la note officielle 24 renvoie à une allocution de Pie XII de 1956, source préconciliaire non vérifiable localement.[^12] Statut : **tension non résolue** ; la note B ne baisse pas : B = 1. Fourchette B 0-1 : la borne 0 exigerait de tenir `debita` et l'ancrage dans le droit parental naturel pour verrous suffisants ; réserve maintenue faute d'appareil définitionnel dans le texte.

### 5.2 Critère L5 — neutralité religieuse de l'État érigée en norme

Passages porteurs (extraits E4, E8, E10, E11) :

- Article 3 : la société civile a des devoirs et des droits éducatifs « quatenus eius est ea ordinare quae ad bonum commune temporale requiruntur » (« en tant qu'il lui appartient d'organiser ce qui est nécessaire au bien commun temporel »).
- Article 6 : financement selon la conscience de tous les parents ; exclusion de tout monopole scolaire, motivée par les droits innés de la personne, le progrès de la culture, la concorde civile « necnon pluralismo in permultis societatibus hodie vigenti » (« ainsi que par le pluralisme en vigueur aujourd'hui dans de très nombreuses sociétés », traduction de travail).
- Article 1 : « enixe rogat omnes qui vel populorum regimen tenent vel educationi praesunt, ut curent ne umquam iuventus hoc sacro iure privetur » (« il demande instamment à tous ceux qui gouvernent les peuples ou dirigent l'éducation de faire en sorte que jamais la jeunesse ne soit privée de ce droit sacré ») — le droit sacré en question inclut le fait d'être porté « à connaître et aimer Dieu plus parfaitement » (`in Deo perfectius cognoscendo et diligendo`).

Chaîne probatoire :

1. **Constat textuel.** L'office scolaire de l'État est décrit en termes de bien commun temporel, de protection des libertés, de justice distributive entre les consciences et de subsidiarité ; le devoir de la société civile envers la vraie religion n'est mentionné nulle part (contrôle lexical : `veram religionem` et `vera religio`, 0 occurrence ; les 9 occurrences de la famille `religio-` portent sur l'éducation ou la vie religieuse, aucune sur un devoir religieux de l'État). En sens contraire, l'article 1 assigne aux gouvernants le soin de garantir un droit sacré qui inclut la connaissance et l'amour de Dieu.
2. **Ce que le texte n'affirme pas.** Il n'affirme pas que l'État n'a aucun devoir envers Dieu ni que la religion relève du pur privé : l'éducation religieuse est publiquement aidée dans toutes les écoles (article 7), et la présence publique de l'Église dans le champ scolaire est revendiquée (articles 3, 8, 10).
3. **Inférence.** Le dispositif de financement traite l'État en arbitre non confessionnel des consciences parentales ; l'inférence d'une neutralité de principe est possible mais non nécessaire : le texte peut se lire comme un régime prudentiel pour des sociétés pluralistes de fait, la lecture stricte d'Immortale Dei (devoir des cités envers la vraie religion) demeurant simplement non évoquée.[^13]
4. **Réception possible.** Emploi de l'article 6 en faveur d'un laïcisme scolaire de principe ; le texte ne le porte pas, puisqu'il impose aux gouvernants un devoir positif en matière religieuse (article 1).
5. **Jugement de cotation (A) et de continuité (B).** Colonne A : note 1 — silence qualifié : le sujet (office scolaire de l'État, financement public d'écoles religieusement diverses) est précisément celui où la norme préconciliaire attend au moins la réserve du devoir envers la vraie religion ; ce verrou manque (contrôle chiffré ci-dessus). Fourchette 0-1 : la borne 0 vaudrait si l'on tenait la demande de l'article 1 aux gouvernants pour une satisfaction directe du critère. Colonne B : verrous positifs présents et cités — devoir religieux des gouvernants (article 1) ; mission publique et droit propre de l'Église (articles 3 et 8) ; ordre moral objectif et fin ultime (articles 1 et 2). Ces verrous excluent la thèse condamnée (l'État « sans aucun devoir public envers Dieu ») : statut **continuité démontrée**, avec **silence résiduel** sur la reconnaissance spéciale possible de la vraie religion. B = 0 ; fourchette 0-1, la borne 1 valant si l'on exigeait ce dernier verrou pour toute baisse.

### 5.3 Candidats instruits et écartés (notes 0)

- **Autonomie de la conscience (L1).** L'article 6 (« secundum conscientiam suam ») a été instruit : l'objet est la non-coercition du choix scolaire, non l'érection de la conscience en norme du vrai ; l'article 1 dit `recta conscientia` et ordonne la conscience aux valeurs morales et à Dieu ; l'article 10 encadre la liberté de recherche par la convergence de la foi et de la raison « vers l'unique vérité » et par les traces de saint Thomas. Garde-fou du critère appliqué : note 0.
- **Indifférentisme (L3).** L'accueil d'élèves non catholiques (article 9) et le dialogue avec les frères séparés et les non-chrétiens (article 11) sont couverts par le garde-fou ; le contraire est affirmé : annonce de « la voie du salut à tous les hommes » (article 3), témoignage rendu « au Maître unique, le Christ » (article 8), préparation « au service pour l'extension du Royaume de Dieu » (article 8). Note 0.
- **Subordination de l'Église (L7).** La vigilance de l'État sur la capacité des maîtres et la qualité des études (article 6) correspond au rôle de tutelle et de vigilance pour le bien commun que Divini illius magistri reconnaît elle-même à l'État ; aucune approbation d'un contrôle étatique du gouvernement spirituel. Note 0.
- **Éducation sécularisée (L10).** Le texte affirme le contraire de la thèse condamnée sur toute la ligne : fin ultime (article 1), primauté du mystère du salut (article 2), parents premiers et principaux éducateurs (article 3, conforme à Divini illius magistri et à l'inverse de l'opinion condamnée par Quanta cura), subsidiarité, droit de l'Église « proclamé à nouveau » (article 8), exclusion du monopole scolaire (article 6, conforme aux propositions 45 et 47 du Syllabus condamnant l'attribution totale des écoles à l'autorité civile).[^14] Le point de l'éducation sexuelle est renvoyé aux Tensions. Note 0.
- **Conciliation avec le libéralisme (L12).** Les renvois documentaires des notes officielles 3 et 5 aux déclarations onusiennes (le participe curial `laudatas` de la note 5 signifie « citées », non « louées »), l'argument du pluralisme de fait (`hodie vigenti`, tour descriptif) et les appels à l'adaptation pédagogique (articles 5, 8, 11) relèvent du garde-fou : user d'institutions modernes et dialoguer avec le monde n'est pas coté si les principes condamnés ne sont ni affirmés ni réhabilités. Aucune proposition ne déclare dépassées les condamnations antérieures (proposition 80 du Syllabus non engagée) ; à l'inverse, les notes officielles ancrent la déclaration dans Divini illius magistri (12 citations), Non abbiamo bisogno (2) et Mit brennender Sorge (1). Note 0.

## 6. Scores et calcul

Calcul de la colonne A (norme préconciliaire stricte) :

```text
L4 : 1 × 3 = 3
L5 : 1 × 3 = 3
Autres critères : 0
Score A = 3 + 3 = 6 / 90
```

Calcul de la colonne B (continuité justifiée) :

```text
L4 : 1 × 3 = 3
Autres critères : 0
Score B = 3 / 90
```

Fourchettes, par somme pondérée des bornes par critère :

```text
Colonne A, borne basse : L4 1×3 = 3
Colonne A, borne haute : L1 1×3 + L4 2×3 + L5 1×3 + L10 1×2 + L12 1×2 = 3 + 6 + 3 + 2 + 2 = 16
Colonne B, borne basse : 0
Colonne B, borne haute : L4 1×3 + L5 1×3 = 6
```

Classification (grille : 0-9 aucun indice libéral sérieux ; 10-24 tendances libérales ; 25-44 orientation libérale caractérisée ; 45-90 système libéral) :

- **Classification A : aucun indice libéral sérieux (6 / 90)** — la borne haute de lecture sévère (16) resterait dans les tendances libérales.
- **Classification B : aucun indice libéral sérieux (3 / 90).**

## 7. Drapeaux rouges

| Drapeau (matrice, § 5) | Condition | Résultat |
|---|---|---|
| 1 | L3 = 3 (équivalence explicite des religions) | Non : L3 = 0, contraire affirmé. |
| 2 | L4 = 3 et L5 ≥ 2 | Non : L4 = 1, L5 = 1 (A). |
| 3 | L7 = 3 (subordination explicite de l'Église) | Non : L7 = 0. |
| 4 | L5 = 3 ou L6 = 3 dans un texte doctrinal central | Non : L5 = 1, L6 = 0. La clause d'exception postconciliaire (cadre de l'immunité de coercition avec verrous) n'a pas à être mobilisée. |
| 5 | L12 = 3 avec négation des condamnations antérieures | Non : L12 = 0 ; les notes officielles citent au contraire la norme éducative préconciliaire. |

Aucun drapeau rouge déclenché ; aucune classification minimale imposée.

## 8. Test de continuité

| Verrou | Présent ? | Citation / justification | Silence résiduel |
|---|---|---|---|
| Devoir envers la vérité religieuse | Oui | Fin ultime (art. 1) ; mystère du salut (art. 2) ; « unique Maître, le Christ » (art. 8) ; foi et raison « vers l'unique vérité » (art. 10). | Non |
| Liberté comme immunité de coercition, non droit à l'erreur | Non trouvé | Contrôle lexical : `immunita-` 0, `coercit-` 0, `tolera-` 0 ; seule qualification : `debita` (art. 7). | Oui — porteur de la tension L4 |
| Limites par ordre moral objectif et bien commun | Partiel | Valeurs morales et conscience droite (art. 1) ; bien commun temporel (art. 3, 6) ; bien de l'humanité (art. 12) ; non appliqué expressément à la liberté religieuse de l'art. 7. | Oui, partiel |
| Droits propres et mission publique de l'Église | Oui | Mission divine d'enseigner (art. 3) ; droit scolaire « proclamé à nouveau » (art. 8) ; présence publique de la pensée chrétienne (art. 10). | Non |
| Devoirs de l'autorité civile envers Dieu / vraie religion | Partiel | Devoir des gouvernants de garantir le droit sacré incluant la connaissance et l'amour de Dieu (art. 1) ; silence sur la vraie religion (`veram religionem` : 0 occurrence). | Oui — reconnaissance spéciale non évoquée |
| Rapport explicite aux condamnations antérieures | Oui, pour la matière éducative | Notes officielles : Divini illius magistri citée 12 fois, Non abbiamo bisogno 2 fois, Mit brennender Sorge 1 fois ; en revanche Quanta cura, Syllabus et Immortale Dei : 0 occurrence. | Oui, pour la matière liberté religieuse |

**Statut de continuité retenu : tension non résolue** — à portée limitée : elle concerne le seul critère de la liberté religieuse en matière éducative (L4), où le verrou définitionnel manque ; la continuité est démontrée pour la neutralité de l'État (L5, avec silence résiduel) et, par ancrage normatif explicite, pour toute la matière éducative propre du texte (L10 et connexes).

## 9. Décharges

1. Vérité objective maintenue : éducation ordonnée à la fin ultime (art. 1) ; foi et raison conspirent « en l'unique vrai » (art. 10) ; le Christ « unique Maître » (art. 8).
2. Mission publique de l'Église maintenue : annonce du salut à tous (art. 3) ; droit de fonder et diriger des écoles de tout ordre « proclamé à nouveau », en se réclamant de « très nombreux documents du Magistère » (art. 8).
3. Droit parental naturel, antérieur à l'État : parents « premiers et principaux éducateurs » (art. 3), conforme à Divini illius magistri et opposé à l'opinion condamnée par Quanta cura (droits parentaux dérivés de la seule loi civile).[^15]
4. Anti-étatisme scolaire conforme à la norme : exclusion de tout monopole scolaire (art. 6), dans la ligne de Divini illius magistri (« nefas est » de contraindre les familles vers les seules écoles d'État) et des propositions 45 et 47 du Syllabus.
5. Ordre surnaturel premier : l'éducation chrétienne vise « principalement » l'initiation au mystère du salut (art. 2) ; catéchèse première parmi les moyens propres (art. 4).
6. Famille et mariage : sacrement de mariage (art. 3) ; vocations de l'homme et de la femme fixées par la providence divine (art. 8).
7. Devoir religieux positif demandé aux gouvernants (art. 1) : la jeunesse ne doit jamais être privée du droit sacré d'être portée vers Dieu.
8. Garde du régime scolaire catholique : devoir des parents catholiques de confier leurs enfants aux écoles catholiques « où et quand ils le peuvent » (art. 8).

## 10. Jugement motivé

**Ce que la colonne A établit.** Confrontée directement à la norme préconciliaire, la déclaration sur l'éducation chrétienne est un texte massivement conforme sur sa matière propre : les thèses condamnées de l'éducation sécularisée (Syllabus 45-48), de l'étatisme scolaire et de la dérivation civile des droits parentaux (Quanta cura) y sont contredites expressément, avec un ancrage normatif explicite et répété dans Divini illius magistri. Deux points seulement engagent la matrice, tous deux au niveau de l'ambiguïté (note 1) : d'une part, l'articulation du financement public sur la conscience de tous les parents et l'éloge appuyé (`dilaudat`) des autorités attentives au pluralisme et à la « liberté religieuse due », sans définition de cette liberté ni distinction formulée entre tolérance civile et approbation (critère L4) ; d'autre part, le silence, vérifié lexicalement, sur le devoir de la société civile envers la vraie religion au sens d'Immortale Dei, dans un texte qui décrit longuement l'office scolaire de l'État (critère L5). Le score A de 6/90 relève de la classe « aucun indice libéral sérieux ».

**Ce que la colonne B démontre ou ne démontre pas.** Pour la neutralité de l'État, la continuité est démontrée : le texte impose aux gouvernants un devoir positif en matière religieuse et maintient la mission publique de l'Église ; seul demeure un silence résiduel sur la reconnaissance spéciale de la vraie religion. Pour la liberté religieuse éducative, la continuité n'est que possible, non articulée : le qualificatif `debita`, l'ancrage du dispositif dans le droit parental naturel et le renvoi de la note officielle 24 à Pie XII orientent vers une lecture catholique (tolérance ordonnée et droit naturel des parents), mais le verrou définitionnel — liberté comme immunité de coercition injuste, refus d'un droit moral à l'erreur — manque dans le texte : tension non résolue, la note ne baisse pas. Le score B de 3/90 relève de la classe « aucun indice libéral sérieux ».

**Distinctions appliquées.** Ce que l'article 7 loue relève, au plus, de la tolérance civile organisée et d'une immunité dans le choix éducatif : le texte n'énonce ni approbation morale des principes religieux erronés des familles, ni droit à l'erreur (aucun `ius` dans le membre de phrase latin), ni indifférentisme (l'unicité du Christ et la mission de l'Église sont affirmées ailleurs dans le même document). Ce que le texte laisse indéterminé, c'est le fondement de la « liberté religieuse due » : tolérance en vue d'un bien supérieur, au sens de Ci riesce, ou droit civil positif ; cette indétermination est exactement ce que mesure la note 1.

**Ce que le score ne mesure pas.** Ni les intentions des Pères conciliaires, ni la culpabilité subjective de quiconque, ni la qualification canonique du texte, ni sa valeur pastorale ou pédagogique globale, ni la question moderniste (matrice distincte) ; un score bas signifie seulement que les critères libéraux définis par la matrice ne sont pas établis.

## 11. Tensions signalées non tranchées

1. **Liberté religieuse éducative et régime préconciliaire de la tolérance.** L'éloge des autorités aidant toutes les familles à éduquer religieusement leurs enfants « dans toutes les écoles » (art. 7) demande à être articulé avec le premier principe de Ci riesce (ce qui ne répond pas à la vérité n'a objectivement aucun droit) et avec les propositions 77-79 du Syllabus ; cette articulation relève de la déclaration Dignitatis humanae et d'une herméneutique magistérielle qui excèdent la présente matrice. Signalée, non tranchée.
2. **Éducation sexuelle.** Divini illius magistri condamne la méthode « quae sexualis putide dicitur » en tant que naturaliste (moyens purement naturels, publicité imprudente, exclusion du secours religieux) ; la déclaration prescrit une `positiva et prudenti educatione sexuali` (art. 1). L'adjectif `prudenti` et le cadre chrétien d'ensemble séparent la prescription conciliaire de la méthode condamnée, mais le rapport exact entre les deux textes (méthode condamnée en tant que naturaliste, ou réserve plus large) n'est pas tranché par la matrice. Signalée, non tranchée.
3. **Écoles neutres et mixtes.** La discipline préconciliaire (rappelée par Divini illius magistri : interdiction pour les jeunes catholiques, tolérance au jugement de l'Ordinaire) n'est pas réitérée ; la déclaration lui substitue un accompagnement pastoral des catholiques des écoles non catholiques (art. 7) et le devoir conditionné (« où et quand ils le peuvent ») de choisir l'école catholique (art. 8). Changement d'économie disciplinaire, non thèse libérale ; la matrice ne mesure pas la discipline. Signalée, non tranchée.

## 12. Glossaire minimal

- **Indifférentisme** : doctrine tenant les religions pour également valables devant Dieu ou pour le salut.
- **Tolérance civile** : fait pour l'autorité de ne pas empêcher un mal (ici l'erreur religieuse) en vue d'un bien supérieur, sans l'approuver.
- **Immunité de coercition** : liberté négative de n'être pas contraint par la force en matière religieuse ; à distinguer d'un droit positif de répandre l'erreur.
- **Approbation morale** : jugement déclarant bon en soi ce qui est permis ou aidé ; la tolérance ne l'implique pas.
- **Droit à l'erreur** : prétendu droit moral ou social de professer et propager l'erreur religieuse ; thèse condamnée que mesure le critère L4.
- **Silence qualifié** : absence, vérifiée par comptage lexical, d'un verrou attendu là où le sujet du texte l'exigeait ; il fonde une note 1.
- **Verrou de continuité** : passage, clause ou note identifiable du texte qui exclut positivement une thèse condamnée ; seul un verrou autorise une baisse de la colonne B.
- **Justice distributive** : partie de la justice qui répartit charges et biens communs selon ce qui est dû à chacun.
- **Subsidiarité** : principe réservant à la communauté supérieure les seules tâches que les communautés inférieures (ici la famille) ne peuvent accomplir.
- **Société parfaite** : société possédant en propre tous les moyens de sa fin ; l'Église l'est dans l'ordre surnaturel, l'État dans l'ordre temporel.

## 13. Limites

- **Codeur unique** : cotation non contrôlée par un second codeur ; fiabilité inter-codeurs non calculée.
- **Langue de référence** : latin promulgué lu intégralement en local ; les mots décisifs (`debita libertas religiosa`, `secundum conscientiam suam`, `pluralismo... vigenti`, `laudatas`) ont été tranchés sur le latin. La traduction française officielle locale diverge sur un point décisif (« droit à la liberté religieuse » pour `debitae libertati religiosae`) ; la fiche suit le latin.
- **État de la transcription latine locale** : trois anomalies matérielles sans portée doctrinale — le marqueur d'article « 4 » manque avant « In munere suo educationis explendo » (ligne 148 ; l'article 4 est identifiable par la traduction française et par la continuité du texte) ; « possitn » pour « possit » (ligne 269) ; « 833) » pour « (33) » (ligne 321). Le HTML archivé fait foi en cas de doute.
- **Source non vérifiable localement** : l'allocution de Pie XII aux maîtres catholiques de Bavière (31 décembre 1956), citée par les notes officielles 19, 24 et 25 de la déclaration, n'est pas dans le corpus normatif local ; son contenu n'a pas été utilisé comme preuve, seule l'existence du renvoi a été constatée.
- **Corpus normatif** : clos au 11 octobre 1962 ; Pacem in terris, citée six fois par les notes officielles de la déclaration, a été traitée comme simple fait de texte (ADR-0002), ni à charge ni à décharge.
- **Ce que la matrice ne mesure pas** : modernisme (matrice distincte), validité canonique, intentions et culpabilité subjective, opportunité pastorale ; les tensions listées ci-dessus sont signalées, non tranchées.

## Notes

[^1]: Décisions locales : `docs/adr/0001-neutralite-probatoire-stricte-unifiee.md`, `docs/adr/0002-vatican2-exclu-des-normes-corpus-clos-par-matiere.md`, `docs/adr/0003-corpus-magisteriel-central-sources-magistere.md`, `docs/adr/0004-statut-retroactif-des-analyses-anterieures.md`. Cadre : `AGENTS.md` (Principe anti-biais, Langues de référence, Conciles, Libéralisme) ; `skills/analyse-liberalisme/SKILL.md` ; `skills/analyse-liberalisme/references/protocole-cotation-liberalisme.md` ; `skills/analyse-liberalisme/references/standards-redaction-liberalisme.md`.
[^2]: Concile Vatican II, déclaration Gravissimum Educationis, texte latin : `sources/magistere/vatican2/langue-reference-latin/09-gravissimum-educationis_lt.md` ; source officielle : https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_decl_19651028_gravissimum-educationis_lt.html.
[^3]: Traduction française : `sources/magistere/vatican2/traduction-travail-fr/09-gravissimum-educationis_fr.md` ; source officielle : https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_decl_19651028_gravissimum-educationis_fr.html.
[^4]: Matrice : `liberalisme/03-matrice/matrice-evaluation-liberalisme.md`. Manifest des sources normatives : `liberalisme/05-sources/00-MANIFEST-SOURCES-NORMATIVES-LIBERALISME.md`. Borne du corpus : ADR-0002.
[^5]: Comptages exécutés le 2026-07-10 (`rg -i`, complétés d'un comptage Python à blancs normalisés pour les locutions coupées en fin de ligne, tel `debitae libertati / religiosae`). Motifs et chiffres reproduits intégralement dans le tableau de la section 3.
[^6]: Pie XI, Divini illius magistri (1929), latin : `sources/magistere/preconciliaire/langue-reference-latin/divini-illius-magistri-1929-la.md`, ligne 104 : le droit éducatif des parents est soumis « non modo auctoritati et iudicio Ecclesiae..., sed etiam vigilantiae ac tutelae, pro communi bono, Civitatis » (« non seulement à l'autorité et au jugement de l'Église..., mais aussi à la vigilance et à la tutelle de l'État en vue du bien commun », traduction de travail).
[^7]: Gravissimum Educationis, art. 6, latin local lignes 178-183 ; extrait E10 du fichier d'extraits. La note officielle 20 du texte renvoie au IIIe concile provincial de Cincinnati (1861) et à Divini illius magistri (AAS 22, pp. 60, 63 s.).
[^8]: Gravissimum Educationis, art. 7, latin local lignes 216-220 ; extrait E13.
[^9]: Vérification du mot décisif sur le latin : `debitae libertati religiosae consulentes` (art. 7) ; la traduction officielle française locale porte « soucieuses du droit à la liberté religieuse ». Voir extrait E13 et la règle « Langues de référence » d'`AGENTS.md`.
[^10]: Pie XI, Divini illius magistri, lignes 44 et 80 (extraits N1, N2) ; Pie IX, Quanta cura (1864), latin : `sources/magistere/preconciliaire/langue-reference-latin/quanta-cura-1864-la.md`, ligne 22 (extrait N7) ; Pie XII, Ci riesce (1953), italien : `sources/magistere/preconciliaire/langue-reference-it/ci-riesce-1953-it.md`, lignes 53-57 (extrait N9).
[^11]: Divini illius magistri, ligne 104 (extrait N3) : interdiction de la contrainte scolaire d'État « contra christianae conscientiae officia vel contra quam legitime malint » et devoir d'employer les ressources communes « in eorum utilitatem, a quibus accepit » ; le texte invoque « iustitiae quae suum cuique tribuit » (« la justice qui rend à chacun le sien »).
[^12]: Gravissimum Educationis, note officielle 24 : Pie XII, allocution aux maîtres catholiques de Bavière, 31 décembre 1956 (Discorsi e Radiomessaggi XVIII) ; texte absent du corpus local, renvoi constaté sans exploitation du contenu.
[^13]: Léon XIII, Immortale Dei (1885), latin : `sources/magistere/preconciliaire/langue-reference-latin/immortale-dei-1885-la.md`, section 3, ligne 23 (extrait N8) : « civitates non possunt, citra scelus, gerere se tamquam si Deus omnino non esset... » (« les cités ne peuvent, sans crime, se conduire comme si Dieu n'existait absolument pas... », traduction de travail).
[^14]: Pie IX, Syllabus errorum (1864), latin : `sources/magistere/preconciliaire/langue-reference-latin/syllabus-errorum-1864-la.md`, propositions 45, 47, 48 (lignes 226, 235, 239) et 77-80 (lignes 379-391) ; extraits N6. Rappel : le Syllabus condamne les propositions qu'il énonce.
[^15]: Quanta cura, ligne 22 (extrait N7) : est condamnée l'opinion selon laquelle « ex lege tantum civili dimanare ac pendere iura omnia parentum in filios, cum primis vero ius institutionis, educationisque curandae » (« c'est de la seule loi civile que découlent et dépendent tous les droits des parents sur leurs enfants, avant tout le droit de veiller à leur instruction et à leur éducation », traduction de travail).
