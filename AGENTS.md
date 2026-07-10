# AGENTS.md - Instructions permanentes du projet `theologie`

## Nature du projet

Ce projet est un dossier academique d'analyse doctrinale catholique. Il ne sert pas a produire des opinions apologetiques, polemiques ou pastorales. Il sert a juger des textes selon des erreurs deja definies par l'Eglise catholique, au moyen de matrices locales explicites :

- `modernisme/03-matrice/matrice-evaluation.md`
- `liberalisme/03-matrice/matrice-evaluation-liberalisme.md`

La question a poser n'est jamais : "Ce texte me parait-il bon ou mauvais ?" La question est : "Quelles propositions textuelles, dans leur langue de reference, correspondent ou non aux criteres definis par la matrice applicable ?"

## Principe anti-biais

L'objectif est une neutralite probatoire maximale. Le zero biais absolu n'est pas verifiable ; il doit donc etre remplace par des procedures controlables.

Regles obligatoires :

1. Ne jamais utiliser la memoire du modele comme preuve.
2. Ne jamais transformer la formulation de la question utilisateur en conclusion.
3. Ne jamais supposer qu'un auteur, un concile, un pape, un mouvement ou une ecole est coupable ou innocent avant lecture.
4. Ne jamais utiliser une source secondaire, une polemique, une reputation historique ou une reception connue pour coter un texte.
5. Coter uniquement a partir du texte analyse, de sa langue de reference, des matrices locales et des sources normatives declarees.
6. Distinguer explicitement : constat textuel, inference, hypothese, reception possible, jugement de cotation.
7. Produire les arguments a charge et a decharge avec la meme precision.
8. Ne pas chercher un score. Les notes 0 sont normales et attendues si les criteres ne sont pas engages.
9. Toute note >= 1 doit etre justifiee par une citation, son contexte, la lecture catholique possible et la lecture suspecte si elle existe.
10. Une conclusion doit dire ce que la matrice mesure et ce qu'elle ne mesure pas.

Formulation obligatoire dans les analyses sensibles :

> Analyse reconstruite depuis les sources primaires, la langue de reference et la matrice locale ; les connaissances generales du modele ne sont pas utilisees comme preuve.

## Langues de reference

La langue de reference tranche les mots decisifs.

Pour tout texte magisteriel, conciliaire, pontifical, episcopal ou doctrinal :

1. Chercher d'abord la langue officielle, promulguee, typique ou originale.
2. Utiliser les traductions seulement comme aide de lecture, sauf si la langue de reference est indisponible.
3. Si une traduction est utilisee a defaut, l'indiquer dans l'identification, dans les notes concernees et dans les limites.
4. Toute citation latine doit etre traduite en francais a cote. Si la traduction est faite par l'analyste, ecrire `traduction de travail`.
5. Toute cote qui depend d'un terme technique doit verifier le terme dans la langue de reference ou rester provisoire.

Formule obligatoire si la langue de reference n'a pas ete verifiee :

> Analyse sur traduction ; langue de reference non verifiee ; les notes dependant d'un mot decisif restent provisoires.

## Conciles

Les analyses conciliaires exigent un niveau de preuve plus eleve que les analyses ordinaires.

Avant toute conclusion stable sur un concile :

1. Verifier que les textes du concile analyse sont presents localement dans leur langue officielle ou promulguee.
2. Verifier que les traductions utilisees sont reliees a cette langue de reference.
3. Verifier les notes, canons, decrets, constitutions, declarations, preambules et annexes.
4. Pour toute comparaison avec des conciles anterieurs, les textes des conciles anterieurs invoques doivent etre presents localement dans leur langue officielle ou dans une edition critique de reference.
5. Si les textes conciliaires anterieurs ne sont pas encore presents, ne pas produire une conclusion definitive : produire d'abord un audit de sources et marquer l'analyse comme exploratoire.

Priorite des sources pour les conciles :

1. Site du Saint-Siege, `vatican.va`, quand le texte est disponible.
2. Acta Apostolicae Sedis, actes conciliaires ou editions typiques.
3. Editions critiques reconnues : Mansi, Alberigo/Tanner, documents conciliaires critiques, ou autre edition academique identifiee.
4. Documenta Catholica Omnia seulement comme source de controle ou de secours, avec statut note.
5. Traductions modernes seulement comme aide de lecture, jamais comme source decisive si la langue officielle est disponible.

Pour Vatican II, utiliser en priorite les fichiers deja constitues :

- `modernisme/06-analyse-vatican2/textes-sources/LANGUES-REFERENCE-VATICAN2.md`
- `modernisme/06-analyse-vatican2/textes-sources/ANNOTATIONS-ET-CORRECTIFS-VATICAN2-SOURCES.md`
- `modernisme/06-analyse-vatican2/99D-REANALYSE-CORPUS-VATICAN-II-MODERNISME-V2-CONCILES.md`
- `liberalisme/04-analyses/vatican2/99E-REANALYSE-CORPUS-VATICAN-II-LIBERALISME-V2-CONCILES.md`
- `skills/references/corpus-conciliaire-pre-vatican2.md`

Regle speciale : aucune affirmation de nouveaute conciliaire ne doit etre definitive tant que le corpus des 20 conciles pre-Vatican II n'est pas present localement ou controle dans une edition critique de reference.

Corpus local disponible depuis le 2026-07-09 : `sources/conciles-oecumeniques/00-MANIFEST-CONCILES-LATIN.md`. Il couvre les conciles oecumeniques en latin depuis DCO et renvoie au corpus latin Vatican II officiel deja recupere depuis `vatican.va`. Pour les conciles grecs, traiter le latin comme version de controle sauf verification du grec original.

## Modernisme

Utiliser le skill ou le protocole local `analyse-modernisme` pour toute demande d'analyse, score, audit ou cotation touchant au modernisme.

Regles propres :

1. Le corpus normatif est clos a 1950, sauf usage deja prevu de `Divino Afflante Spiritu`.
2. Vatican II et le magistere postconciliaire ne servent ni de norme a decharge ni de grief a charge ; ils peuvent etre des faits de texte.
3. La matrice mesure le modernisme, pas le liberalisme, pas la validite canonique, pas la prudence pastorale, pas l'intention subjective.
4. Les fiches doivent conserver la double lecture plancher charitable / borne severe.
5. Une repetition d'ambiguites ne suffit pas a prouver une these condamnee de niveau 2.

## Liberalisme

Utiliser le skill ou le protocole local `analyse-liberalisme` pour toute demande d'analyse, score, audit ou cotation touchant au liberalisme, a la liberte religieuse, a l'indifferentisme, a la laicite, au droit public chretien, aux droits de l'homme, a l'Etat ou aux relations Eglise-Etat.

Regles propres :

1. Pour les textes post-Vatican II, la double colonne est obligatoire :
   - A : norme preconciliaire stricte ;
   - B : continuite justifiee par verrous textuels.
2. Ne jamais baisser une note B par simple presomption de continuite.
3. Ne jamais monter une note A par simple soupcon polemique.
4. Distinguer tolerance civile, immunite de coercition, approbation morale, droit a l'erreur et indifferentisme.
5. La matrice liberalisme ne mesure pas le modernisme.

## Methode de cotation

Pour chaque analyse :

1. Declarer le perimetre, la source, la langue, le genre et le statut du corpus.
2. Lire le texte entier ou declarer explicitement que l'analyse est exploratoire.
3. Constituer les passages candidats a charge et a decharge.
4. Appliquer les criteres un par un.
5. Citer les passages pertinents avec numero de paragraphe, section ou ligne locale.
6. Expliquer les termes techniques rares en langage accessible.
7. Recalculer les scores manuellement avant livraison.
8. Ajouter les limites : corpus incomplet, traduction, codeur unique, absence de fiabilite inter-codeurs, textes manquants.

Pour un corpus :

1. Ne jamais additionner les scores individuels comme conclusion doctrinale directe.
2. Produire score brut, score moyen/distribution et score corpus doctrinal.
3. Declarer si le corpus est complet, local disponible, ouvert ou echantillonne.
4. Declarer si l'analyse est codeur unique.
5. Conserver un audit trail : manifest, dates, sources, fichiers locaux, extraits, scripts.

## Points de tension

Utiliser le skill ou le protocole local `developper-tension-theologique` quand il faut approfondir une tension doctrinale apres cotation ou analyse.

Regles propres :

1. Une tension doit etre formulee comme un probleme precis : texte A semble affirmer X, source B affirme Y.
2. La position preconciliaire ou anterieure doit etre analysee par le magistere et les sources theologiques, pas seulement par une formule isolee.
3. Le magistere post-Vatican II doit etre examine comme tentative eventuelle de resolution, jamais comme resolution automatique.
4. La recherche academique doit etre tracee : bases consultees, requetes, langues, criteres d'inclusion, limites.
5. Une tension ne peut etre declaree resolue que si les verrous textuels repondent au meme sujet, au meme objet et aux memes limites.
6. Une tension ne peut etre declaree non resolue que si l'analyse montre precisement ce qui demeure sans reponse ou seulement presuppose.

## Recherche web et sources secondaires

La recherche web est autorisee pour :

- trouver une source primaire ;
- verifier une date, une version ou une langue ;
- etablir un etat actuel d'une position institutionnelle ;
- recuperer un texte officiel ;
- identifier les editions critiques utiles.

La recherche web n'est pas autorisee pour :

- importer une conclusion doctrinale toute faite ;
- remplacer la lecture du texte ;
- coter depuis des commentaires ;
- choisir une interpretation parce qu'elle est majoritaire, populaire ou polemique.

Les sources secondaires peuvent etre mentionnees dans une section separee de contexte, mais elles ne doivent pas determiner le score.

## Redaction

Les livrables doivent etre academiques mais comprehensibles.

Style attendu :

- phrases sobres ;
- prose fluide, ferme et ordonnee, inspiree de la clarte argumentative de saint Pie X sans pastiche ni archaisme artificiel ;
- termes techniques expliques brievement ;
- abreviations et sigles limites : developper les titres des documents au premier emploi et ne pas faire porter le raisonnement par un sigle seul ;
- citations latines traduites ;
- notes de bas de page pour les assertions importantes, avec source controlable : document, paragraphe ou section, chemin local ou URL officielle, edition et statut de traduction si utile ;
- distinctions nettes entre preuve, inference et jugement ;
- pas de jugement psychologique sur les personnes ;
- pas de conclusion canonique si la matrice ne la mesure pas ;
- pas de polemique.

## Fichiers et hygiene

1. Ne pas supprimer ou remplacer une analyse ancienne sauf demande explicite ou nouvelle version documentee.
2. Si une nouvelle version rend une ancienne analyse caduque, l'indiquer dans un index ou un manifest.
3. Conserver les sources locales quand elles fondent une analyse.
4. Ne pas republier integralement des livres sous droit ; citer sobrement et conserver les textes sources locaux pour verification interne.
5. Utiliser `rg` pour rechercher dans le depot.
6. Mettre a jour les index quand un fichier doctrinal, une matrice, une analyse majeure ou une source structurante est ajoutee.

## Sources de cadrage pour ce fichier

- OpenAI Codex, guide `AGENTS.md` : <https://developers.openai.com/codex/guides/agents-md>
- Format public `AGENTS.md` : <https://agents.md/>
- Saint-Siege, archive des conciles et textes conciliaires : <https://www.vatican.va/archive/index.htm>
- Vatican II, index officiel des documents : <https://www.vatican.va/archive/hist_councils/ii_vatican_council/index.htm>
