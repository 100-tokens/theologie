---
name: analyse-modernisme
description: >-
  Analyse un texte ou un corpus (encyclique, exhortation, document conciliaire, homélie,
  livre, article, transcription vidéo, série magistérielle, archive institutionnelle,
  tout le magistère d'un auteur, corpus conciliaire ou synodal) selon la matrice d'évaluation du modernisme du dossier
  « theologie » : 14 critères pondérés fondés exclusivement sur le magistère 1864–1950
  (Syllabus, Dei Filius, Providentissimus, Lamentabili, Pascendi, serment antimoderniste,
  Divino Afflante Spiritu, Humani Generis), fiche type, double score plancher/borne,
  neutralité probatoire stricte, méthode corpus académique avec score cumulé, score moyen,
  score corpus doctrinal, récurrence, centralité, décharges et audit trail. Utiliser ce skill dès que l'utilisateur demande d'« analyser »,
  « coter », « évaluer », « passer à la matrice », « faire la fiche » d'un texte religieux ou
  théologique, qu'il mentionne le modernisme, la grille, le dossier, un score « /90 », ou
  qu'il fournit un texte magistériel ou théologique en demandant un jugement de conformité,
  ou qu'il demande une évaluation cumulative d'un corpus —
  même s'il ne prononce pas le mot « matrice ». L'analyse doit porter d'abord sur la
  langue de référence ; si une traduction est utilisée à défaut, ce statut doit être noté
  explicitement dans la fiche et dans les limites. Les livrables doivent être de niveau
  universitaire mais compréhensibles, dans un style académique strict et fluide :
  abréviations évitées dans la prose, termes techniques brièvement expliqués, citations
  latines toujours traduites en français à côté, clarté argumentative inspirée des textes
  de saint Pie X sans pastiche.
---

# Analyse d'un texte selon la matrice du modernisme

## Ce que fait ce skill

Il rejoue, sur un texte nouveau, la méthode appliquée aux 16 fiches des cycles 1 (Vatican II) et 2 (magistère post-conciliaire) du dossier `modernisme/` : lecture intégrale en deux passes, cotation des 14 critères avec citations, double score (plancher charitable / borne de sévérité), drapeaux rouges, jugement motivé, tensions signalées non tranchées. Pour un corpus, il ajoute une cotation académique de corpus : périmètre reproductible, score cumulé, score moyen, distribution, score corpus doctrinal sur 90, récurrence, centralité, décharges, cohérence systémique et audit trail. Le résultat doit être **indiscernable en profondeur des fiches existantes** — c'est le critère de réussite. L'étalon ne change jamais : le corpus normatif est clos à 1950.

Cinq fichiers de référence accompagnent ce skill et font partie de la méthode — les lire au moment indiqué, pas avant :
- `references/protocole-cotation.md` — le protocole en deux passes et les questions/marqueurs critère par critère ;
- `references/standards-redaction.md` — le niveau d'exigence section par section et la liste de contrôle finale.
- `../references/style-academique-saint-pie-x.md` — les règles de style lisible, académique, sans abréviations pénibles, à appliquer à toute fiche rédigée.
- Pour une demande corpus, lire aussi `modernisme/03-matrice/methode-cotation-corpus.md` avant de produire la synthèse.
- Pour toute analyse de Vatican II qui affirme ou teste une nouveauté, une rupture ou une absence de précédent conciliaire, lire aussi `../references/corpus-conciliaire-pre-vatican2.md`.

## Étape 0 — Localiser le référentiel et interroger l'utilisateur

1. Localiser la racine du dossier : chercher `**/modernisme/03-matrice/matrice-evaluation.md` (Glob). Si introuvable, demander à l'utilisateur de connecter le dossier « theologie » et s'arrêter là.
2. Identifier le mode :
   - **Mode texte isolé** : un document précis à coter.
   - **Mode corpus** : plusieurs textes, une série, un auteur, une institution, un concile, un corpus local déjà constitué, ou une demande cumulative.
3. Poser à l'utilisateur (AskUserQuestion), en une seule salve seulement si le périmètre ne peut pas être inféré :
   - **Texte à analyser** : URL (vatican.va de préférence pour les actes pontificaux), fichier local, ou texte collé ? Titre, auteur, date, genre si connus.
   - **Corpus à analyser** : périmètre, dates, genres, langues, source officielle, corpus complet ou échantillon.
   - **Emplacement de la fiche** : proposer par défaut `modernisme/04-analyses/ponctuelles/` (le créer au besoin) ; l'utilisateur peut désigner un autre sous-dossier. Ne jamais écrire dans `modernisme/04-analyses/vatican2/` ni `modernisme/04-analyses/magistere-post-vatican2/` sans demande expresse : ce sont des cycles clos.
4. Nommer les fichiers :
   - Texte isolé : `fiche-<slug-du-texte>.md`, extraits dans `<emplacement>/textes-sources/extraits-<slug>.md`.
   - Corpus : `99B-SCORE-CORPUS-DOCTRINAL-<CORPUS>.md`, avec liens vers fiches, extraits, manifest et sources.

## Étape 1 — Charger le référentiel (lecture intégrale obligatoire, dans cet ordre)

1. `modernisme/03-matrice/matrice-evaluation.md` — les 14 critères, l'échelle 0–3, les coefficients, les drapeaux rouges et **les règles d'interprétation § 5, qui priment tout le reste**.
2. `modernisme/03-matrice/fiche-analyse-modele.md` — la structure de la fiche.
3. `sources/magistere/preconciliaire/traduction-travail-fr/lamentabili-1907-texte-integral.md` — les 65 propositions (à citer par numéro).
4. `modernisme/01-magistere/03-serment-antimoderniste-1910.md`, `04-contexte-anterieur.md`, `01-pascendi-1907.md`, `05-posterite-confirmations.md`.
5. `modernisme/04-analyses/magistere-post-vatican2/00-METHODOLOGIE.md` — règles d'harmonisation inter-fiches.
6. **Calibrage (décisif pour la profondeur)** : lire intégralement les deux fiches exemplaires — `modernisme/04-analyses/vatican2/fiche-03-dei-verbum.md` et `modernisme/04-analyses/magistere-post-vatican2/fiche-07-amoris-laetitia.md`. La nouvelle fiche doit soutenir la comparaison avec elles en granularité, en loyauté (charges ET décharges) et en registre. Ne pas sauter cette étape : c'est elle qui fixe le niveau.
7. `references/protocole-cotation.md`, `references/standards-redaction.md` et `../references/style-academique-saint-pie-x.md`.
8. Pour une demande corpus : `modernisme/03-matrice/methode-cotation-corpus.md`.
9. Pour situer le résultat final : `modernisme/04-analyses/magistere-post-vatican2/99-SYNTHESE-CYCLES-1-2.md`.

## Étape 2 — Règles absolues (le cœur de la méthode)

1. **Neutralité probatoire stricte.** Aucune analyse, critique, commentaire ou donnée de réception du texte — d'où qu'ils viennent — n'est consulté ni utilisé, ni à charge ni à décharge. Pas de recherche web sur le texte coté : la recherche web sert uniquement à trouver ou vérifier des sources primaires (dates, langues, éditions), à commencer par le texte officiel lui-même et sa version de référence linguistique. La mémoire du modèle peut orienter le repérage d'un passage, mais toute preuve est un extrait vérifiable du texte local. La méthode vaut par la confrontation directe texte/corpus ; toute contamination par des jugements existants la ruine.
2. **Corpus normatif clos : 1864–1950.** La règle 5.4 de la matrice est suspendue sauf pour Divino Afflante Spiritu (1943) : **Vatican II et tout le magistère intermédiaire ne servent ni de norme à décharge ni de grief à charge** — quand le texte analysé les cite, l'enregistrer comme « fait de texte » (élément d'interprétation interne, sans valeur normative dans la cotation).
3. **Lecture intégrale en deux passes** (règle 5.1 + protocole) : passe 1 = lecture 100 % avec constitution de la liste d'examen (passages candidats par critère, à charge et à décharge) ; passe 2 = instruction de chaque candidat (contexte intégral, langue de référence, deux lectures, note). Le détail est dans `references/protocole-cotation.md` — s'y conformer. Si le téléchargement produit un gros fichier aux lignes très longues, le lire par petites fenêtres (offset/limit de 1 à 4 lignes) puis naviguer avec rg.
4. **La langue de référence tranche les mots décisifs.** Analyse d'abord sur latin promulgué, original vernaculaire ou édition typique ; traduction française officielle seulement comme lecture de travail. Pour tout passage où la cotation se joue sur un mot, vérifier par rg ciblé la langue de référence, citer cette version dans la fiche et indiquer laquelle a servi. Si la langue de référence n'est pas disponible ou n'a pas été consultée, l'identification, les lignes concernées et les limites doivent porter la formule complète : `Analyse sur traduction ; langue de référence non vérifiée ; les notes dépendant d'un mot décisif restent provisoires.` (la mention par note `note provisoire sur traduction` reste admise pour les notes individuelles concernées). Faire aussi les **contrôles lexicaux chiffrés** (occurrences comptées, termes cherchés, langue — voir protocole, C14) : ils sont obligatoires pour toute note qui dépend d'un silence.
5. **Règles § 5 de la matrice, sans exception** : interprétation charitable d'abord (un sens catholique naturel en contexte → 0 ou 1, jamais 2) ; la note 2 exige que le sens condamné soit le **présupposé nécessaire** du propos ; la note 1 exige la phrase ambiguë **et** les deux lectures rédigées ; rapporter ≠ soutenir (5.5) ; le genre pèse dans les deux sens (5.3). Les notes 0 sont normales et attendues — ne jamais forcer un critère pour « faire un score ».
6. **Savoir ce que la matrice ne mesure pas.** Elle mesure le modernisme, rien d'autre. Liberté religieuse (Quanta Cura, Sy 77–79), indifférentisme (Sy 15–18), questions morales-disciplinaires : pas de critère propre — elles n'entrent au score que si un des 14 critères est réellement engagé ; tout le reste va en « Tensions signalées, non tranchées », et la fiche dit explicitement qu'un score bas ne vaut pas quitus sur ces terrains.
7. **Niveau universitaire accessible.** La fiche doit être académique par la méthode : périmètre, sources, citations, degrés de preuve, décharges, limites. Elle doit rester compréhensible : définir brièvement les termes spécialisés à leur première occurrence ou en mini-glossaire.
8. **Latin toujours traduit.** Toute citation latine doit être immédiatement accompagnée d'une traduction française. Si la traduction est faite par l'analyste, écrire `traduction de travail`.
9. **Audit probatoire sans jugement préalable.** Même si le skill impose déjà la neutralité probatoire stricte, inscrire dans la fiche la formule obligatoire, verbatim et accentuée : « Analyse reconstruite depuis les sources primaires, la langue de référence et la matrice ou le référentiel local applicable ; les connaissances générales du modèle ne sont pas utilisées comme preuve. » Distinguer `constat textuel`, `ce que le texte n'affirme pas`, `inférence`, `réception possible` et `jugement de cotation` quand une note ou une borne dépend d'une interprétation.
10. **Nouveauté conciliaire : corpus pré-Vatican II requis.** Pour Vatican II, ne jamais écrire qu'un terme, une formule, une thèse ou une structure doctrinale est "nouvelle", "sans précédent conciliaire" ou "en rupture avec les conciles antérieurs" sans vérifier les conciles pré-Vatican II dans leur langue officielle ou dans une édition critique de référence. Si ce corpus n'est pas présent localement, produire un audit de sources et formuler seulement : `hypothèse de nouveauté à vérifier`. L'absence de précédent local ne suffit jamais à coter une erreur moderniste.
11. **Style académique lisible.** Rédiger dans une prose fluide, ferme et ordonnée, inspirée de la clarté argumentative de saint Pie X sans pastiche. Les abréviations et sigles ne doivent jamais rendre la lecture pénible : développer les titres de documents et les noms de critères dans la prose, réserver les codes courts aux tableaux et aux calculs.
12. **Notes de bas de page obligatoires.** Toute assertion importante doit pouvoir être contrôlée. Ajouter des notes de bas de page pour les citations, paraphrases doctrinales, références normatives, contrôles lexicaux, décisions de cotation sensibles et affirmations historiques. La note doit indiquer la source précise, le paragraphe ou la section quand ils existent, le chemin local ou l'URL officielle, et le statut de la traduction.

## Étape 3 — Cotation

Suivre `references/protocole-cotation.md` critère par critère (marqueurs, questions, garde-fous, précédents des cycles 1–2). Puis :

- **Score pondéré** = Σ (note × coefficient), recalculé à la main, détail affiché.
- **Drapeaux rouges** : les 3 vérifications, chacune motivée. Leur fonction est contraignante : un drapeau déclenché impose une classification minimale quel que soit le score ; le déclenchement se fait à note 3 sur le critère porteur, ou par une combinaison explicitement documentée. Le nombre de trois drapeaux est un choix voulu, propre à la matière du modernisme (les autres matrices en comptent un nombre différent). Traiter nommément toute proposition de Lamentabili que le sujet frôle, et relever celles que le texte contredit (à décharge).
- **Plancher charitable** = score retenu. **Borne de sévérité maximale** = le plus haut score défendable sous les règles (montées 0→1 réellement argumentables, jamais de note 2 hors présupposé nécessaire), chiffrée et motivée. Si la classe change dans l'intervalle, déclarer la **classification non stable** — c'est souvent le résultat le plus important.
- **Non-double comptage** : un passage peut engager plusieurs critères doctrinaux distincts ; un même fait lexical n'est jamais compté à la fois sous un critère doctrinal et sous C14.

## Étape 3B — Mode corpus académique

Utiliser cette étape dès que l'utilisateur demande un corpus, une série complète, un concile entier, tout le magistère d'un auteur, une archive institutionnelle ou une comparaison cumulative.

1. Lire `modernisme/03-matrice/methode-cotation-corpus.md`.
2. Déclarer le statut méthodologique :
   - corpus complet, corpus local disponible, ou échantillon ;
   - corpus ouvert ou clos ;
   - codeur unique ou multi-codeurs ;
   - fiabilité inter-codeurs calculée ou non.
3. Définir et documenter :
   - question de recherche ;
   - périmètre, dates, langues, genres, sources officielles ;
   - critères d'inclusion/exclusion ;
   - unités d'analyse ;
   - manifest, scripts, dates de récupération et limites.
4. Produire les trois mesures obligatoires :
   - score cumulé brut ;
   - score moyen avec distribution, outliers et proportions par seuil ;
   - score corpus doctrinal sur 90.
5. Pour le score corpus doctrinal, remplir les quatorze critères de la matrice, en conservant les codes courts seulement pour les tableaux et les calculs, avec :
   - note plancher corpus ;
   - borne sévère corpus ;
   - récurrence R0-R3 ;
   - centralité T0-T3 ;
   - décharge D0-D3 ;
   - textes porteurs ;
   - justification avec citations ou renvoi aux fiches/extraits.
6. Appliquer les drapeaux rouges de corpus.
7. Qualifier la cohérence systémique : faible, moyenne ou forte.
8. Ne jamais faire monter un critère de 1 à 2 par simple répétition. La note 2 exige que la thèse condamnée devienne le présupposé nécessaire du programme à l'échelle du corpus.
9. Si le corpus est trop grand pour une lecture intégrale dans le tour courant, produire d'abord une fiche de protocole et de collecte ; ne pas présenter de score global académique comme définitif avant stabilisation du corpus.

## Étape 4 — Produire deux fichiers

Rédiger selon `references/standards-redaction.md` (niveau d'exigence section par section — s'y référer pendant la rédaction, pas après) :

**A. La fiche** (`fiche-<slug>.md`) : 1. Identification — 2. Grille de cotation (14 lignes complètes, chacune avec citation et numéro de paragraphe ou d'article) — 3. Drapeaux rouges — 4. Classification avec stabilité — 5. Jugement motivé en quatre sous-sections (thèses avec deux lectures ; sources par rang d'autorité ; décharges complètes et loyales ; conclusion disant ce que le score ne mesure pas) — 6. Tensions signalées non tranchées (items numérotés, clos par « signalé, non tranché ») — 7. Glossaire minimal si nécessaire — 8. Réserves et limites (plancher/borne chiffrés) — notes de bas de page vérifiables pour les assertions importantes.

**B. Les extraits** (`textes-sources/extraits-<slug>.md`) : le paragraphe **intégral** de chaque passage cité, avec son numéro — c'est ce qui rend la fiche vérifiable. Règle hybride : le fichier d'extraits est obligatoire pour toute fiche individuelle de texte magistériel, conciliaire ou doctrinal ; il est conditionnel (texte long ou disputé) pour les fiches de corpus de masse (homélies, catéchèses, articles de presse ou de blog). Dans tous les cas, toute note ≥ 1 cite son passage dans la fiche. Supprimer les fichiers temporaires de téléchargement une fois les extraits constitués.

Pour un texte long, préférer l'**écriture incrémentale** de la fiche (squelette des 8 sections d'abord, sections remplies par Edit au fil de l'analyse) : aucun travail n'est perdu en cas d'interruption.

Pour un corpus, produire au minimum :

**A. La fiche corpus** (`99B-SCORE-CORPUS-DOCTRINAL-<CORPUS>.md`) : périmètre — statut méthodologique — scores brut, moyen et distribution — score corpus doctrinal selon les quatorze critères — drapeaux rouges — cohérence systémique — décharges — limites.

**B. Les preuves de corpus** : liens vers manifest, fiches individuelles, extraits, textes sources et scripts de collecte/cotation quand ils existent.

## Étape 5 — Vérifier, puis livrer

Dérouler la **liste de contrôle finale** de `references/standards-redaction.md` (15 points : arithmétique, citations contre extraits par rg, deux lectures partout, harmonisation, contrôles lexicaux, latin traduit, termes expliqués, sections 6 à 8 et borne motivée, conclusion sur ce que le score ne mesure pas, nettoyage, résumé, neutralité probatoire, notes instables, style, notes de bas de page). Ne présenter la fiche qu'après. Résumé de livraison : ligne des 14 notes, plancher, borne, stabilité, drapeaux rouges, 3 à 5 constats majeurs avec chemins de fichiers, plus la liste des fichiers créés ou modifiés.

## Conseils d'exécution

- **Textes longs (> 150 §)** : déléguer lecture + rédaction à un sous-agent porteur de TOUTES les règles ci-dessus (lui transmettre les chemins des références et des fiches exemplaires), puis vérifier soi-même citations et calculs.
- **Textes non magistériels** (article, homélie, vidéo…) : la section « réserves » change de nature (plus de « acte du magistère »), mais la matrice § 6 demeure : on juge des thèses objectivement présentes, ni les intentions ni la culpabilité formelle. Le genre (5.3) se calibre sur l'auteur : l'ambiguïté pèse plus chez un théologien de métier que dans une improvisation orale.
- **Texte collé sans référence** : l'enregistrer d'abord tel quel dans `textes-sources/`, coter ensuite ; noter dans l'identification que la version n'a pas pu être confrontée à un original.
- **Motif à surveiller** (constat récurrent des cycles 1–2) : la reprise d'une formule reçue **amputée de son verrou** (« in eodem sensu », inerrance « de toutes et chacune des parties », « semper et pro semper »), le correctif restant en note ou ailleurs — cotable 1 comme silence qualifié là où le sujet exigeait un verrou (avec contrôle lexical chiffré à l'appui), jamais davantage si le sens catholique reste disponible.
