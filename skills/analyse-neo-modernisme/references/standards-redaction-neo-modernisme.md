# Standards de rédaction néo-modernisme

## Structure de fiche

1. **Identification**
   - titre, auteur, date, genre, source ;
   - langue de référence, langue effectivement lue ;
   - texte lu en intégralité : oui/non, périmètre, notes, annexes et préambules inclus ou exclus ;
   - statut : fiche définitive ou exploratoire ;
   - remarque de genre appliquée à charge et à décharge ;
   - formule anti-biais obligatoire, verbatim : « Analyse reconstruite depuis les sources primaires, la langue de référence et la matrice ou le référentiel local applicable ; les connaissances générales du modèle ne sont pas utilisées comme preuve. » ;
   - si la langue de référence n'a pas été vérifiée, formule obligatoire, verbatim, les trois segments compris : « Analyse sur traduction ; langue de référence non vérifiée ; les notes dépendant d'un mot décisif restent provisoires. »

2. **Corpus normatif appliqué**
   - sources antérieures au 11 octobre 1962 mobilisées ;
   - sources exclues parce que postérieures ;
   - état des textes locaux et langues vérifiées.

3. **Liste d'examen**
   - passages candidats à charge ;
   - passages candidats à décharge ;
   - critères engagés.
   - résultat des contrôles lexicaux chiffrés quand un silence ou une substitution de vocabulaire est allégué.

4. **Tableau de cotation**
   - quatorze critères N1-N14 selon `../../../neo-modernisme/03-matrice/matrice-evaluation-neo-modernisme.md` ;
   - note 0-3, coefficient, points ;
   - citation courte ;
   - source normative ;
   - justification condensée.
   - ligne de calcul : score brut sur 108, puis score normalisé sur 90 selon la formule `score brut × 90 / 108`.
   - les 0 se justifient positivement quand le texte affirme le contraire ; `sujet absent` est réservé aux matières réellement étrangères au document.

5. **Drapeaux rouges**
   - les quatre drapeaux de la matrice, à fonction contraignante ;
   - décision motivée pour chacun ;
   - si un drapeau est déclenché, indiquer la classification minimale imposée, quel que soit le score.

6. **Jugement motivé**
   - instruction complète des notes >= 1 ;
   - points examinés mais cotés 0 ;
   - sources normatives par rang ;
   - décharges complètes et loyales ;
   - distinction explicite selon la taxonomie canonique à cinq catégories — `constat textuel`, `ce que le texte n'affirme pas`, `inférence`, `réception possible`, `jugement de cotation` — quand une note dépend d'une interprétation ; la `lecture catholique possible` et la `lecture suspecte` demeurent des rubriques de la fiche, hors taxonomie ;
   - conclusion nuancée.

7. **Tensions signalées, non tranchées**
   - questions hors référentiel néo-modernisme ;
   - comparaisons avec Vatican II seulement comme fait de texte si le texte analysé l'invoque, jamais comme norme ;
   - points relevant du libéralisme ou d'une autre matrice.

8. **Glossaire minimal**
   - obligatoire si plus de trois termes techniques sont employés.

9. **Réserves et limites**
   - langue non vérifiée ;
   - corpus incomplet ;
   - analyse codeur unique ;
   - absence de fiabilité inter-codeurs ;
   - score plancher et borne sévère chiffrés, avec stabilité ou instabilité de classification ;
   - aucune conclusion sur les intentions, la culpabilité, la sainteté ou la validité canonique.

10. **Notes de bas de page**
   - source précise, paragraphe ou section, chemin local ou URL officielle ;
   - statut de traduction ;
   - édition ou Acta Apostolicae Sedis si disponible.

## Extraits

Règle hybride unique :

- fichier `textes-sources/extraits-<slug>.md` **obligatoire** pour toute fiche individuelle de texte magistériel, conciliaire ou doctrinal ;
- fichier **conditionnel** (texte long ou disputé) pour les fiches de corpus de masse : homélies, catéchèses, articles de presse ou de blog ;
- dans tous les cas, toute note >= 1 cite son passage dans la fiche.

Chaque extrait contient :
- numéro de paragraphe ou section ;
- paragraphe intégral ;
- langue de référence si disponible ;
- traduction française de travail si nécessaire ;
- indication du critère concerné.

Avant livraison, quand le fichier d'extraits existe, vérifier par `rg` que chaque citation de la fiche se retrouve dans ce fichier.

## Style

Appliquer `../../references/style-academique-saint-pie-x.md`.

Règles pratiques :
- prose sobre, fluide, académique ;
- titres de documents développés au premier emploi ;
- sigles limités aux tableaux ;
- termes techniques expliqués ;
- citations latines immédiatement traduites ;
- pas de polémique ;
- pas de jugement psychologique sur les auteurs.

## Checklist finale

1. Le périmètre normatif exclut Vatican II et tout document du 11 octobre 1962 ou postérieur.
2. La lecture intégrale en deux passes est déclarée ; sinon la fiche est exploratoire.
3. Chaque note >= 1 a citation, contexte et justification.
4. Chaque ambiguïté a deux lectures rédigées.
5. Chaque note 2 démontre le présupposé nécessaire ; chaque note 3 cite une affirmation explicite.
6. Les décharges sont aussi précises que les charges.
7. Les mots décisifs ont été vérifiés dans la langue de référence ; à défaut, les notes concernées sont provisoires.
8. Les contrôles lexicaux chiffrés figurent dans la fiche quand ils sont invoqués.
9. Le score brut sur 108 est recalculé manuellement ; le score normalisé sur 90 est obligatoire et calculé par `score brut × 90 / 108`.
10. Les drapeaux rouges sont traités avec leur fonction contraignante : toute classification minimale imposée est appliquée.
11. Les textes latins sont traduits.
12. Les notes instables donnent une fourchette minimale/maximale et la condition d'arbitrage.
13. Le non-double comptage avec N14 est vérifié.
14. Les limites disent ce que le score ne mesure pas.
15. Les notes de bas de page permettent de contrôler les sources.
16. La règle hybride des extraits est appliquée ; les extraits cités existent en contexte et ont été contrôlés par `rg`.
17. La fiche ne s'appuie pas sur la réception connue du texte ni sur la mémoire du modèle.
