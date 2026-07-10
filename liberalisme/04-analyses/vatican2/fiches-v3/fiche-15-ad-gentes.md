# Fiche 15 — Ad gentes (décret sur l'activité missionnaire de l'Église) — matrice du libéralisme

Version 3 du 2026-07-10. Protocole uniformisé (ADR-0001 à ADR-0004). Corpus normatif clos au 11 octobre 1962 ; sources normatives locales lues en langue de référence (`sources/magistere/preconciliaire/`, manifest : `liberalisme/05-sources/00-MANIFEST-SOURCES-NORMATIVES-LIBERALISME.md`). Analyse par codeur unique.

> Analyse reconstruite depuis les sources primaires, la langue de référence et la matrice ou le référentiel local applicable ; les connaissances générales du modèle ne sont pas utilisées comme preuve.

## 1. Identification

- Texte : Ad gentes, décret sur l'activité missionnaire de l'Église.
- Auteur / institution : concile Vatican II, promulgation par Paul VI.
- Date : 7 décembre 1965.
- Genre : décret conciliaire (doctrinal en son premier chapitre, disciplinaire et pastoral pour l'essentiel du dispositif).
- Langue de référence : latin promulgué ; fichier local lu intégralement, conclusion, souscriptions et notes officielles comprises.[^1]
- Aide de lecture : traduction française locale, consultée seulement en contrôle ; toutes les cotations sont prises sur le latin.[^1]
- Statut : texte postérieur au 11 octobre 1962 → double colonne A/B obligatoire.
- Texte entier lu : oui (3 250 lignes du fichier latin, notes officielles 1 à 175 incluses).

## 2. Cadrage et question de recherche

La matrice locale du libéralisme mesure les thèses libérales condamnées par le magistère préconciliaire (de Mirari vos, 1832, à l'ouverture de Vatican II, 11 octobre 1962, Ci riesce, 1953, incluse).[^2] Elle ne mesure ni le modernisme, ni la validité canonique du décret, ni les intentions de ses auteurs, ni sa réception postconciliaire. Pacem in terris (11 avril 1963) et Dignitatis humanae sont hors norme : elles ne servent ni à charge ni à décharge ; elles ne peuvent être que des faits de texte.

Question de recherche : ce décret affirme-t-il, présuppose-t-il ou rend-il ambiguës des thèses libérales condamnées ? Pour un texte postérieur à Vatican II : la continuité avec Quanta cura, le Syllabus errorum, Immortale Dei, Libertas praestantissimum et les textes connexes est-elle démontrée, seulement possible, ou non démontrée ?

Formule anti-biais canonique, verbatim :

> Analyse reconstruite depuis les sources primaires, la langue de référence et la matrice ou le référentiel local applicable ; les connaissances générales du modèle ne sont pas utilisées comme preuve.

## 3. Contrôle lexical chiffré (latin)

Contrôle effectué avec `rg` sur le fichier latin local, texte et notes officielles compris.[^3] Il fonde les notes 0 assises sur une absence et vérifie les mots décisifs.

| Terme cherché (motif) | Occurrences | Constat |
|---|---:|---|
| `conscientia` | 3 | Toutes au sens de prise de conscience d'une responsabilité missionnaire (art. 35, 36, 39) ; aucune au sens de norme morale autonome. |
| `libertas` / `libertat*` / `libere` | 6 (corps du texte) + 2 (notes officielles) | Corps : « libere creans » (art. 2), « vitam suam libere... poneret » (art. 4), « fidem, libertatem et pacem Christi » (art. 5), « fermentum libertatis » (art. 8), « libere convertantur » (art. 13), « libere et ordinatim conspirantes » (art. 28). Notes : citation d'Irénée (note 48), intitulé de Dignitatis humanae (note 73). Aucune revendication d'une liberté civile de l'erreur ; l'expression « libertas religiosa » est absente du corps du décret. |
| `tolerantia` | 0 | La question de la tolérance civile des cultes n'est pas traitée. |
| `neutral*` | 0 | Aucune thèse de neutralité religieuse de l'État. |
| `separatio` | 1 | Art. 13, ruptures personnelles du converti ; aucune occurrence au sens de séparation de l'Église et de l'État. |
| `indifferentism*` | 2 | Art. 15 : l'indifférentisme est exclu nommément ; art. 20 : « indifferentismus religiosus » comme phénomène sociologique à considérer. |
| `matrimoni*` / `coniug*` | 0 | Le mariage n'est pas traité : critère L11 non engagé par le sujet. |
| `semina` / `semen` | 11 (motif large, dérivés compris : « seminaria », séminaires, etc.) | Occurrences pertinentes pour L3 : « semina Verbi » (art. 11, 15), « semina... a Deo indita » (art. 18), « seminatum » (art. 9). |
| `ius sacrum` / `vindicat` | 3 | « ius sacrum evangelizandi » (art. 7) ; « nullam aliam auctoritatem sibi vindicat » (art. 12) ; « fortiter vindicat ius » (art. 13). |

## 4. Grille des douze critères

Les citations sont données en extrait court ; le texte complet, la traduction et la localisation figurent dans le fichier d'extraits.[^4]

| Critère | Objet | A stricte | Fourchette A | B continuité | Fourchette B | Coef. | Points A | Points B | Justification abrégée |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| L1 | Autonomie conscience/raison | 0 | 0 | 0 | 0 | 3 | 0 | 0 | « conscientia » : 3 occurrences, toutes au sens de responsabilité (contrôle lexical) ; la conversion libre (art. 13) est ordonnée à la vérité (garde-fou). |
| L2 | Positivisme moral/juridique | 0 | 0 | 0 | 0 | 3 | 0 | 0 | Aucun passage ne fait de la loi civile ou du fait social la source du droit. |
| L3 | Indifférentisme religieux | 1 | 0-1 | 0 | 0-1 | 3 | 3 | 0 | Vocabulaire récurrent des semences et richesses divinement départies aux nations (art. 3, 9, 11, 18) et commune profession de foi avec les frères séparés (art. 15) ; verrous : art. 7 (nécessité de l'Église et de la conversion), art. 9 (libération et restitution au Christ), art. 15 (indifférentisme exclu nommément). |
| L4 | Droit illimité de l'erreur | 0 | 0-1 | 0 | 0 | 3 | 0 | 0 | Art. 13 : non-coercition de la foi et droit de ne pas en être détourné ; matière du garde-fou, conforme à Immortale Dei 18 ; aucun droit de professer l'erreur. Le renvoi de la note officielle 73 à Dignitatis humanae est un fait de texte. |
| L5 | Neutralité religieuse de l'État | 0 | 0 | 0 | 0 | 3 | 0 | 0 | Aucune thèse sur l'État neutre (contrôle lexical) ; au contraire, art. 41 : la cité terrestre doit être « fondée dans le Seigneur et dirigée vers lui ». |
| L6 | Séparation Église-État | 0 | 0 | 0 | 0 | 2 | 0 | 0 | « separatio » : 1 occurrence, hors sujet ; la non-ingérence de l'art. 12 relève de la distinction des compétences (garde-fou). |
| L7 | Subordination de l'Église | 0 | 0 | 0 | 0 | 3 | 0 | 0 | Les missions sont dirigées par le Saint-Siège et les évêques (art. 29-30) ; aucun pouvoir civil sur la mission. |
| L8 | Église réduite au privé | 1 | 0-1 | 0 | 0 | 2 | 2 | 0 | Art. 12 : « Nullam aliam auctoritatem sibi vindicat nisi ut... ministret » (aucune autre autorité que le service), formule d'apparence absolue ; verrous : art. 7 (« ius sacrum evangelizandi »), art. 13 (« fortiter vindicat ius »), art. 4 (manifestation publique), art. 22 (primauté de Pierre), art. 29 (direction romaine). |
| L9 | Souveraineté populaire absolue | 0 | 0 | 0 | 0 | 2 | 0 | 0 | Sujet non traité ; aucun passage candidat. |
| L10 | Éducation sécularisée | 0 | 0 | 0 | 0 | 2 | 0 | 0 | Art. 12 : les écoles restent « moyen éminent de former la jeunesse chrétienne » ; le service civilisateur s'ajoute (« non tantum... sed simul »), il ne se substitue pas. |
| L11 | Mariage sécularisé | 0 | 0 | 0 | 0 | 2 | 0 | 0 | Sujet absent (contrôle lexical : 0 occurrence) ; le genre missionnaire n'exigeait pas de verrou. |
| L12 | Conciliation avec le libéralisme | 0 | 0 | 0 | 0 | 2 | 0 | 0 | L'adaptation aux cultures est encadrée (art. 22 : syncrétisme exclu) ; usage instrumental des méthodes modernes (art. 29) ; mise en garde contre la sécularisation moderne (art. 11) ; aucune disqualification des condamnations antérieures. |

## 5. Scores et calcul

Calcul de la colonne A (norme préconciliaire stricte) :

```text
L3 : 1 × 3 = 3
L8 : 1 × 2 = 2
Autres critères : 0
Total A = 3 + 2 = 5 / 90
```

Calcul de la colonne B (continuité justifiée) :

```text
Tous critères : 0
Total B = 0 / 90
```

Fourchettes (somme pondérée des bornes par critère) :

```text
A, borne basse : 0 (tous minima à 0)
A, borne haute : L3 1×3 + L4 1×3 + L8 1×2 = 8
B, borne basse : 0
B, borne haute : L3 1×3 = 3
```

La borne haute A (8/90) supposerait de coter L4 à 1 au titre du renvoi officiel à Dignitatis humanae et de refuser le contexte immédiat de l'article 12 pour L8 ; la borne haute B (3/90) supposerait d'exiger, pour l'article 15, une articulation explicite avec la discipline antérieure des assemblées interconfessionnelles, que le texte ne donne pas. Ces lectures sont documentées ci-dessous.

Classification A : **5/90 — aucun indice libéral sérieux** (classe 0-9).
Classification B : **0/90 — aucun indice libéral sérieux** (classe 0-9).

## 6. Instruction des critères sensibles

### 6.1 Critère L3 — indifférentisme religieux : A = 1 (fourchette 0-1), B = 0

Le critère L3 demande si les religions sont traitées comme également vraies ou également salvifiques.[^5]

Constat textuel. Le décret valorise de façon récurrente ce que les nations possèdent religieusement avant l'Évangile : les entreprises « même religieuses » par lesquelles les hommes cherchent Dieu peuvent « parfois être tenues pour une pédagogie vers le Dieu vrai ou une préparation évangélique » (art. 3) ; « tout ce qui, de vérité et de grâce, se trouvait déjà chez les nations comme par une secrète présence de Dieu » (art. 9) ; les « semences du Verbe » cachées dans les traditions nationales et religieuses et les « richesses que le Dieu munificent a dispensées aux nations » (art. 11) ; les semences des traditions ascétiques et contemplatives « déposées par Dieu dans les cultures antiques avant même la prédication de l'Évangile » (art. 18). L'article 15 demande en outre une action œcuménique comportant, « autant qu'elle est possible », une commune profession de foi en Dieu et en Jésus-Christ avec les frères séparés, et une coopération jusque dans le domaine « religieux ».[^6]

Ce que le texte n'affirme pas. Aucun passage ne dit que les religions non chrétiennes seraient des voies équivalentes de salut, ni que la confession catholique serait une forme parmi d'autres de la vraie religion. Le décret affirme le contraire en propres termes : un seul médiateur, « il n'y a de salut en aucun autre », nécessité de la conversion et de l'incorporation baptismale, impossibilité d'être sauvé pour qui refuse d'entrer dans l'Église catholique la sachant nécessaire (art. 7, reprenant Lumen gentium 14).[^7] Les biens religieux des nations doivent être « illuminés et guéris » (art. 3), « libérés des contagions mauvaises et restitués à leur auteur, le Christ » (art. 9), « éclairés de la lumière évangélique, libérés et ramenés sous la seigneurie du Dieu Sauveur » (art. 11). L'article 15 écarte nommément « toute apparence d'indifférentisme et de confusionnisme ».

Inférence. Le dispositif missionnaire tout entier (conversion, catéchuménat, plantation de l'Église) présuppose la non-équivalence des religions ; l'inférence contraire n'est pas nécessaire ni même naturelle.

Réception possible. Le vocabulaire des semences et des richesses divinement départies, détaché de ses verrous, peut nourrir une lecture latitudinariste (valeur salvifique propre des religions) ; de même, la commune profession de foi de l'article 15, détachée de sa clause d'exclusion, peut être lue dans le sens d'un œcuménisme d'équivalence, dont la discipline antérieure se méfiait (Mortalium animos).[^8] Ce risque de lecture n'est pas le texte.

Jugement de cotation (A) et de continuité (B). En colonne A, qui enregistre les difficultés apparentes sans présumer l'harmonisation, la récurrence de ce vocabulaire positif et le dispositif nouveau de l'article 15 constituent une ambiguïté de niveau 1 ; le garde-fou (les « éléments de vérité » et « semences de bien » ne suffisent pas à coter) empêche toute note supérieure, et la borne basse 0 reste défendable si l'on tient que les verrous internes aux mêmes phrases sont des constats textuels opposables dès la colonne A. En colonne B, les verrous sont présents, explicites et centraux : nécessité de l'Église (art. 7), restitution au Christ (art. 9), exclusion nominale de l'indifférentisme (art. 15) ; ils excluent positivement la thèse condamnée par Mirari vos et par la proposition XVI du Syllabus.[^9] Continuité démontrée pour ce critère ; B = 0. La borne haute B (1) supposerait d'exiger une articulation explicite avec la discipline de Mortalium animos, que le texte ne fournit pas ; cette absence est signalée en tension, non tranchée ici.

### 6.2 Critère L8 — négation de l'Église société parfaite et publique : A = 1 (fourchette 0-1), B = 0

Constat textuel. Article 12 : « Ecclesia vero nullo modo vult se in moderamen terrenae civitatis ingerere. Nullam aliam auctoritatem sibi vindicat nisi ut, Deo adiuvante, caritate et fideli servitio hominibus ministret » (« Mais l'Église ne veut en aucune manière s'ingérer dans le gouvernement de la cité terrestre. Elle ne revendique pour elle-même aucune autre autorité que celle de servir les hommes, Dieu aidant, par la charité et un service fidèle », traduction de travail).[^10]

Ce que le texte n'affirme pas. Le passage ne dit pas que l'Église serait une association privée, ni que ses droits dépendraient d'une concession de l'État ; il ne traite pas du statut juridique public de l'Église dans la cité.

Inférence. Lue dans son contexte (la collaboration temporelle des fidèles en pays de mission), la phrase borne la renonciation à l'ordre du « moderamen terrenae civitatis », le gouvernement de la cité terrestre : c'est la distinction classique des compétences, que le garde-fou du critère L6 exclut de la cotation. Mais la seconde phrase, par sa forme absolue (« nullam aliam auctoritatem », aucune autre autorité), peut être lue isolément comme une renonciation générale à toute autorité propre au profit du seul service : cette lecture réduirait l'Église à un ministère moral de service, matière du critère L8.

Réception possible. Usage de la formule comme si l'Église avait abdiqué ses droits publics propres ; le texte ne le porte pas, mais la formule le permet hors contexte.

Jugement de cotation (A) et de continuité (B). Colonne A : ambiguïté réelle de formulation, note 1 (borne 0 défendable par le contexte immédiat). Colonne B : verrous textuels présents et cités — « la nécessité incombe à l'Église, et en même temps le droit sacré, d'évangéliser » (art. 7 : « ius sacrum evangelizandi ») ; l'Église « revendique avec force le droit » que nul ne soit détourné de la foi (art. 13 : « fortiter vindicat ius ») ; manifestation publique de l'Église (art. 4) ; primauté intacte de la Chaire de Pierre (art. 22) ; direction universelle des missions par un dicastère romain sous l'autorité du Souverain Pontife (art. 29). Ces verrous maintiennent une autorité et des droits propres, publics et universels, de l'Église, au sens d'Immortale Dei (« societas genere et iure perfecta », société parfaite en son genre et en son droit).[^11] Continuité démontrée ; B = 0.

### 6.3 Critère L4 — droit illimité de l'erreur : A = 0 (fourchette 0-1), B = 0

L'article 13 énonce : « L'Église interdit sévèrement de contraindre quiconque à embrasser la foi, ou de l'y amener ou attirer par des procédés importuns, comme elle revendique aussi avec force le droit que personne ne soit détourné de la foi par des vexations injustes. »[^12] Constat textuel : deux immunités sont affirmées — nul n'est forcé d'entrer dans la foi ; nul n'est arraché à la foi par vexations injustes. Ce que le texte n'affirme pas : aucun droit naturel ou civil de professer ou de répandre l'erreur religieuse. La première immunité est la doctrine préconciliaire expresse : Immortale Dei 18, « ut ad amplexandam fidem Catholicam nemo invitus cogatur » (« que personne ne soit contraint malgré soi d'embrasser la foi catholique »).[^13] La seconde protège la vraie foi, elle ne protège pas l'erreur. Le garde-fou du critère (refus de forcer la foi, immunité contre une coercition injuste) s'applique : note 0. La note officielle 73 renvoie à Dignitatis humanae 2, 4 et 10 et à Gaudium et spes 21 : fait de texte consigné ; ce renvoi n'importe pas dans Ad gentes le dispositif du droit civil universel, que le décret n'énonce nulle part — d'où la borne haute 1 pour qui voudrait coter le renvoi lui-même, lecture non retenue parce que la cotation porte sur ce que ce texte affirme.

### 6.4 Critères L5, L10, L12 — zéros instruits

Critère L5 (neutralité religieuse de l'État) : le décret ne traite pas ex professo des devoirs de l'État ; le contrôle lexical (« neutral* » : 0 ; « tolerantia » : 0) confirme l'absence du sujet, et l'article 41 fournit un verrou positif : la construction de la cité terrestre doit être « fondée dans le Seigneur et dirigée vers lui ».[^14] Ce n'est pas un silence qualifié : le genre missionnaire n'exigeait pas de traiter le droit public ; note 0.

Critère L10 (éducation sécularisée) : l'article 12 tient ensemble la formation chrétienne de la jeunesse (« medium eximium ad formandam... iuventutem christianam ») et le service du développement humain ; la construction « non tantum... sed simul » (non seulement... mais en même temps) ajoute la seconde fin sans détrôner la première ; les écoles pour catéchistes et séminaires sont ecclésiastiques (art. 16-17, 26). Note 0.

Critère L12 (conciliation doctrinale avec le libéralisme moderne) : les marqueurs propres du critère — réconciliation demandée avec le libéralisme, disqualification des condamnations, adaptation érigée en norme doctrinale — sont absents. L'« aptatio » (adaptation) de l'article 22 est explicitement bornée : « toute apparence de syncrétisme et de faux particularisme sera écartée », sous le primat intact de Pierre ; l'usage de « méthodes scientifiques et d'instruments adaptés aux conditions de ce temps » (art. 29) est instrumental ; l'article 11 met en garde contre l'aliénation religieuse produite par la science et la technologie modernes. Le garde-fou (user d'institutions modernes, dialoguer, n'est pas coté si les principes condamnés sont rejetés ou encadrés) s'applique ; la proposition LXXX du Syllabus n'est ni affirmée ni approchée.[^15] Note 0.

## 7. Test de continuité (texte postérieur au 11 octobre 1962)

| Verrou | Présent ? | Citation / justification | Silence résiduel |
|---|---|---|---|
| Devoir envers la vérité religieuse | Oui | Art. 7 : conversion de tous au Christ « connu par la prédication de l'Église » ; art. 42 : que les nations soient « amenées à la connaissance de la vérité ». | Aucun. |
| Liberté comme immunité de coercition, non droit à l'erreur | Oui | Art. 13 : non-coercition de la foi et protection contre les vexations injustes ; aucun droit de l'erreur énoncé. | Aucun sur ce texte. |
| Limites par ordre moral objectif et bien commun | Non pertinent en propre | Le décret n'institue aucune liberté civile dont il faudrait borner l'exercice ; la collaboration temporelle est ordonnée à Dieu (art. 41). | Silence non porteur (sujet non engagé). |
| Droits propres et mission publique de l'Église | Oui | Art. 7 : « ius sacrum evangelizandi » ; art. 13 : « fortiter vindicat ius » ; art. 29 : direction romaine universelle. | Aucun. |
| Devoirs de l'autorité civile envers Dieu / vraie religion | Partiel | Art. 41 : la cité terrestre « fondée dans le Seigneur » — mais par l'action des laïcs ; les devoirs de l'État comme tel ne sont pas traités. | Silence résiduel non porteur : le sujet du décret ne l'exigeait pas ; aucun critère coté n'en dépend. |
| Rapport explicite aux condamnations antérieures | Non | Aucune mention de Quanta cura, du Syllabus ou des disciplines antérieures (Mortalium animos) ; les notes officielles s'appuient sur Maximum illud, Rerum Ecclesiae, Evangelii praecones, Fidei donum, Princeps Pastorum. | Silence résiduel ; sans effet sur les notes retenues (aucun critère à 2 ou 3), signalé en tension pour l'art. 15. |

Statut de la continuité : **continuité démontrée** pour les deux critères cotés (L3, L8), dont les verrous textuels internes excluent la thèse condamnée ; silences résiduels non porteurs sur le droit public chrétien et sur le rapport aux condamnations antérieures.

## 8. Drapeaux rouges

| Drapeau (matrice, § 5) | Déclenché ? | Motif |
|---|---|---|
| L3 = 3 (équivalence explicite des religions) | Non | L3 = 1 ; le contraire est affirmé (art. 7). |
| L4 = 3 et L5 ≥ 2 | Non | L4 = 0 ; L5 = 0. |
| L7 = 3 (subordination explicite de l'Église) | Non | L7 = 0. |
| L5 = 3 ou L6 = 3 dans un texte doctrinal central | Non | L5 = 0 ; L6 = 0 ; la clause d'exception postconciliaire n'a pas à jouer. |
| L12 = 3 avec négation des condamnations antérieures | Non | L12 = 0 ; aucune disqualification des condamnations. |

Aucun drapeau rouge déclenché ; aucune classification minimale imposée.

## 9. Décharges

1. Vérité objective et unicité du salut : un seul médiateur, « il n'y a de salut en aucun autre », nécessité de la foi, du baptême et de l'Église (art. 7).
2. Refus de tout indifférentisme, en propres termes : « seclusa omni tam indifferentismi et confusionismi... specie » (art. 15).
3. Droits publics propres de l'Église : « ius sacrum evangelizandi » (art. 7) ; « fortiter vindicat ius » (art. 13) ; primauté intacte (art. 22) ; direction romaine des missions (art. 29).
4. Ordre temporel non neutre : la cité terrestre doit être « fondée dans le Seigneur et dirigée vers lui » (art. 41) ; mise en garde contre la sécularisation moderne (art. 11).
5. Adaptation encadrée : exclusion du syncrétisme et du faux particularisme (art. 22).
6. Liberté de l'acte de foi conforme à la doctrine préconciliaire (art. 13 ; Immortale Dei 18).
7. Non-coercition distinguée de l'approbation : les biens religieux des nations sont à guérir, illuminer, libérer, restituer au Christ (art. 3, 9, 11).

## 10. Jugement motivé

Ce que la colonne A établit. Confronté directement à la norme préconciliaire stricte, le décret ne porte aucune thèse libérale condamnée. Deux ambiguïtés de niveau 1 subsistent : le vocabulaire récurrent des semences et richesses religieuses divinement départies aux nations, joint au dispositif œcuménique de l'article 15 (critère L3) ; et la formule d'apparence absolue de l'article 12 sur l'autorité de l'Église (critère L8). Score A : 5/90, classe « aucun indice libéral sérieux ».

Ce que la colonne B démontre. Les verrous exigés sont présents dans le texte même, souvent dans la même phrase que les formules sensibles : nécessité de l'Église et de la conversion, exclusion nominale de l'indifférentisme, droit sacré et public d'évangéliser, primauté romaine, cité terrestre ordonnée à Dieu. La continuité est démontrée pour les deux critères cotés ; score B : 0/90.

Ce que le score ne mesure pas : la validité canonique du décret, la prudence de ses choix pastoraux (notamment le dispositif œcuménique missionnaire), les intentions des Pères conciliaires, la réception postconciliaire, et le modernisme, qui relève d'une autre matrice.

## 11. Tensions signalées non tranchées

1. Article 15 et discipline antérieure des relations interconfessionnelles : la commune profession de foi et la collaboration religieuse avec les frères séparés, renvoyées aux normes du décret sur l'œcuménisme, ne sont pas articulées avec la discipline de Mortalium animos (refus des assemblées panchrétiennes ; unité par le retour).[^8] La question relève de la fiche d'Unitatis redintegratio et de l'herméneutique magistérielle ; elle est signalée, non tranchée. Le verrou anti-indifférentiste de l'article 15 empêche d'en faire ici une thèse condamnée.
2. Théologie des « semences du Verbe » : son articulation complète avec l'unicité de la religion révélée (proposition XVI du Syllabus a contrario) n'est pas développée par le décret lui-même ; les notes officielles l'adossent à saint Irénée, à Clément d'Alexandrie et à Pie XII (radio-message du 31 décembre 1952). Tension de développement doctrinal, non de contradiction textuelle.
3. Renvoi de la note officielle 73 à Dignitatis humanae : le rapport entre la non-coercition missionnaire (traditionnelle) et le dispositif juridique de la déclaration sur la liberté religieuse relève de la fiche de Dignitatis humanae ; consigné ici comme fait de texte.

## 12. Glossaire minimal

- Indifférentisme : opinion condamnée selon laquelle le salut peut s'obtenir par n'importe quelle profession de foi (Mirari vos).
- Latitudinarisme : variante qui tient les confessions chrétiennes ou les religions pour également valides devant Dieu.
- Immunité de coercition : protection négative contre la contrainte, distincte d'une approbation morale de ce qui est protégé.
- Droit à l'erreur : prétendu droit moral ou civil de professer et répandre l'erreur religieuse, condamné (Quanta cura ; Syllabus LXXVII-LXXIX).
- Société parfaite : société possédant en propre tous les moyens de sa fin, indépendante en son ordre ; qualification de l'Église dans Immortale Dei.
- Préparation évangélique (praeparatio evangelica) : disposition providentielle des cultures et de leurs biens à recevoir l'Évangile ; catégorie patristique reprise par le décret (art. 3, note officielle 8).
- Verrou de continuité : passage, clause ou distinction textuelle identifiable qui exclut positivement la thèse condamnée.
- Silence qualifié : absence d'un verrou là où le sujet du texte l'exigeait ; il se constate par contrôle lexical chiffré.

## 13. Limites

- Codeur unique ; aucune fiabilité inter-codeurs mesurée.
- Langue de référence : latin promulgué lu intégralement ; les traductions françaises des citations sont des traductions de travail de l'analyste, contrôlées sur la traduction locale.
- Corpus normatif : les sources normatives ont été vérifiées dans les fichiers locaux en langue de référence ; les numéros de ligne renvoient à ces fichiers, non aux éditions imprimées (Acta Sanctae Sedis / Acta Apostolicae Sedis) qu'ils transcrivent.
- Anti-ancrage : la fiche antérieure d'Ad gentes (`textes-individuels/`) n'a pas été lue ; aucune autre fiche de la version 3 n'a été lue. La synthèse de corpus V2 a été survolée pour le calibrage de forme exigé par le protocole ; ses cotations n'ont pas servi de source, mais son tableau récapitulatif mentionne des scores par texte : le risque résiduel d'ancrage est déclaré.
- La matrice mesure le libéralisme doctrinal et politique condamné avant le 11 octobre 1962 ; elle ne mesure ni le modernisme, ni la valeur pastorale du décret, ni les intentions ou la culpabilité de personnes ; aucun jugement canonique ou psychologique n'est porté.
- Les tensions listées en section 11 sont signalées, non résolues : leur traitement exigerait le protocole `developper-tension-theologique`.

## Notes

[^1]: Concile Vatican II, décret Ad gentes, 7 décembre 1965. Latin (langue de référence, lu intégralement) : `sources/magistere/vatican2/langue-reference-latin/14-ad-gentes_lt.md`, transcription de la page officielle <https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_decree_19651207_ad-gentes_lt.html>. Traduction française de travail (aide de lecture) : `sources/magistere/vatican2/traduction-travail-fr/14-ad-gentes_fr.md`.
[^2]: Matrice : `liberalisme/03-matrice/matrice-evaluation-liberalisme.md`. Protocole : `skills/analyse-liberalisme/references/protocole-cotation-liberalisme.md`. Borne du corpus normatif : ADR-0002 (`docs/adr/`), reprise dans `liberalisme/05-sources/00-MANIFEST-SOURCES-NORMATIVES-LIBERALISME.md`.
[^3]: Contrôle lexical du 2026-07-10, exécuté avec `rg -o -i` sur `sources/magistere/vatican2/langue-reference-latin/14-ad-gentes_lt.md` (texte, conclusion et notes officielles) ; motifs et comptes reproduits dans le tableau de la section 3. Les occurrences de liens et de notes purement bibliographiques (par exemple « Dignitatis Humanae » dans la note 73) sont signalées dans les constats lorsqu'elles expliquent un compte.
[^4]: Extraits complets, latin et traduction, localisés par article et par ligne locale : `liberalisme/04-analyses/vatican2/fiches-v3/extraits/extraits-15-ad-gentes.md`.
[^5]: Sources normatives du critère L3 : Grégoire XVI, Mirari vos (1832), `sources/magistere/preconciliaire/langue-reference-latin/mirari-vos-1832-la.md`, ligne 53 (définition de l'indifférentisme) ; Pie IX, Syllabus errorum (1864), propositions XV-XVIII et XXI, `sources/magistere/preconciliaire/langue-reference-latin/syllabus-errorum-1864-la.md`, lignes 86-122 ; Pie XI, Mortalium animos (1928), `sources/magistere/preconciliaire/langue-reference-latin/mortalium-animos-1928-la.md`.
[^6]: Ad gentes 3 (lignes 85-92), 9 (lignes 359-366), 11 (lignes 416-429), 18 (lignes 735-738), 15 (lignes 587-600) du fichier latin local ; texte et traduction dans le fichier d'extraits, extraits 2, 6, 7, 13, 11.
[^7]: Ad gentes 7, lignes 279-298 du fichier latin local (extrait 4), citant I Timothée 2, 4-6, Actes 4, 12 et Lumen gentium 14 (note officielle 40).
[^8]: Pie XI, Mortalium animos (1928), `sources/magistere/preconciliaire/langue-reference-latin/mortalium-animos-1928-la.md`, ligne 43 : « haec Apostolica Sedes numquam siverit suos acatholicorum interesse conventibus... » (« ce Siège apostolique n'a jamais permis aux siens de prendre part aux assemblées des acatholiques... », traduction de travail ; extrait N5).
[^9]: Syllabus errorum, proposition condamnée XVI : « Homines in cuiusvis religionis cultu viam aeternae salutis reperire aeternamque salutem assequi possunt » (« Les hommes peuvent trouver la voie du salut éternel et obtenir le salut éternel dans le culte de n'importe quelle religion », traduction de travail), fichier local cité note 5, ligne 91.
[^10]: Ad gentes 12, lignes 463-466 du fichier latin local (extrait 9) ; note officielle 62 (Matthieu 20, 26 ; 23, 11 ; allocution conciliaire de Paul VI du 21 novembre 1964).
[^11]: Léon XIII, Immortale Dei (1885), `sources/magistere/preconciliaire/langue-reference-latin/immortale-dei-1885-la.md`, ligne 27 : « societas est genere et iure perfecta... » (« une société parfaite en son genre et en son droit », traduction de travail ; extrait N4). Verrous d'Ad gentes : art. 7 (ligne 297), art. 13 (lignes 511-514), art. 4 (lignes 139-141), art. 22 (lignes 936-939), art. 29 (lignes 1142-1146).
[^12]: Ad gentes 13, lignes 511-514 du fichier latin local (extrait 10) ; note officielle 73 (lignes 2336-2343) : renvoi à Dignitatis humanae 2, 4, 10 et Gaudium et spes 21, consigné comme fait de texte (hors norme, ADR-0002).
[^13]: Léon XIII, Immortale Dei (1885), fichier local cité note 11, ligne 53 (extrait N4) ; même ligne pour la distinction entre tolérance patiente des cultes divers et égalité de droit avec la vraie religion (« si divina cultus varia genera eodem iure esse quo veram religionem, Ecclesia iudicat non licere... »).
[^14]: Ad gentes 41, lignes 1484-1488 du fichier latin local (extrait 17), citant Lumen gentium 46 (note officielle 172).
[^15]: Syllabus errorum, proposition condamnée LXXX, fichier local cité note 5, ligne 391 ; critère L12 de la matrice (« conciliation doctrinale avec le libéralisme moderne ») et son garde-fou. Passages d'Ad gentes : art. 22 (lignes 929-939, extrait 14), art. 29 (lignes 1166-1169, extrait 15), art. 11 (lignes 419-423, extrait 7).
