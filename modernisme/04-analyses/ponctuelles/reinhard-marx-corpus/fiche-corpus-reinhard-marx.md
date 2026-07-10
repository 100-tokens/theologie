# Fiche corpus - Cardinal Reinhard Marx

Date d'analyse : 2026-07-08  
Corpus : textes officiels disponibles sur le site de l'archeveche de Munich et Freising, section "Im Wortlaut" : homelies/predications, lettres pastorales, publications.  
Question : ce corpus presente-t-il des marqueurs modernistes selon la matrice 1864-1950 ?

## 1. Perimetre et collecte

Corpus local recupere :

- 297 notices locales, dont 270 textes exploitables de plus de 1 000 caracteres, soit environ 3 189 225 caracteres.
- Repartition : 47 `predigten`, 31 `hirtenworte`, 219 `veroeffentlichungen`.
- Dates locales : predications 2008-2025 ; lettres pastorales 2008-2025 ; publications 2008-2026 dans l'etat actuel de la collecte.
- Sources locales : `textes-sources/`, `sources-pdf/`, `index-pages/`.
- Manifests : `manifest-local.csv` et supplement `manifest-supplement.csv`.
- Script de collecte : `collect_marx_corpus.py`.

Statut : corpus officiel massif mais ouvert. Une reprise ciblee a complete les publications 2023-2026 depuis Munich/Freising. Les pages DBK/HTML externes a l'archeveche n'ont pas ete integrees systematiquement : le serveur DBK a renvoye 401 lors de la collecte automatisee. Les homelies audio/video sans transcription et les textes non publies en PDF/HTML recuperable ne sont pas inclus.

Analyse codeur unique : fiabilite inter-codeurs non mesuree. Les resultats sont donc rigoureux pour un premier audit, mais non definitifs au sens academique fort.

## 2. Resultat synthetique

Score corpus doctrinal, lecture charitable : 13 / 90.  
Classification : tendances modernistes.

Borne severe defensable : 19 / 90.  
Classification severe : tendances modernistes, haut de fourchette basse, sans basculer en orientation moderniste caracterisee.

Pas de drapeau rouge etabli :

- pas de C4 = 3 ;
- pas de proposition de *Lamentabili* affirmee explicitement en substance ;
- pas de combinaison C1/C2 >= 2 avec C4 >= 2.

Le noyau sensible est cumulatif et pastoral-ecclesiologique : adaptation des normes pastorales a la situation concrete, centralite de la conscience accompagnee, synodalite comme processus de decision, reforme des structures, sexualmoral, femmes dans la structure officielle, et lecture des signes des temps. Le corpus contient toutefois des decharges structurelles fortes : maintien explicite de la doctrine, de la dogmatique, de l'indissolubilite, de la difference sacramentelle du mariage, de la tradition, des sacrements et de la foi en Christ ressuscite.

## 3. Score corpus doctrinal

| Critere | Plancher | Severe | R | T | D | Justification |
|---|---:|---:|---|---|---|---|
| C1 Agnosticisme | 0 | 0 | R0 | T0 | D2 | Aucun motif trouve de negation de la connaissance rationnelle de Dieu. |
| C2 Immanence vitale | 1 | 1 | R2 | T2 | D2 | Le langage de la foi comme relation, chemin, experience et recherche est recurrent. Ambiguite limitee par la foi comme don, par l'Eglise et par les sacrements. |
| C3 Revelation continue | 0 | 1 | R1 | T1 | D2 | Le langage des "signes des temps" et de ce que "l'Esprit nous dit" peut etre lu faiblement comme discernement pastoral, non comme nouvelle source revelatrice. |
| C4 Evolution du dogme | 1 | 2 | R2 | T2 | D2 | Textes sur tradition vivante, doctrine non statique, adaptation des normes. Decharges explicites : "pas changer la dogmatique", "pas abolir la dogmatique". |
| C5 Inspiration/inerrance | 0 | 0 | R0 | T0 | D0 | Non detecte. |
| C6 Historicite evangelique | 0 | 0 | R0 | T0 | D1 | Non detecte ; les textes de predication presupposent l'histoire evangelique. |
| C7 Critique souveraine | 0 | 0 | R0 | T0 | D0 | Non detecte. |
| C8 Christologie | 0 | 0 | R0 | T0 | D2 | Le corpus confesse Jesus, le Ressuscite, la messe, le Royaume et la communion avec le Dieu vivant. |
| C9 Sacrements communautaires | 0 | 0 | R0 | T0 | D2 | Les sacrements sont positivement maintenus, notamment Eucharistie, penitence, mariage. |
| C10 Constitution mutable de l'Eglise | 2 | 2 | R3 | T3 | D1 | Le corpus synodal 2022-2025 pousse une reforme structurelle : participation du peuple de Dieu, ministere presbyteral, femmes dans la structure officielle, diaconat feminin, interrogation sur l'acces des femmes aux ministeres ordonnes, sexualmoral. Lecture charitable : reforme pastorale/organisationnelle avec refus du parlementarisme ecclesial ; lecture severe : glissement vers mutabilite structurelle sur des points lies au ministere. |
| C11 Insubordination au magistere | 1 | 1 | R2 | T2 | D2 | Le synodal et le local sont valorises, mais le pape, la tradition et le magistere sont invoques comme cadres. Pas d'insubordination explicite. |
| C12 Double verite | 0 | 0 | R0 | T0 | D0 | Non detecte. |
| C13 Mepris scolastique/tradition | 0 | 0 | R0 | T0 | D2 | Le corpus cite Thomas, Vatican II, la tradition, la doctrine sociale, Benoit XVI/Ratzinger. |
| C14 Adaptation/nouveaute | 1 | 1 | R3 | T3 | D1 | "Signes des temps", "nouvelle epoque", "mut zur Veraenderung", "synodale Kirche" structurent le corpus. Note limitee car souvent encadree comme evangelisation/pastorale. |

Calcul plancher : C2 3 + C4 3 + C10 4 + C11 2 + C14 1 = 13.  
Calcul severe : C2 3 + C3 3 + C4 6 + C10 4 + C11 2 + C14 1 = 19.

## 4. Textes porteurs principaux

### Foi, catechisme, experience

`0005-2012-predigten-12-12-2012-katechese-zu-ich-glaube-an-gott...`

Passage sensible : "il ne s'agit pas simplement de croire tout ce qui est dans le catechisme, mais d'une relation". Lecture severe : relativisation de l'assentiment doctrinal. Lecture charitable : pedagogie existentielle de la foi, aussitot encadree par le fait de ne pas arracher les dogmes difficiles, par la communaute de l'Eglise et par Jesus.

Decharge : le meme passage refuse d'arracher les dogmes difficiles comme les anges ou la naissance virginale, et conclut sur les mains de Jesus qui saisissent le croyant dans le doute.

`0011-2013-predigten-26-04-2013-ich-glaube-an-den-heiligen-geist...`

Decharge forte : communaute de l'Eglise, priere, sacrements, rencontre avec le Seigneur ressuscite dans la messe.

### Amoris laetitia, normes, conscience

`0213-2016-veroeffentlichungen-27-04-2016-beitrag-fuer-l-osservatore-romano-eine-ermutigung-zum-leben-und-zur-liebe.txt`

Passages sensibles : la dogmatique n'est pas changee mais "ramenee a son noyau" ; les enseignements et normes existants demandent une "adaptation" en pratique pastorale ; la regle peut ne pas saisir toute situation concrete ; respect de la conscience individuelle. Lecture charitable : application prudentielle classique dans la ligne de Thomas. Lecture severe : transfert fonctionnel de la norme objective vers le discernement pastoral individuel.

Decharge : Marx precise que le pasteur agit "au sens de la doctrine ecclesiale" et refuse explicitement le "laxisme".

`0202-2016-veroeffentlichungen-19-12-2016-interview-kna-es-gilt-in-der-pastoralen-begleitung-die-gewissensentscheidung-de.txt`

Passage sensible : pour les divorce-remaries, la conscience doit etre formee et respectee ; il peut s'agir "le cas echeant" de revenir a la communion et a la confession.

### Synodalite et reforme

`0073-2022-hirtenworte-fastenhirtenbrief-2022.txt`

Passage sensible : l'Eglise comme "organisation apprenante", qui accueille de nouvelles experiences, corrige ses erreurs, change et se remet en route a chaque epoque. Le Synodaler Weg et le processus synodal mondial sont presentes comme fructueux si le peuple de Dieu reprend la trace de Jesus.

Decharge : forte theologie eucharistique et sacramentelle ; l'Eglise comme signe, instrument et sacrement du Royaume ; centralite de l'Eucharistie.

`0075-2023-hirtenworte-hirtenwort-2023.txt`

Passages sensibles : la synodalite comme terme nouveau et encore ouvert ; "voir, discerner, decider" ; necessite de ne pas seulement repeter ce qui etait ; themes cites : participation du peuple de Dieu aux conseils et decisions, nouveau visage du ministere presbyteral, integration des femmes dans la structure officielle de l'Eglise, sexualmoral.

Lecture charitable : discernement ecclesial dans le cadre de Vatican II, de Francois et de la tradition. Lecture severe : programme de transformation structurelle sur des points touchant ministere et morale.

### Morale sexuelle, mariage, homosexualite

`0121-2011-veroeffentlichungen-28-07-2011-auch-homosexuelle-gehoeren-dazu...`

Decharge forte : la sexualite appartient a la relation matrimoniale fidele entre homme et femme ouverte aux enfants ; "nous ne pouvons pas changer cela simplement ainsi" ; une relation homosexuelle ne peut pas etre benie, meme si les personnes doivent etre accueillies et accompagnees.

`0192-2015-veroeffentlichungen-20-09-2015-die-synode-ist-eine-grosse-pastorale-chance...`

Passage sensible : "nous ne pouvons pas changer la doctrine de l'Eglise, mais cette doctrine n'est pas statique. La tradition est un processus vivant." C'est le passage le plus sensible pour C4. La decharge immediate est que le changement de doctrine est nie ; la question porte sur reconnaissance theologique et pastorale, signes des temps, reception de la realite des familles.

`0230-2017-veroeffentlichungen-14-07-2017-ehe-fuer-alle...`

Decharge : definition de l'Eglise sur le mariage comme communaute durable d'amour et de vie entre femme et homme, ouverte a la transmission de la vie. Passage sensible secondaire : distinction entre conviction morale chretienne et loi civile dans une societe seculiere.

`0280-2023-veroeffentlichungen-19-09-2023-interview-mit-dem-muenchner-merkur-zum-70-geburtstag-des-kardinals.txt`

Passages sensibles : la synode est presentee comme debut d'un mouvement a poursuivre ; la benediction de couples homosexuels est approuvee sous la formule "benediction pour les personnes qui s'aiment" ; la communion d'une personne sortie de l'Eglise est renvoyee a une decision de conscience. Cela renforce C10/C11 en lecture de corpus, mais sans negation explicite d'un dogme.

`0293-2025-veroeffentlichungen-18-07-2025-interview-mit-dem-muenchner-feuilleton.txt`

Passages sensibles : le Synodaler Weg comme processus de changements possibles ; partage de la puissance entre eveques et laics ; doute exprime sur le fait que la difference des sexes soit "voulue par Dieu" comme critere d'acces aux ministeres ; exclusion des hommes celibataires seulement presentee comme non plausible comme dernier mot. Passage sensible aussi sur la verite : elle n'est "pas simplement formulee en phrases", ne consiste pas a reciter le catechisme, et les pretentions absolues a la verite peuvent devenir violentes. Lecture charitable : critique d'un usage violent et reducteur de la verite ; lecture severe : affaiblissement propositionnel du dogme.

`0295-2025-veroeffentlichungen-12-07-2025-interview-mit-dem-muenchner-merkur.txt`

Decharge et sensibilite combinees : Marx refuse une assemblee ecclesiale comme parlement ou democratie, maintient la responsabilite particuliere des eveques, mais se dit pret a suivre une recommandation adoptee aux deux tiers par un organe synodal diocesan si aucune difficulte theologique ou pastorale grave n'apparait.

`0296-2025-veroeffentlichungen-17-05-2025-interview-mit-der-sueddeutschen-zeitung.txt`

Passages sensibles : Marx affirme etre initiateur du Synodaler Weg et y tenir ; le chemin reste necessaire ; il faut etablir le participatif sans faire de l'Eglise une democratie parlementaire ; il espere avancer sur le diaconat des femmes, "question centrale de l'avenir".

`0297-2025-veroeffentlichungen-10-04-2025-interview-mit-der-zeit.txt`

Passage sensible : une Eglise vraiment synodale supposerait des eveques synodaux et finalement un pape synodal ; critique du fait que, dans le systeme actuel, "le pape decide seul". Lecture charitable : appel a une meilleure consultation ; lecture severe : pression sur la forme d'exercice de la primaute.

### Tradition, reforme, signes des temps

`0003-2009-predigten-zum-sonntag-07-02-2009-tradition-und-aufbruch.txt`

Decharge structurelle : l'Evangile et le tresor de la foi ne sont pas relativises par les changements ; la tradition est un savoir-vivre ecclesial qui rend l'avenir possible.

`0113-2011-veroeffentlichungen-30-12-2011-von-vorsaetzen-reformen-und-der-krise...`

Decharge : reforme ne signifie pas ne plus prendre au serieux l'indissolubilite, le celibat sacerdotal ou les voeux religieux.

`0050-2008-hirtenworte-brief-zum-osterfest-2008-von-erzbischof-reinhard-marx.txt`

Passage sensible : individualisation et differenciation comme "signe des temps" non seulement negatif ; l'Eglise doit devenir de nouveau attirante dans le contexte de liberte moderne.

## 5. Decharges structurelles

Les decharges sont suffisamment fortes pour empecher une qualification de "systeme moderniste" :

- affirmation repetee que la doctrine n'est pas simplement changeable ;
- maintien de l'indissolubilite du mariage ;
- refus, dans le corpus 2011, de benir une relation homosexuelle comme telle ;
- defense de la doctrine de l'Eglise sur la sexualite dans le mariage homme-femme ouvert a la vie ;
- defense de la tradition comme non relativisee par le changement ;
- recours positif a Thomas d'Aquin, a la doctrine sociale, a Vatican II, a Ratzinger/Benoit XVI ;
- theologie sacramentelle explicite, specialement eucharistique.

## 6. Coherence systemique

Coherence moyenne.

Les criteres C4, C10, C11 et C14 convergent dans un style theologico-pastoral coherent : lire les signes des temps, reformer l'Eglise, valoriser la conscience accompagnee, developper la synodalite et adapter l'exercice pastoral des normes. Mais les fondements philosophiques du modernisme classique ne sont pas presents : pas d'agnosticisme doctrinal, pas d'immanence vitale comme principe explicite, pas de dissolution christologique ou scripturaire, pas de theorie des sacrements comme produits communautaires.

Le corpus est donc plus proche d'un programme de reforme pastorale et ecclesiale a zones d'ambiguite modernisante que d'un modernisme doctrinal systematique au sens strict de *Pascendi*.

## 7. Conclusion

Le score etabli : 13 / 90 en lecture charitable, 19 / 90 en lecture severe.

Ce que cela etablit : un faisceau cumulatif de tendances modernistes, surtout sur la methode pastorale, l'adaptation des normes, la synodalite et la reforme ecclesiale.

Ce que cela suggere seulement : une possible derive si les formules sur tradition vivante, signes des temps, conscience et decision synodale etaient interpretees comme normes doctrinales superieures a la doctrine recue. Cette interpretation severe est possible dans certains passages, mais elle n'est pas imposee par tout le corpus.

Ce que cela n'etablit pas : une accusation de modernisme formel contre Reinhard Marx, ni une orientation moderniste caracterisee au sens plein de la matrice. La matrice juge les textes, pas les intentions ni la culpabilite.

Textes a developper en fiches separees :

1. `0075-2023-hirtenworte-hirtenwort-2023.txt` sur la synodalite.
2. `0213-2016-veroeffentlichungen-27-04-2016-beitrag-fuer-l-osservatore-romano-eine-ermutigung-zum-leben-und-zur-liebe.txt` sur *Amoris laetitia*.
3. `0192-2015-veroeffentlichungen-20-09-2015-die-synode-ist-eine-grosse-pastorale-chance...` sur doctrine non statique/tradition vivante.
4. `0121-2011-veroeffentlichungen-28-07-2011-auch-homosexuelle-gehoeren-dazu...` sur homosexualite, accueil et limites doctrinales.
