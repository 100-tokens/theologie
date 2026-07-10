# Réanalyse version 3 du corpus Vatican II selon la matrice du libéralisme

Date : 2026-07-10.
Corpus analysé : les seize textes promulgués du concile Vatican II (quatre constitutions, neuf décrets, trois déclarations), lus intégralement dans le latin promulgué local.
Statut : analyse de corpus par codeur unique ; fiabilité inter-codeurs non mesurée.[^statut]

> Analyse reconstruite depuis les sources primaires, la langue de référence et la matrice ou le référentiel local applicable ; les connaissances générales du modèle ne sont pas utilisées comme preuve.

## 1. Identification et périmètre

**Question de recherche.** Le corpus des seize textes promulgués de Vatican II affirme-t-il, présuppose-t-il ou rend-il ambiguës des thèses libérales condamnées par le magistère préconciliaire ? Pour ce corpus postérieur au 11 octobre 1962, la continuité avec *Quanta cura*, le *Syllabus errorum*, *Immortale Dei*, *Libertas praestantissimum* et les textes connexes est-elle démontrée, seulement possible, ou non démontrée ?

**Périmètre et principe d'unité.** Le corpus est un recensement intégral et clos : les seize documents promulgués du deuxième concile du Vatican (1963-1965), qui forment une unité institutionnelle (même concile, même autorité de promulgation). Langue de référence : le latin promulgué, présent localement pour les seize textes (transcriptions des pages officielles vatican.va, notes officielles, annexes et formules de promulgation comprises) ; les traductions françaises locales n'ont servi que d'aide de lecture.[^corpusv2]

**Corpus normatif.** Clos au 11 octobre 1962 (ouverture du concile), de *Mirari vos* (1832) à *Ci riesce* (1953) incluse ; *Pacem in terris* (11 avril 1963) est hors norme, et *Dignitatis humanae* elle-même ne norme rien : ces textes ne peuvent être que des faits de texte ou des objets d'analyse.[^adr] **Cette version 3 est la première cotation du corpus effectuée avec les sources normatives P0 et P1 présentes sur disque dans leur langue de référence** (18 textes P0 et 9 textes P1, latin, français original ou italien selon le document) : toute invocation normative des seize fiches a été vérifiée dans le fichier local, avec citation et chemin.[^manifest]

**Régime herméneutique.** Corpus intégralement postérieur au 11 octobre 1962 : la double colonne est obligatoire au niveau des fiches comme au niveau du corpus — colonne A, norme préconciliaire stricte, sans présomption d'harmonisation ; colonne B, continuité justifiée par verrous textuels seulement.[^methode]

**Statut méthodologique.** Recensement intégral (aucun échantillonnage) ; codeur unique ; fiabilité inter-codeurs non calculée ; cycle version 3 sous protocole uniformisé (décisions d'architecture ADR-0001 à ADR-0004) : neutralité probatoire stricte (aucune recherche web, aucune donnée de réception), contrôles lexicaux chiffrés obligatoires pour tout silence coté, taxonomie de traçabilité à cinq items, fourchettes par critère, et règle anti-ancrage — chaque fiche v3 a été reconstruite sans lecture de la fiche antérieure du même document ; la comparaison inter-versions est réservée au présent niveau corpus (section 9).[^adr]

**Données primaires.** Les seize fiches individuelles version 3 : `liberalisme/04-analyses/vatican2/fiches-v3/fiche-01` à `fiche-16`, avec leurs fichiers d'extraits (`fiches-v3/extraits/`). Toute l'arithmétique ci-dessous a été recalculée depuis ces fiches, non reprise de leurs résumés.

Formule anti-biais obligatoire, verbatim :

> Analyse reconstruite depuis les sources primaires, la langue de référence et la matrice ou le référentiel local applicable ; les connaissances générales du modèle ne sont pas utilisées comme preuve.

## 2. Résultat mécanique des seize fiches (agrégation)

La méthode corpus impose trois mesures : score cumulé brut, score moyen avec distribution, puis score corpus doctrinal (section 3). Le score brut et le score moyen ne se comparent jamais aux classes 0-9, 10-24, 25-44, 45-90, dont le dénominateur est 90.[^methode]

| Fiche | Texte | Score A | Fourchette A | Score B | Fourchette B | Statut de continuité de la fiche |
|---|---|---:|---:|---:|---:|---|
| 01 | *Sacrosanctum Concilium* | 0 | 0-2 | 0 | 0 | Continuité démontrée |
| 02 | *Lumen gentium* | 3 | 0-3 | 0 | 0 | Continuité démontrée |
| 03 | *Dei verbum* | 0 | 0 | 0 | 0 | Continuité démontrée |
| 04 | *Gaudium et spes* | 13 | 8-21 | 8 | 0-10 | Tension non résolue |
| 05 | *Dignitatis humanae* | 14 | 11-22 | 8 | 3-11 | Tension non résolue |
| 06 | *Nostra aetate* | 6 | 0-8 | 0 | 0-8 | Continuité démontrée |
| 07 | *Gravissimum educationis* | 6 | 3-16 | 3 | 0-6 | Tension non résolue (portée limitée à L4) |
| 08 | *Inter mirifica* | 6 | 0-6 | 0 | 0-6 | Continuité démontrée |
| 09 | *Orientalium Ecclesiarum* | 3 | 0-3 | 0 | 0 | Continuité démontrée |
| 10 | *Unitatis redintegratio* | 5 | 0-5 | 2 | 0-5 | Tension non résolue |
| 11 | *Christus Dominus* | 0 | 0-4 | 0 | 0 | Continuité démontrée |
| 12 | *Perfectae caritatis* | 0 | 0-2 | 0 | 0 | Continuité démontrée |
| 13 | *Optatam totius* | 0 | 0-5 | 0 | 0 | Continuité démontrée |
| 14 | *Apostolicam actuositatem* | 2 | 0-5 | 0 | 0-2 | Continuité démontrée |
| 15 | *Ad gentes* | 5 | 0-8 | 0 | 0-3 | Continuité démontrée |
| 16 | *Presbyterorum ordinis* | 5 | 0-5 | 0 | 0-5 | Continuité démontrée |

Calcul du score cumulé brut, colonne A :

```text
0 + 3 + 0 + 13 + 14 + 6 + 6 + 6 + 3 + 5 + 0 + 0 + 0 + 2 + 5 + 5 = 68
```

Calcul du score cumulé brut, colonne B :

```text
0 + 0 + 0 + 8 + 8 + 0 + 3 + 0 + 0 + 2 + 0 + 0 + 0 + 0 + 0 + 0 = 21
```

**Score cumulé brut : A = 68, B = 21, sur 16 × 90 = 1440 points possibles.** Ce total mesure l'exposition cumulée du lecteur aux marqueurs ; les classes de la matrice ne lui sont pas applicables. Les fourchettes cumulées brutes (somme des bornes des fiches) vont de 22 à 115 en colonne A et de 3 à 56 en colonne B.

**Score moyen : A = 68 / 16 = 4,25 / 90 par texte ; B = 21 / 16 ≈ 1,31 / 90 par texte.**

Distribution :

| Mesure | Colonne A | Colonne B |
|---|---|---|
| Textes à 0 | 5 sur 16 (31,25 %) : fiches 01, 03, 11, 12, 13 | 12 sur 16 (75 %) |
| Textes en classe 0-9 | 14 sur 16 | 16 sur 16 |
| Textes franchissant 10 | 2 sur 16 (12,5 %) : *Dignitatis humanae* (14), *Gaudium et spes* (13) | 0 |
| Textes franchissant 25 ou 45 | 0 | 0 |
| Maximum individuel | 14 (*Dignitatis humanae*) | 8 (*Gaudium et spes* et *Dignitatis humanae*, à égalité) |
| Textes non nuls | 11 | 4 (*Gaudium et spes* 8, *Dignitatis humanae* 8, *Gravissimum educationis* 3, *Unitatis redintegratio* 2) |

Les deux seuls textes dépassant la classe basse en colonne A sont *Dignitatis humanae* et *Gaudium et spes* : la charge apparente du corpus est concentrée sur ces deux textes. Le passage en colonne B ramène les seize textes sous 10 et douze textes à 0 ; les quatre scores B non nuls proviennent tous de tensions non résolues (et non de thèses établies). Le score moyen bas ne dispense pas du score corpus doctrinal, seul contrôle de l'hypothèse d'un programme fragmenté entre plusieurs textes.

## 3. Grille corpus L1-L12 en double colonne (macro-texte)

Le corpus est traité comme macro-texte : pour chaque critère, la note corpus est la note maximale doctrinalement défendable à partir de l'ensemble du corpus, sans double comptage d'un même passage, selon l'échelle corpus (0 : absent ou contredit par les textes porteurs ; 1 : ambiguïté récurrente ou localement centrale ; 2 : présupposé nécessaire d'un ensemble cohérent de textes ; 3 : affirmation explicite dans un texte central ou plusieurs textes convergents). La répétition d'une même ambiguïté de niveau 1 n'élève jamais la note au-delà du niveau doctrinal réellement atteint.[^methode]

| Critère | A | Fourch. A | B | Fourch. B | R | T | D | K | Coef. | Pts A | Pts B | Textes porteurs et justification |
|---|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|---|
| L1. Autonomie de la conscience ou de la raison | 1 | 0-1 | 0 | 0 | R2 | T3 | D3 | K3 | 3 | 3 | 0 | Ambiguïté localement centrale portée par deux textes centraux : *Gaudium et spes* 16-17, 41, 55 (lexique de l'autonomie ×14, « novum humanismum ») et *Dignitatis humanae* 3 (« iuxta suam conscientiam », fiches 04 et 05). B : verrous structurels cités — la conscience découvre une loi « qu'elle ne se donne pas » (GS 16), la loi divine « éternelle, objective et universelle » est norme suprême (DH 3), soumission au magistère (LG 25), obéissance de la foi (DV 5). |
| L2. Positivisme moral ou juridique | 0 | 0 | 0 | 0 | R0 | T0 | D3 | K3 | 3 | 0 | 0 | Contredit par les textes porteurs : le bien commun est « réglé en premier lieu par la loi éternelle » (GS 78), l'autorité appartient « à l'ordre prédéfini par Dieu » (GS 74), primauté absolue de l'ordre moral objectif (IM 6), lois mesurées par les préceptes moraux (AA 14), « iuxta exigentias doctrinae » (PO 6). |
| L3. Indifférentisme religieux | 1 | 0-1 | 0 | 0-1 | R2 | T3 | D3 | K3 | 3 | 3 | 0 | Ambiguïté récurrente dans cinq textes, dont un central : « subsistit in », « Ecclesiis vel communitatibus ecclesiasticis », « nobiscum Deum adorant unicum » (LG 8, 15, 16, fiche 02) ; « vera et sancta », « radium Veritatis » (NA 2-3, fiche 06) ; communautés séparées « moyens de salut », « par cum pari », hiérarchie des vérités (UR 3, 9, 11, fiche 10) ; *communicatio in sacris* adoucie (OE 26-28, fiche 09) ; semences du Verbe (AG 3, 9, 11, 18, fiche 15). B : verrous explicites dans chaque texte porteur — « Haec est unica Christi Ecclesia », nécessité de l'Église (LG 8, 14) ; plénitude dans le seul Christ (NA 2) ; « per solam catholicam Christi Ecclesiam... omnis salutarium mediorum plenitudo » (UR 3) ; indifférentisme « interdit par la loi divine » (OE 26) ; nécessité de la conversion et exclusion nominale de l'indifférentisme (AG 7, 15) ; « unicam veram Religionem » (DH 1). |
| L4. Liberté de conscience/culte comme droit illimité de l'erreur | 2 | 2-3 | 1 | 1-2 | R2 | T3 | D2 | K2 | 3 | 6 | 3 | Le texte source de la matière, *Dignitatis humanae* 2, 4, 15, présuppose nécessairement un droit civil universel d'immunité en matière religieuse, s'étendant à l'exercice public des cultes faux dans les limites du seul ordre public juste (note 2 de la fiche 05) ; ensemble cohérent convergent au niveau 1 : GS 26 et 73, GE 6-7, IM 5 et 12, NA 5, PO 9 (fiches 04, 06, 07, 08, 16). Note 3 exclue : nulle part un droit *illimité* ou moralement fondé de l'erreur n'est affirmé ; l'objet est trois fois défini comme immunité de coercition (DH 1, 2, 4). B = 1 avec réserve : verrous présents (immunité comme objet formel, ordre public juste, ordre moral objectif, devoir envers la vérité, clause conservatoire de DH 1), verrou manquant : l'articulation explicite avec le refus préconciliaire de la qualité de « ius » (*Quanta cura*, *Syllabus* 77-79 : 0 occurrence dans le corpus). |
| L5. Neutralité religieuse de l'État érigée en norme | 1 | 1-2 | 1 | 0-1 | R2 | T3 | D2 | K2 | 3 | 3 | 3 | Silence qualifié récurrent, mesuré texte par texte, sur le devoir des sociétés envers la vraie religion, dans les lieux mêmes qui traitent de l'État : « veram religionem » 0 occurrence dans le chapitre politique de GS (fiche 04), 2 occurrences dans DH mais à l'article 1 seulement, sans développement institutionnel (fiche 05), 0 dans GE (fiche 07), 0 dans IM (fiche 08). Note 2 exclue : la neutralité de principe n'est le présupposé d'aucun dispositif — reconnaissance civile spéciale possible (DH 6), devoirs religieux positifs de l'État (IM 12 ; GE 1), « ordinem a Deo praefinitum » (GS 74). B : les verrous partiels empêchent la thèse condamnée mais le verrou central (devoir positif envers la vraie religion) n'est développé nulle part : la note B reprend la note A. |
| L6. Séparation Église-État comme principe | 1 | 0-1 | 0 | 0-1 | R1 | T3 | D3 | K3 | 2 | 2 | 0 | Ambiguïté localement centrale unique : « independentes et autonomae » (GS 76, fiche 04) ; « separatio » : 0 occurrence dans les seize textes (contrôles des fiches). B : verrous cités — « in proprio campo », « sanam cooperationem », jugement moral public de l'Église (GS 76) ; liberté de l'Église « principe fondamental » des rapports avec les pouvoirs publics (DH 13). |
| L7. Subordination de l'Église au pouvoir civil | 0 | 0 | 0 | 0 | R0 | T0 | D3 | K3 | 3 | 0 | 0 | Contredit par les textes porteurs : la liturgie dépend « uniquement » de l'autorité de l'Église (SC 22 § 1) ; liberté et indépendance du ministère épiscopal « a quacumque civili potestate », droit de nomination « per se exclusivum » — contraire littéral des propositions XIX-LI du *Syllabus* (CD 19-20, fiche 11) ; « libertas Ecclesiae » principe fondamental (DH 13) ; mission canonique sans instance civile (LG 24). |
| L8. Négation de l'Église société parfaite et publique | 0 | 0-1 | 0 | 0 | R1 | T1 | D3 | K3 | 2 | 0 | 0 | Un seul passage sensible, marginal : « nullam aliam auctoritatem sibi vindicat » (AG 12, coté 1 dans la fiche 15, fourchette 0-1) ; à l'échelle du corpus, le critère est contredit par les textes porteurs — société à organes hiérarchiques dont la communion « exige une forme juridique » (LG 8, 27 ; Nota explicativa praevia 2), « ius sacrum evangelizandi » (AG 7), droit natif sur les instruments (IM 3), droit inaliénable des œuvres (AA 8), culte public du Corps mystique (SC 7, 26). La note corpus 0 s'impose (« critère contredit par les textes porteurs ») ; borne 1 documentée si la formule d'AG 12 était tenue pour localement centrale. |
| L9. Souveraineté populaire absolutisée | 0 | 0 | 0 | 0 | R0 | T0 | D3 | K3 | 2 | 0 | 0 | Contredit : la détermination du régime est laissée aux citoyens mais l'autorité appartient à l'ordre prédéfini par Dieu (GS 74, conforme à *Diuturnum illud*, fiche 04) ; l'opinion publique doit être rectifiée selon le droit naturel et la doctrine catholique (IM 8, 14). |
| L10. Éducation sécularisée ou naturaliste | 0 | 0 | 0 | 0 | R0 | T0 | D3 | K3 | 2 | 0 | 0 | Contredit par le texte porteur de la matière : fin ultime, parents premiers éducateurs, droit scolaire de l'Église « proclamé à nouveau », exclusion du monopole scolaire, ancrage officiel dans *Divini illius magistri* (GE 1, 3, 6, 8, fiche 07) ; GS 52, 61, 87 ; DH 5 ; AA 11, 30 ; formation sous autorité ecclésiastique (SC, OT, PO). |
| L11. Sécularisation du mariage et de la famille | 0 | 0 | 0 | 0 | R0 | T0 | D3 | K3 | 2 | 0 | 0 | Contredit : Dieu auteur du mariage, lien indissoluble, « divortii lue » compté parmi les défigurations, docilité au Magistère (GS 47-52, fiche 04) ; législation ecclésiale directe sur la forme canonique du mariage des baptisés (OE 18, fiche 09) ; sacrement (LG 11 ; SC 77-78). |
| L12. Conciliation doctrinale avec le libéralisme moderne | 1 | 1-2 | 1 | 0-1 | R2 | T3 | D2 | K2 | 2 | 2 | 2 | Marqueur propre récurrent : l'assomption des catégories et institutions modernes (droits de l'homme, GS 41 ; consécrations constitutionnelles saluées, DH 15 ; mouvement œcuménique nommé et adopté, UR 1, 4 ; « autonomia... uti par est », AA 1 ; « novas vias », PO 22) sans aucune articulation avec les condamnations antérieures : *Quanta cura*, *Syllabus*, « liberalism- », *Mortalium animos* — 0 occurrence dans les seize textes latins (contrôles chiffrés des fiches 04, 05, 08, 10, 14, 16 ; UR consacre 31 occurrences à « oecumen- » et 0 à la condamnation préconciliaire du mouvement). Notes 2 et 3 exclues : aucun texte ne déclare les condamnations dépassées ni ne fait de l'adaptation une norme doctrinale ; les adaptations cotées 0 (SC, PC, OT, CD, OE, AG) portent sur la discipline avec verrous immédiats. B = 1 : verrous partiels (filtre de vérité et de justice et « nova semper cum veteribus congruentia », DH 1 ; « sicut antehac reprobavit », GS 21 ; rejet du faux irénisme, UR 11 ; non-conformité au siècle, PO 3) ; verrou manquant : le rapport explicite aux condamnations antérieures. |

Calcul du score corpus doctrinal, colonne A :

```text
L1  : 1 × 3 = 3
L3  : 1 × 3 = 3
L4  : 2 × 3 = 6
L5  : 1 × 3 = 3
L6  : 1 × 2 = 2
L12 : 1 × 2 = 2
Autres critères (L2, L7, L8, L9, L10, L11) : 0
Score corpus A = 3 + 3 + 6 + 3 + 2 + 2 = 19 / 90
```

Calcul du score corpus doctrinal, colonne B :

```text
L4  : 1 × 3 = 3
L5  : 1 × 3 = 3
L12 : 1 × 2 = 2
Autres critères : 0
Score corpus B = 3 + 3 + 2 = 8 / 90
```

Calcul des fourchettes corpus, par somme pondérée des bornes par critère :

```text
Colonne A, borne basse : L4 2×3 + L5 1×3 + L12 1×2 = 11
Colonne A, borne haute : L1 1×3 + L3 1×3 + L4 3×3 + L5 2×3 + L6 1×2 + L8 1×2 + L12 2×2
                       = 3 + 3 + 9 + 6 + 2 + 2 + 4 = 29
Colonne B, borne basse : L4 1×3 = 3
Colonne B, borne haute : L4 2×3 + L5 1×3 + L12 1×2 = 11
```

**Score corpus A : 19 / 90 — classe « tendances libérales » (10-24).** La fourchette 11-29 déborde la classe aux deux extrémités : la borne basse 11 reste dans la même classe ; la borne haute 29 est une borne de lecture sévère, non un score — elle supposerait L4 = 3 (lecture divisible de *Quanta cura*, écartée par la fiche 05 parce que le critère exige un droit *illimité* sans subordination à la loi morale, subordinations que le texte affirme) et L5 = 2 (neutralité comme présupposé nécessaire, écartée par la clause de reconnaissance civile spéciale de DH 6).

**Score corpus B : 8 / 90 — classe « aucun indice libéral sérieux » (0-9), avec tensions résiduelles.** La borne haute de la fourchette (11) relèverait des « tendances libérales » : la classification B n'est pas stable sur toute la fourchette, ce qui est cohérent avec le statut de tension non résolue.

## 4. Test de continuité du corpus (verrous corpus obligatoires)

| Verrou corpus | Statut | Justification (textes, articles, fiches) | Silence résiduel |
|---|---|---|---|
| 1. Vérité : devoir personnel et social envers la vérité religieuse | Présent | Devoir de chercher la vérité, de l'embrasser et de la garder (DH 1-2) ; nécessité de l'Église avec clause négative « salvari non possent » (LG 14) ; « ad veritatem inquirendam » (GS 16) ; « nemo salvari possit, qui prius non crediderit » (PO 4) ; conversion de tous (AG 7 ; SC 9). | Aucun. |
| 2. Anti-indifférentiste : refus de l'équivalence des religions | Présent, fort | « Unica Christi Ecclesia » (LG 8) ; « unicam veram Religionem » (DH 1) ; plénitude de la vie religieuse dans le seul Christ (NA 2) ; « per solam catholicam Christi Ecclesiam » (UR 3) ; interdiction de droit divin de l'indifférentisme (OE 26) ; exclusion nominale (AG 15). | Aucun sur la thèse elle-même ; l'articulation avec *Mortalium animos* relève du verrou 7. |
| 3. Anti-droit-à-l'erreur : liberté comme immunité de coercition | Présent, partiel | Objet défini trois fois comme « immunitas a coercitione » (DH 1, 2, 4) ; limites par l'ordre public juste et l'ordre moral objectif (DH 2, 3, 4, 7) ; l'erreur « semper reiciendum » (GS 28) ; objet du droit d'information défini par le vrai (« semper vera », IM 5) et répression légale du mauvais usage (IM 12). | Le droit « persiste » chez qui ne satisfait pas au devoir de vérité (DH 2) sans qualification morale de l'exercice erroné ; le sens du droit des GS 73 et GE 7 n'est pas défini dans ces textes. |
| 4. Ordre moral : libertés limitées par la loi morale objective et le bien commun | Présent | Loi morale, « ordini morali obiectivo conformes », moralité publique, bien commun (DH 7) ; « semper intra fines ordinis moralis » (GS 74) ; bien commun « lege aeterna regatur » (GS 78) ; primauté absolue de l'ordre moral (IM 6) ; AA 14. | La règle de la liberté maximale (DH 7 fin) n'est pas hiérarchisée avec le devoir envers la vraie religion. |
| 5. Ecclésiologique : mission publique et droits propres de l'Église | Présent, fort | LG chapitre III et Nota explicativa praevia 2 ; « libertas Ecclesiae » principe fondamental (DH 13) ; liberté de prêcher et de juger moralement « etiam de rebus quae ordinem politicum respiciunt » (GS 76) ; SC 22 ; CD 19-20 ; AG 7 ; IM 3 ; AA 8. | Aucun. |
| 6. Politique : l'État non déclaré religieusement indifférent par principe | Partiel | Clause conservatoire : doctrine traditionnelle du « devoir moral de l'homme et des sociétés envers la vraie religion et l'unique Église du Christ » laissée « intacte » (DH 1) ; devoir de reconnaître et favoriser la vie religieuse (DH 3) ; reconnaissance civile spéciale possible (DH 6) ; « ordinem a Deo praefinitum » (GS 74) ; devoirs religieux positifs (IM 12 ; GE 1) ; rejet du laïcisme (LG 36). | Central pour L5 : le devoir positif envers la vraie religion comme telle n'est développé institutionnellement dans aucun texte (« veram religionem » : 0 occurrence en GS, GE, IM ; 2 en DH, art. 1 seulement). |
| 7. Réconciliation doctrinale : articulation explicite avec les condamnations antérieures | Manquant (faible) | Aucun des seize textes ne cite ni ne discute *Quanta cura*, le *Syllabus* ou *Mortalium animos* (0 occurrence, contrôles des fiches) ; faits de texte partiels : notes officielles renvoyant à *Libertas praestantissimum*, *Immortale Dei* et *Ci riesce* (DH, notes 2, 7, 35 ; GS, note 142), ancrage massif de GE dans *Divini illius magistri* (12 citations), notes préconciliaires d'OT ; revendication générale de congruence « nova semper cum veteribus » (DH 1). | Central pour L4, L5 et L12 : la compatibilité du « ius » nouveau avec le refus préconciliaire du « ius », et du dispositif œcuménique avec *Mortalium animos*, n'est pas démontrée par les textes. |

**Statut de continuité du corpus (un des quatre statuts) : TENSION NON RÉSOLUE.**

Détail par critère : continuité **démontrée** pour l'autonomie de la conscience (L1), le positivisme (L2), l'indifférentisme (L3), la séparation de principe (L6), la subordination de l'Église (L7), la société parfaite (L8), la souveraineté populaire (L9), l'éducation (L10) et le mariage (L11) — les verrous sont textuels, cités, et situés le plus souvent dans les passages sensibles eux-mêmes (K3). Tension **non résolue** pour la liberté religieuse comme droit civil (L4), la neutralité religieuse de l'État (L5) et le rapport au libéralisme moderne (L12) : une lecture continue est possible — objet formel d'immunité, limites morales, clause conservatoire — mais elle n'est pas articulée par les textes, le verrou du rapport explicite aux condamnations antérieures manquant à l'échelle du corpus entier ; sur le verrou du devoir de l'autorité civile envers la vraie religion, la continuité n'est pas démontrée (les notes B de L5 reprennent la note A, conformément à la règle anti-bypass). Aucune **contradiction établie** : aucun texte n'affirme une thèse condamnée sans distinction possible.

## 5. Drapeaux rouges du corpus (fonction contraignante)

Un drapeau déclenché impose une classification minimale quel que soit le score ; déclenchement à la note 3 sur le critère porteur ou par combinaison documentée.

| Drapeau | Condition | Résultat corpus |
|---|---|---|
| 1 | L3 = 3 dans un texte central ou à l'échelle du corpus (indifférentisme explicite) | **Non déclenché** : L3 corpus = 1 ; le contraire est affirmé dans les textes porteurs (LG 8 et 14 ; DH 1 ; UR 3 ; NA 2 ; OE 26 ; AG 7). |
| 2 | L4 = 3 et L5 ≥ 2 à l'échelle du corpus | **Non déclenché au score retenu** (L4 = 2, L5 = 1). Il ne se déclencherait qu'aux bornes hautes des fourchettes (L4 = 3, L5 = 2), lecture sévère écartée parce que *Dignitatis humanae* définit son objet comme immunité de coercition, fournit les limites textuelles (ordre public juste, ordre moral objectif, devoir envers la vérité) et prévoit la reconnaissance civile spéciale (DH 1, 2, 4, 6, 7 ; fiche 05). |
| 3 | L7 = 3 (subordination explicite de l'Église) | **Non déclenché** : L7 = 0 ; le contraire est affirmé (SC 22 § 1 ; CD 19-20 ; DH 13). |
| 4 | L5 = 3 ou L6 = 3 dans un texte doctrinal central | **Non déclenché** : L5 = 1, L6 = 1. La clause d'exception postconciliaire du drapeau (texte se plaçant explicitement dans le cadre de l'immunité de coercition avec verrous de continuité) n'a pas à être invoquée au score retenu ; elle serait au demeurant remplie, *Dignitatis humanae* étant le texte source de ce cadre (fiche 05). |
| 5 | L12 = 3 avec négation explicite de la valeur doctrinale de *Quanta cura*, du *Syllabus*, d'*Immortale Dei* ou de *Libertas* | **Non déclenché** : L12 = 1 ; aucune négation — le corpus garde le silence sur ces condamnations (0 occurrence, contrôles chiffrés), ce qui est un silence, non une négation. |

Aucun drapeau rouge n'est déclenché, ni au score principal ni — après examen documenté — dans les lectures retenues ; aucune classification minimale n'est imposée.

## 6. Cohérence systémique

**Cohérence A (lecture préconciliaire stricte) : moyenne.** Les six critères engagés (L1, L3, L4, L5, L6, L12) convergent sur un foyer unique — le régime de la religion dans la cité et le rapport aux catégories modernes — porté par deux textes centraux (*Dignitatis humanae*, *Gaudium et spes*) et entouré d'une périphérie d'ambiguïtés de niveau 1 (LG, NA, UR, OE, AG pour l'indifférentisme ; GE, IM, PO pour les libertés). Plusieurs critères convergent donc, mais sans former une méthode globale : neuf critères sur douze sont à 0, le plus souvent par affirmation du contraire, et les décharges sont structurelles (D2-D3 partout), ce qui interdit la qualification « forte » selon les conditions de la méthode (absence de décharges structurelles suffisantes non remplie).

**Cohérence B (après verrous de continuité) : faible.** Il ne subsiste que trois tensions résiduelles de niveau 1 (L4, L5, L12), toutes rattachées à un même manque — l'articulation explicite avec les condamnations antérieures — sans dépendance systémique interne : elles décrivent une lacune d'articulation, non un programme.

## 7. Décharges structurelles du corpus

1. Vérité objective et unicité de la voie de salut affirmées dans les textes porteurs de chaque matière (LG 8, 14 ; DH 1-2 ; NA 2 ; UR 3 ; AG 7 ; DV 2, 4 ; PO 4).
2. Refus du droit moral à l'erreur en substance : l'erreur est « toujours à rejeter » (GS 28), la liberté est immunité de coercition et non approbation (DH 1, 2, 4), le mauvais usage des libertés est livré à la répression légale (IM 12).
3. Droits publics et liberté de l'Église revendiqués partout où la matière l'engage (SC 22 ; LG chap. III ; CD 19-20 ; DH 13 ; GS 76 ; AG 7 ; IM 3 ; AA 8 ; PO 2).
4. Subordination du temporel à l'ordre moral divin : loi éternelle (GS 78), empire de Dieu sur toute activité (LG 36), ordre moral objectif (IM 6 ; DH 7).
5. Rejet exprès du laïcisme constructeur d'une société « sans aucun égard pour la religion » (LG 36, avec note officielle renvoyant à *Immortale Dei* et *Sapientiae christianae*).
6. Mariage et éducation intégralement conformes à la norme préconciliaire de leur matière (GS 47-52 ; GE, ancrée officiellement dans *Divini illius magistri* ; OE 18 ; LG 11).
7. Encadrement doctrinal du programme d'adaptation : distinction de l'immuable et du mutable (SC 21), « Ecclesia duce... in lumine fidei » (PC 2), saint Thomas maître et vérités éternelles (OT 16), non-conformité au siècle (PO 3 ; GS 37).

## 8. Textes porteurs principaux

- **Porteurs de la tension corpus** : *Dignitatis humanae* (L4 = 2, L5, L12 ; texte source du dispositif d'immunité) et *Gaudium et spes* (L1, L4, L5, L6, L12 ; chapitre politique ex professo). Ces deux textes concentrent à eux seuls 27 des 68 points bruts de la colonne A.
- **Porteurs de l'ambiguïté indifférentiste de niveau 1** : *Lumen gentium* (8, 15, 16), *Nostra aetate* (2-3), *Unitatis redintegratio* (3, 9, 11), *Orientalium Ecclesiarum* (26-28), *Ad gentes* (3, 9, 11, 15, 18).
- **Porteurs de décharges structurelles** : *Lumen gentium* (36), *Christus Dominus* (19-20), *Gravissimum educationis* (notes officielles), *Inter mirifica* (5-6, 12), *Sacrosanctum Concilium* (9, 22, 37).

## 9. Comparaison avec la version 2 (99E)

La comparaison inter-versions est effectuée ici, au niveau corpus, conformément à la règle anti-ancrage du cycle (aucune fiche v3 n'a lu la fiche v2 correspondante). Les valeurs de la version 2 sont celles que déclare le document `99E-REANALYSE-CORPUS-VATICAN-II-LIBERALISME-V2-CONCILES.md` (révision du 2026-07-10) ; elles servent de points de comparaison, **non de preuves** : aucune cotation v3 ne s'appuie sur elles.[^v2]

### 9.1 Deltas de scores

| Mesure | Version 2 (99E) | Version 3 (présente) | Delta |
|---|---:|---:|---|
| Score corpus doctrinal A | 19 / 90 | 19 / 90 | 0 (classe inchangée : tendances libérales) |
| Score corpus doctrinal B | 8 / 90 | 8 / 90 | 0 (classe inchangée : aucun indice sérieux, tensions résiduelles) |
| Fourchette corpus A | 8-30 | 11-29 | Resserrée et relevée en borne basse |
| Fourchette corpus B | 5-13 | 3-11 | Abaissée aux deux bornes |
| Score cumulé brut A | 73 / 1440 | 68 / 1440 | −5 |
| Score cumulé brut B | 13 / 1440 | 21 / 1440 | +8 |
| Score moyen A | 4,56 | 4,25 | −0,31 |
| Score moyen B | 0,81 | 1,31 | +0,50 |
| Textes à 0 en A | 3 / 16 | 5 / 16 | +2 (*Perfectae caritatis* et *Optatam totius* passent de 2 à 0) |
| Textes à 0 en B | 14 / 16 | 12 / 16 | −2 (*Gravissimum educationis* 0→3, *Unitatis redintegratio* 0→2) |
| Maximum individuel A | 19 (*Dignitatis humanae*) | 14 (*Dignitatis humanae*) | −5 |
| Maximum individuel B | 8 (*Dignitatis humanae*) | 8 (*Gaudium et spes* et *Dignitatis humanae*) | 0 |

Deltas par fiche (A puis B) : SC 0→0 / 0→0 ; LG 3→3 / 0→0 ; DV 0→0 / 0→0 ; GS 15→13 / 5→8 ; DH 19→14 / 8→8 ; NA 5→6 / 0→0 ; GE 5→6 / 0→3 ; IM 5→6 / 0→0 ; OE 3→3 / 0→0 ; UR 5→5 / 0→2 ; CD 0→0 / 0→0 ; PC 2→0 / 0→0 ; OT 2→0 / 0→0 ; AA 2→2 / 0→0 ; AG 5→5 / 0→0 ; PO 2→5 / 0→0.

### 9.2 Deltas de statuts et de drapeaux

- Statut de continuité corpus : version 2 « tension non résolue partielle » ; version 3 « tension non résolue », avec le même périmètre exact (démontrée sauf L4, L5, L12). Convergence de fond ; la version 3 précise en outre, sur le verrou du devoir de l'autorité civile envers la vraie religion, une continuité non démontrée localisée (chapitre politique de *Gaudium et spes*), absorbée dans le statut global.
- Drapeaux rouges : aucun déclenché dans les deux versions ; la version 3 documente en plus la condition exacte de déclenchement du drapeau 2 aux bornes hautes et la raison textuelle de son écartement.
- Grille corpus par critère : identique dans les deux versions (L1 = 1, L3 = 1, L4 = 2, L5 = 1, L6 = 1, L12 = 1 en A ; L4 = 1, L5 = 1, L12 = 1 en B ; le reste à 0), alors que les données de fiches sous-jacentes diffèrent — la cotation corpus est donc robuste au changement de protocole.

### 9.3 Causes identifiées des deltas

Les causes sont méthodologiques et documentées dans les fiches v3 elles-mêmes :

1. **Sources normatives locales et vérifiées.** La version 3 est la première où chaque invocation de *Quanta cura*, du *Syllabus*, de *Mirari vos*, d'*Immortale Dei*, de *Libertas praestantissimum*, de *Mortalium animos*, de *Divini illius magistri* ou de *Ci riesce* est vérifiée ligne à ligne dans le fichier local en langue de référence (18 P0 + 9 P1 sur disque). Les confrontations normatives sont désormais littérales (par exemple : proposition 80 citée à la ligne 391 du *Syllabus* local ; « nullo facto veram inter falsasque religiones discrimine » de *Quanta cura* ; *Ci riesce* en italien).
2. **Contrôles lexicaux chiffrés systématiques.** La règle « note 1 pour silence = contrôle lexical chiffré obligatoire » a séparé les silences qualifiés (cotés) des silences non qualifiés (hors sujet, non cotés). Effets observables : des notes 1 nouvelles là où le silence est mesuré sur un sujet engagé (NA 5→6 ; GE 5→6 ; IM 5→6 ; PO 2→5), et des notes ramenées à 0 là où le « soupçon » ne survivait pas au contrôle et aux garde-fous (PC 2→0 ; OT 2→0 ; CD stable à 0 avec bornes documentées).
3. **Protocole uniformisé de la note 2 et des fourchettes.** L'exigence du présupposé nécessaire prouvé et la déclaration systématique des bornes ont abaissé les scores A des deux textes porteurs (DH 19→14 ; GS 15→13) sans changer leur classe ni la note corpus L4 = 2, qui demeure établie par le dispositif de *Dignitatis humanae* 2.
4. **Règle anti-bypass durcie en colonne B.** Une tension non résolue n'autorise plus de baisse (ou une baisse d'un seul niveau avec réserve) : les scores B remontent là où le verrou manque (GS 5→8, la note L5 reprenant la note A ; GE 0→3 ; UR 0→2), d'où le cumul B 13→21 — sans changement du score corpus B (8/90), les mêmes trois critères demeurant en tension.
5. **Anti-ancrage.** Chaque fiche v3 a été reconstruite sans lecture de la fiche v2 : la convergence des résultats corpus (19/90 et 8/90 dans les deux versions) est ainsi une réplication indépendante au niveau macro, et non un report.

## 10. Conclusion

Ce que le score A établit : confronté à la norme préconciliaire stricte, vérifiée sur les sources locales en langue de référence, le corpus de Vatican II présente un noyau de tension étroit et concentré — le droit civil universel d'immunité religieuse de *Dignitatis humanae* (seul critère à 2), entouré d'ambiguïtés de niveau 1 sur la conscience, les éléments de vérité et de salut hors de l'Église, le devoir religieux de l'État, la formule d'autonomie de *Gaudium et spes* 76 et le rapport non articulé aux condamnations antérieures. Score corpus doctrinal A : **19/90, tendances libérales**. Le corpus ne professe textuellement ni l'indifférentisme, ni l'autonomie de la conscience contre Dieu, ni le positivisme juridique, ni la subordination de l'Église, ni la souveraineté populaire absolue, ni la sécularisation de l'école ou du mariage.

Ce que le score B démontre et ne démontre pas : les verrous de continuité sont réels, nombreux et le plus souvent internes aux passages sensibles ; ils démontrent la continuité sur neuf critères. Ils ne la démontrent pas sur trois : le passage du régime préconciliaire de tolérance au régime de droit n'est mis en rapport avec aucun des textes qui refusaient la qualité de « ius » ; le devoir positif des sociétés envers la vraie religion n'est conservé que par une clause conservatoire non développée ; le rapport aux condamnations antérieures demeure un silence corpus-wide mesuré (0 occurrence). Score corpus doctrinal B : **8/90, aucun indice libéral sérieux, avec tensions résiduelles**. Statut : **tension non résolue** — une lecture continue est possible mais le corpus ne l'articule pas suffisamment ; continuité non démontrée : faute de verrous suffisants sur le devoir de l'État envers la vraie religion, la colonne B y reprend la note A.

Formules obligatoires : analyse codeur unique — fiabilité inter-codeurs non mesurée. Un score bas ne vaut pas quitus doctrinal général : la matrice mesure uniquement le libéralisme doctrinal et politique selon la base normative retenue. Une récurrence de notes 1 ne suffit pas à prouver une thèse de niveau 2.

## 11. Tensions signalées non tranchées (niveau corpus)

1. **Le « ius » de *Dignitatis humanae* et le refus préconciliaire du « ius »** (*Quanta cura* ; *Syllabus* 77-79 ; *Libertas*, régime de tolérance) : même sujet apparent (exercice public des cultes dans la cité), objets formellement distingués par le texte (immunité de coercition contre droit moral de l'erreur), articulation non fournie. Instruction dédiée requise (protocole `developper-tension-theologique`).
2. **Le devoir public envers la vraie religion** (*Immortale Dei* § 3 ; *Quas primas*) et le régime d'égalité juridique sans discrimination religieuse (DH 6) : la clause de reconnaissance civile spéciale ménage un pont, sans dire comment les deux régimes se composent.
3. **Le dispositif œcuménique** (UR ; OE 24-28 ; AG 15) et *Mortalium animos* : participation recommandée là où elle était refusée, sans que l'identité ou la différence de l'objet (panchristianisme fédératif contre œcuménisme « sur les principes catholiques ») soit établie par les textes.
4. **Le programme d'adaptation** (SC 1 ; PC 2 ; CD 13 ; PO 22 ; GS 44) et la proposition 80 du *Syllabus* : chaque texte fournit ses encadrements disciplinaires ; l'articulation d'ensemble, transversale au corpus, n'est énoncée nulle part.
5. **« Subsistit in »** (LG 8) et l'identification de l'Église du Christ à l'Église catholique : question ecclésiologique excédant la matrice, cotée seulement comme ambiguïté de niveau 1 (L3) et verrouillée en B.

## 12. Glossaire minimal

- **Indifférentisme** : thèse condamnée selon laquelle les religions sont également vraies ou également salvifiques devant Dieu.
- **Droit à l'erreur** : prétendu droit moral ou civil illimité de professer et propager l'erreur religieuse ou morale ; distinct de la tolérance civile et de l'immunité de coercition.
- **Tolérance civile** : fait de ne pas réprimer un mal pour éviter un mal plus grand ou permettre un bien supérieur, sans l'approuver.
- **Immunité de coercition** : protection négative contre la contrainte injuste en matière religieuse ; elle ne confère aucun titre moral positif à l'acte protégé.
- **Approbation morale** : jugement positif porté sur une doctrine ou une pratique ; ni la tolérance ni l'immunité n'en tiennent lieu.
- **Silence qualifié** : absence, mesurée par contrôle lexical chiffré, d'un verrou attendu là où le sujet traité l'exigeait ; il fonde une note 1.
- **Verrou de continuité** : passage, clause ou note identifiable du texte analysé qui exclut positivement une thèse condamnée ; il se constate, il ne se présume pas.
- **Score corpus doctrinal** : cotation du corpus traité comme macro-texte — note maximale doctrinalement défendable par critère, pondérée, sur 90.
- **Indices R/T/D/K** : récurrence (R0-R3), centralité des textes porteurs (T0-T3), décharges (D0-D3), statut de continuité (K0-K3) ; ils documentent la robustesse sans ajouter de points.
- **Droit public chrétien** : doctrine préconciliaire des devoirs publics des sociétés envers Dieu et la vraie religion et des droits publics de l'Église.

## 13. Limites

- **Codeur unique** : les seize fiches et la présente synthèse sont l'œuvre d'un seul codeur ; aucune fiabilité inter-codeurs (alpha de Krippendorff) n'a été calculée ; les conclusions doivent être tenues pour rigoureuses mais non répliquées.
- **Corpus des textes** : recensement intégral et clos (les seize documents promulgués) ; aucun biais d'échantillonnage possible, mais les actes préparatoires, discours conciliaires et réponses des commissions ne sont pas dans le périmètre.
- **Langue** : latin promulgué lu intégralement pour les seize textes, sur transcriptions locales de vatican.va (les fichiers HTML archivés font foi en cas de doute de transcription ; quelques anomalies matérielles de transcription sont documentées dans les fiches 07 et 10) ; les traductions décisives sont des traductions de travail.
- **Contrôles lexicaux** : ils comptent des formes de surface sur les fichiers locaux, non des concepts ; un concept peut être présent sous d'autres mots ; l'absence d'un motif dans le corpus local ne prouve pas son absence dans tout le magistère.
- **Sources normatives** : corpus normatif local clos au 11 octobre 1962 ; une source citée par les notes officielles de *Gravissimum educationis* (allocution de Pie XII du 31 décembre 1956) n'est pas disponible localement et n'a pas été exploitée.
- **Ce que la matrice ne mesure pas** : le modernisme et le néo-modernisme (matrices distinctes ; plusieurs fiches signalent des matières à instruire sous ces référentiels, notamment DV 8 et UR 6), la validité canonique des textes, l'autorité magistérielle différenciée de leurs énoncés, la prudence pastorale, les intentions des Pères conciliaires, la réception postconciliaire, et la résolution de la question herméneutique d'ensemble entre *Dignitatis humanae* et le magistère antérieur — la matrice la localise (L4, L5, L12), elle ne la tranche pas.
- **Bornes de fourchettes** : les bornes hautes (A 29, B 11) sont des bornes de lecture sévère, non des scores ; leurs conditions sont indiquées critère par critère et leur lecture est écartée pour les raisons textuelles documentées.

## Notes

[^statut]: Fiches individuelles version 3 (données primaires de cette synthèse) : `liberalisme/04-analyses/vatican2/fiches-v3/fiche-01-sacrosanctum-concilium.md` à `fiche-16-presbyterorum-ordinis.md` ; extraits cités : `liberalisme/04-analyses/vatican2/fiches-v3/extraits/`. Corpus latin Vatican II : `sources/magistere/vatican2/langue-reference-latin/` ; langues et sources officielles : `sources/magistere/vatican2/LANGUES-REFERENCE-VATICAN2.md`.
[^corpusv2]: Chaque fiche v3 déclare la lecture intégrale du latin promulgué, notes officielles, annexes (appendice de *Sacrosanctum Concilium*, Notificationes et Nota explicativa praevia de *Lumen gentium*) et formules de promulgation comprises ; voir la section « Identification » de chaque fiche.
[^adr]: Borne du corpus normatif : décision ADR-0002 (`docs/adr/0002-vatican2-exclu-des-normes-corpus-clos-par-matiere.md`) ; protocole du cycle : ADR-0001 à ADR-0004 (`docs/adr/`) ; cadre : `AGENTS.md`, sections « Principe anti-biais », « Langues de reference », « Conciles », « Liberalisme » ; skill : `skills/analyse-liberalisme/SKILL.md` et ses références (`protocole-cotation-liberalisme.md`, `standards-redaction-liberalisme.md`).
[^manifest]: Manifest des sources normatives : `liberalisme/05-sources/00-MANIFEST-SOURCES-NORMATIVES-LIBERALISME.md` (18 textes P0 et 9 textes P1, statuts « Present » au 2026-07-10, corpus central `sources/magistere/preconciliaire/`, langues de référence latine, française et italienne selon le document). Exemples de vérifications ligne à ligne dans les fiches : *Syllabus errorum*, proposition 80, `sources/magistere/preconciliaire/langue-reference-latin/syllabus-errorum-1864-la.md`, ligne 391 (fiches 01, 04, 10, 12, 14, 16) ; *Quanta cura*, ligne 21 (fiches 02, 04, 05, 06, 16) ; *Mirari vos*, lignes 53-55 (fiches 01, 03, 05, 06, 09) ; *Mortalium animos*, lignes 29, 35, 43 (fiches 02, 06, 09, 10, 13, 15) ; *Immortale Dei*, lignes 23, 27, 29 (fiches 04, 05, 07, 08, 11, 14, 15) ; *Ci riesce*, `sources/magistere/preconciliaire/langue-reference-it/ci-riesce-1953-it.md`, lignes 53-57 (fiches 04, 05, 06, 07).
[^methode]: Méthode qui fait foi : `liberalisme/03-matrice/methode-cotation-corpus-liberalisme.md` (trois mesures obligatoires § 4 ; échelle corpus § 5 ; double colonne corpus et règle anti-bypass § 6 ; indices § 7 ; cohérence § 8 ; drapeaux § 10 ; format § 11). Matrice : `liberalisme/03-matrice/matrice-evaluation-liberalisme.md` (coefficients, classes, drapeaux, § 6 bis).
[^v2]: Document de comparaison : `liberalisme/04-analyses/vatican2/99E-REANALYSE-CORPUS-VATICAN-II-LIBERALISME-V2-CONCILES.md` (scores corpus 19/90 et 8/90 ; fourchettes 8-30 et 5-13 ; tableau mécanique des fiches v2 : A = 73, B = 13). Conformément à la règle anti-ancrage (ADR-0004), ces valeurs ne sont utilisées que comme points de comparaison au niveau corpus ; aucune cotation v3, individuelle ou corpus, ne s'en est servie comme source.
