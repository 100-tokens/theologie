# Score corpus doctrinal - Homelies de Benoit XVI

## 1. Identification et perimetre

Question de recherche : les homelies de Benoit XVI publiees sur le site officiel du Saint-Siege presentent-elles, comme corpus, des marqueurs modernistes selon la matrice 1864-1950 ?

Corpus analyse : **335 homelies** publiees dans les index officiels `vatican.va`, de **2005 a 2013**.

Perimetre :

- Auteur : Benoit XVI.
- Genre : homelies, celebrations liturgiques et quelques allocutions liturgiques classees par le Vatican dans la rubrique `Homelies`.
- Dates : 2005-2013, soit tout le pontificat disponible dans cette rubrique.
- Langue analysee : francais officiel `vatican.va` pour les 335 textes.
- Source officielle : `https://www.vatican.va/content/benedict-xvi/fr/homilies/[annee].index.html`.
- Recuperation : 8 juillet 2026.

Criteres d'inclusion : tous les documents listes par les index annuels officiels `Homelies 2005` a `Homelies 2013`.

Criteres d'exclusion : autres genres du meme pontificat non classes en homelies : audiences, discours, angelus, messages, encycliques, exhortations, lettres.

Principe d'unite : corpus homiletique pontifical clos, produit par le meme auteur dans l'exercice ordinaire de predication liturgique.

Sources et audit trail :

- Script de collecte : `tools/build_benedict_xvi_homilies_cycle.py`
- Manifest : `modernisme/08-analyses-ponctuelles/benoit-xvi-homelies/manifest.json`
- Index archives : `modernisme/08-analyses-ponctuelles/benoit-xvi-homelies/sources-html/index-*.html`
- HTML archives : `modernisme/08-analyses-ponctuelles/benoit-xvi-homelies/sources-html/`
- Textes integraux : `modernisme/08-analyses-ponctuelles/benoit-xvi-homelies/textes-sources/`
- Extraits de controle : `modernisme/08-analyses-ponctuelles/benoit-xvi-homelies/extraits/`
- Fiches courtes par homelie : `modernisme/08-analyses-ponctuelles/benoit-xvi-homelies/fiche-*.md`
- Synthese mecanique : `modernisme/08-analyses-ponctuelles/benoit-xvi-homelies/99-SYNTHESE-BENOIT-XVI-HOMELIES.md`
- Methode : `modernisme/03-matrice/methode-cotation-corpus.md`

## 2. Statut methodologique

| Champ | Statut |
|---|---|
| Type de corpus | Recensement integral local des homelies officielles `vatican.va` |
| Corpus ouvert/clos | Clos pour le pontificat de Benoit XVI |
| Unite d'analyse individuelle | Homelie entiere |
| Unite de preuve | Passage conserve dans le texte source local |
| Unite corpus | Les 335 homelies comme macro-texte homiletique |
| Codeurs | Analyse codeur unique |
| Fiabilite inter-codeurs | Non mesuree |
| Validite de contenu | Forte pour la matrice interne ; non validee par panel externe |
| Limite principale | Les fiches individuelles sont courtes et heuristiques ; la note corpus doctrinale est fondee sur controles lexicaux et lecture ciblee des lieux sensibles |

Statut academique : **analyse codeur unique, auditable, non encore validee par fiabilite inter-codeurs**.

## 3. Resultat mecanique

La premiere passe automatique a cote chaque homelie au plancher et en borne severe lexicale. Cette mesure sert d'alerte et de distribution, non de verdict doctrinal.

| Mesure | Resultat | Lecture |
|---|---:|---|
| Nombre de textes | 335 | Corpus homiletique complet selon les index officiels. |
| Score cumule brut plancher | 0/30150 | Aucune homelie ne recoit de point au plancher dans la passe courte. |
| Borne severe cumulee brute | 1989/30150 | Borne lexicale prudente, largement declenchee par des mots spirituels ou pastoraux. |
| Score moyen plancher | 0,00/90 | Densite plancher nulle. |
| Borne moyenne mecanique | 5,94/90 | Densite severe mecanique basse, mais non doctrinale. |
| Score corpus doctrinal | **0/90** | Aucun indice serieux d'orientation moderniste. |
| Borne corpus severe | **6/90** | Aucun indice serieux ; la classe reste stable. |

Repartition par annee :

| Annee | Nombre |
|---:|---:|
| 2005 | 18 |
| 2006 | 44 |
| 2007 | 38 |
| 2008 | 50 |
| 2009 | 50 |
| 2010 | 50 |
| 2011 | 38 |
| 2012 | 41 |
| 2013 | 6 |

Distribution de la borne mecanique :

| Borne individuelle | Nombre de textes |
|---:|---:|
| 1/90 | 4 |
| 3/90 | 7 |
| 4/90 | 129 |
| 5/90 | 1 |
| 6/90 | 41 |
| 7/90 | 96 |
| 8/90 | 2 |
| 9/90 | 45 |
| 10/90 | 8 |
| 12/90 | 2 |

Outliers mecaniques :

- Maximum borne : 12/90, dans deux homelies.
- Homelies franchissant 10/90 en borne mecanique : 10/335.
- Homelies franchissant 10/90 au plancher : 0/335.

Controle lexical global :

| Terme | Occurrences |
|---|---:|
| `experience` / `expérience` | 306 |
| `conscience` | 119 |
| `dialogue` | 141 |
| `nouveau` | 836 |
| `nouveaute` / `nouveauté` | 48 |
| `developpement` / `développement` | 62 |
| `tradition vivante` | 1 |
| `signes des temps` | 2 |
| `methode historico` | 0 |
| `exegese moderne` | 0 |
| `Peuple de Dieu` | 88 |
| `Eucharistie` | 399 |
| `resurrection` / `résurrection` | 285 |
| `Fils de Dieu` | 161 |
| `Incarnation` | 72 |
| `conversion substantielle` | 1 |
| `dogme` | 13 |
| `verite` / `vérité` | 668 |
| `Successeur de Pierre` | 45 |
| `Peres` / `Pères` | 110 |

Ces chiffres expliquent la borne mecanique : les mots potentiellement surveilles sont frequents, mais les mots a decharge le sont davantage et dans des lieux doctrinalement centraux.

## 4. Score corpus doctrinal

| Critere | Plancher corpus | Borne severe corpus | R | T | D | Textes porteurs | Justification |
|---|---:|---:|---|---|---|---|---|
| C1 Agnosticisme / phenomenisme | 0 | 0 | R0 | T0 | D3 | Homelie de Ratisbonne 2006 ; vigiles pascales | Le corpus affirme Dieu Createur, la Raison creatrice et la possibilite de connaitre Dieu. A Ratisbonne, Benoit XVI dit croire en Dieu "principe et fin de la vie humaine" et oppose la Raison creatrice a l'irrationalite. |
| C2 Immanence vitale / foi-sentiment | 0 | 1 | R3 | T1 | D3 | Nombreuses homelies spirituelles | Les mots experience, rencontre, coeur et conscience sont recurrents, mais ils designent l'experience de la grace, de la conversion, de l'Eucharistie ou de la rencontre avec le Christ objectif. Borne 1 seulement par prudence lexicale ; le corpus ne definit jamais la foi comme sentiment immanent. |
| C3 Revelation immanente / continue | 0 | 0 | R0 | T0 | D3 | Conclusion du Synode 2005 ; Annee de la foi 2012 | Decharge explicite : une homelie de 2005 dit que le Christ porte la revelation antique a son achevement "sans ajouter de nouveau". La mission continue dans l'Eglise est predication du Christ, non nouvelle revelation. |
| C4 Evolution des dogmes / relativisme des formules | 0 | 0 | R1 | T2 | D3 | Annee de la foi 2012 ; homelie Vatican II 2005 | Decharge forte : l'homelie d'ouverture de l'Annee de la foi cite le depot sacre, la doctrine "certaine et immuable", la "meme foi" et affirme que le Concile "n'a rien produit de nouveau en matiere de foi". Le developpement ou la nouveaute sont lus dans la continuite. |
| C5 Inspiration / inerrance niees ou limitees | 0 | 0 | R0 | T0 | D2 | Homelies bibliques | L'Ecriture est prechee comme Parole de Dieu et autorite liturgique. Aucune limitation de l'inspiration ou de l'inerrance n'est formulee. |
| C6 Historicite des Evangiles dissoute | 0 | 0 | R0 | T0 | D3 | Noel, Paques, Corpus Domini, Ratisbonne | Les evenements evangelique sont constamment traites comme reels : Incarnation, miracles, Croix, Resurrection, institution de l'Eucharistie. |
| C7 Critique erigee en regle souveraine | 0 | 0 | R0 | T0 | D2 | Quelques homelies savantes | Les expressions "methode historico" et "exegese moderne" ne ressortent pas dans le corpus francais collecte. Aucune souverainete critique n'est opposee au magistere ou a la foi. |
| C8 Christ de l'histoire / Christ de la foi | 0 | 0 | R0 | T0 | D3 | Corpus entier | Decharge massive : le Christ historique est le Fils de Dieu, incarne, crucifie et ressuscite. Ratisbonne dit que le Credo s'etend depuis Dieu Createur jusqu'a la Resurrection et la vie eternelle. |
| C9 Genese communautaire des sacrements | 0 | 0 | R0 | T0 | D3 | Corpus Domini 2007 ; Jeudi Saint ; ordinations | Decharge forte : l'Eucharistie est instituee par le Christ et la presence reelle est affirmee avec le vocabulaire de dogme et de conversion substantielle. |
| C10 Eglise non instituee / constitution mutable | 0 | 1 | R2 | T1 | D3 | Homelies sur Pierre et Paul, synodes, Peuple de Dieu | Peuple de Dieu, synode et communion sont frequents. Borne 1 par prudence lexicale. Mais le corpus affirme constamment apotres, Successeur de Pierre, episcopat, Eglise comme Corps du Christ et mission recue du Ressuscite. |
| C11 Insubordination au magistere | 0 | 0 | R0 | T0 | D3 | Annee de la foi 2012 ; homelies petriniennes | Decharge explicite : la foi a "pour source le Christ et pour canal le magistere de l'Eglise" ; retour aux textes conciliaires contre les lectures arbitraires. |
| C12 Double verite | 0 | 0 | R0 | T0 | D2 | Ratisbonne ; homelies universitaires | Foi, raison et verite sont articulees, non separees en deux ordres contradictoires. |
| C13 Mepris de la scolastique/tradition | 0 | 0 | R0 | T0 | D3 | Homelies patristiques, saints, liturgie | Les Peres, saints, liturgie, Tradition et docteurs sont mobilises positivement. Aucun mepris de la tradition recue. |
| C14 Adaptation / nouveaute des mots | 0 | 1 | R3 | T2 | D3 | Annee de la foi 2012 ; evangelisation ; dialogues oecumeniques et culturels | Dialogue, nouveau, aujourd'hui et notre temps sont recurrents. Borne 1 par prudence. Plancher 0 : l'homelie de 2012 verrouille la nouveaute par le depot, la meme foi, la lettre des textes et la continuite ; la nouveaute est evangelisatrice et pastorale, non norme doctrinale. |

Calcul plancher corpus :

```text
Aucun critere cote 1 au plancher.
Total = 0/90
```

Calcul borne severe corpus :

```text
C2  1 x 3 = 3
C10 1 x 2 = 2
C14 1 x 1 = 1
Total = 6/90
```

La borne severe ne monte pas C3, C4 ou C7 a 1 : le corpus contient des verrous explicites sur la Revelation accomplie, le depot de la foi, la doctrine certaine et immuable, la meme foi, la presence reelle, la conversion substantielle, la succession apostolique et le magistere.

## 5. Drapeaux rouges

| Verification | Resultat | Motif |
|---|---|---|
| Proposition de *Lamentabili* affirmee explicitement en substance | Non | Aucune note 3 ; les propositions sur Revelation continue, evolution dogmatique, sacrements communautaires et Christ de la foi sont contredites par le corpus. |
| C4 = 3 dans un texte ou a l'echelle du corpus | Non | C4 = 0 au plancher et en borne severe corpus. |
| C1 ou C2 >= 2 avec C4 >= 2 | Non | C1 = 0, C2 <= 1, C4 = 0. |

Conclusion : **aucun drapeau rouge de corpus**.

## 6. Cohérence systemique

Cohérence systemique moderniste : **nulle a faible**.

Le corpus a une coherence forte, mais elle n'est pas moderniste. Elle est christologique, liturgique, sacramentelle et ecclesiale : le Christ, la Croix, la Resurrection, l'Eucharistie, la conversion, la verite, l'Eglise apostolique, les Peres et les saints structurent le corpus.

Les marqueurs lexicaux qui pourraient nourrir une lecture severe sont disperses et ordinairement pastoraux. Ils ne produisent pas un programme doctrinal ou methodologique moderniste. Au contraire, plusieurs homelies servent de verrous :

- Ratisbonne 2006 : Dieu comme Raison creatrice, Credo, foi raisonnable.
- Corpus Domini 2007 : dogme eucharistique, conversion substantielle, presence reelle.
- 8 decembre 2005 : Vatican II relu dans la Tradition, Marie, Eglise, verite, peche originel.
- 11 octobre 2012 : depot sacre, doctrine certaine et immuable, "meme foi", nouveaute dans la continuite, retour a la lettre des documents.

## 7. Decharges structurelles

- Dieu est affirme comme Createur, principe et fin, Raison creatrice et Verbe.
- La foi est Credo, assentiment ecclesial, rencontre avec le Christ objectif, non sentiment immanent.
- Le Christ est Fils de Dieu, Verbe incarne, crucifie, ressuscite, Seigneur et Sauveur.
- La Resurrection est prechee comme fait salvifique central, non comme deduction de la conscience croyante.
- L'Eucharistie est instituee par le Christ ; la presence reelle et la conversion substantielle sont affirmees.
- L'Eglise est Corps du Christ, Peuple de Dieu, apostolique, petrinienne et hierarchique ; le Successeur de Pierre revient frequemment.
- Le magistere est presente comme canal de la foi ; le depot de la foi est a defendre, approfondir et transmettre.
- Les Peres, la Tradition, les saints, la liturgie et le Credo sont des sources positives constantes.
- Le vocabulaire de dialogue et de nouveaute est lie a l'evangelisation et au monde present, non a une mutation du dogme.

## 8. Comparaison prudente

Comparaison interne avec les corpus deja cotes :

- Moins marque que Vatican II : les homelies reprennent parfois des themes conciliaires, mais avec des verrous de continuite explicites et un genre liturgique moins programmatique.
- Moins marque que le corpus homiletique de Francois en borne severe doctrinale : la predication de Benoit XVI est moins exposee aux tensions de synodalite, conscience pastorale et critique de la rigidite.
- Nettement moins marque que le Synodaler Weg : aucune demande de mutation doctrinale ou disciplinaire structurelle comparable.

Ces comparaisons restent prudentes : les genres et les autorites textuelles ne sont pas identiques.

## 9. Conclusion

Les homelies de Benoit XVI, comme corpus, donnent :

- **Nombre de textes : 335**.
- **Score cumule brut plancher : 0/30150**.
- **Borne severe mecanique : 1989/30150**.
- **Score moyen plancher : 0,00/90**.
- **Borne moyenne mecanique : 5,94/90**.
- **Score corpus doctrinal : 0/90**.
- **Borne severe corpus : 6/90**.
- **Classification plancher et severe corpus : aucun indice serieux d'orientation moderniste**.
- **Drapeaux rouges : aucun**.

Formule de conclusion : dans ce corpus homiletique, Benoit XVI emploie bien des vocabulaires modernes ou postconciliaires - experience, dialogue, nouveaute, Peuple de Dieu, developpement, monde present -, mais ceux-ci restent constamment subordonnes a un cadre doctrinal classique : Credo, Revelation accomplie en Christ, depot de la foi, magistere, Tradition, Eucharistie, presence reelle, apostolicite et succession petrinienne. Le corpus ne presente pas de tendance moderniste doctrinalement qualifiable selon la matrice 1864-1950.

## 10. Limites

Analyse codeur unique : fiabilite inter-codeurs non mesuree.

Les fiches individuelles sont des fiches courtes de corpus ; elles ne remplacent pas une fiche longue pour une homelie particuliere.

La borne mecanique brute surestime volontairement les risques lexicaux : elle compte des mots comme `experience`, `nouveau`, `dialogue` ou `Peuple de Dieu`, meme lorsque leur contexte est nettement a decharge. Le score corpus doctrinal corrige cette limite en appliquant la methode qualitative.

Score bas ne vaut pas quitus doctrinal general ; la matrice mesure uniquement le modernisme selon le corpus normatif 1864-1950.
