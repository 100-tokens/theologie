# ANALYSE DES TEXTES DE VATICAN II SELON LA MATRICE DU MODERNISME

> Harmonisation du 2026-07-10 (ADR-0002) : le corpus normatif est clos à 1950 (Syllabus 1864 → Humani Generis 1950). La « position de l'analyste au 8 décembre 1965 » décrite ci-dessous demeure le cadre de lecture de ce cycle (aucune source postérieure au concile, ni à charge ni à décharge), mais elle n'est pas une borne du corpus normatif : aucun document de 1950-1965 ne peut servir de norme. La suspension de l'ancienne règle 5.4 est devenue sans objet : la règle a été refondée sur le corpus clos (Divino Afflante Spiritu 1943, Providentissimus Deus 1893).
## Note méthodologique — à lire avant toute fiche

**Position de l'analyste.** L'exercice se place au 8 décembre 1965, jour de la clôture du concile. L'analyste dispose des seize textes promulgués et du magistère antérieur au concile ; il ignore tout de la réception, des controverses et du magistère postérieurs. Aucune source postérieure au 8 décembre 1965 n'est retenue, ni à charge ni à décharge. Aucune critique formulée par des tiers n'est reprise : l'analyse procède de la seule confrontation des textes conciliaires avec le corpus normatif.

**Corpus normatif (clos).**

| Document | Date | Autorité |
|---|---|---|
| *Syllabus* (Sy) | 1864 | Catalogue d'erreurs joint à *Quanta Cura* |
| *Dei Filius* (DF) | 1870 | Canons dogmatiques infaillibles |
| *Providentissimus Deus* | 1893 | Magistère ordinaire pontifical |
| *Lamentabili* (L) | 1907 | Décret du Saint-Office confirmé (sanction : *Praestantia Scripturae*) |
| *Pascendi* (P) | 1907 | Magistère ordinaire pontifical |
| Serment antimoderniste (S) | 1910 | Acte disciplinaire à contenu doctrinal |
| *Divino Afflante Spiritu* (DAS) | 1943 | Magistère ordinaire pontifical — recevable car pré-conciliaire |
| *Humani Generis* (HG) | 1950 | Magistère ordinaire pontifical |

La règle 5.4 de la matrice (légitimation par *Dei Verbum*) est suspendue pour cet exercice : *Dei Verbum* est ici un texte analysé, il ne peut se légitimer lui-même. *Divino Afflante Spiritu* reste recevable.

**Texte analysé.** La langue de référence des 16 textes de Vatican II est le latin promulgué. Les fichiers latins locaux sont conservés dans `sources/magistere/vatican2/langue-reference-latin/`; les traductions françaises officielles de travail sont conservées dans `sources/magistere/vatican2/traduction-travail-fr/`. Pour les passages où la cotation se joue sur un mot, le latin fait foi et doit être cité. Si une fiche ancienne n'a été établie que sur la traduction française, elle doit être considérée comme à vérifier sur le latin avant usage fort.

**Statut particulier des textes analysés.** Les textes de Vatican II sont des actes du magistère suprême (concile œcuménique approuvé par le pape). La matrice a été construite pour des textes d'auteurs privés ; appliquée à des actes magistériels, elle ne peut aboutir qu'à un constat textuel : mesurer la présence, l'absence ou l'ambiguïté, dans les textes conciliaires, des thèses condamnées par le magistère de 1864–1950. Conformément à la règle 5.7 et à la règle 5.4 in fine (« en cas de tension apparente entre documents magistériels, le signaler dans le jugement au lieu de trancher soi-même »), les tensions constatées sont signalées, non tranchées : l'outil ne juge ni les intentions, ni les personnes, et ne se substitue pas à l'autorité seule habilitée à qualifier.

**Genre des textes.** Le concile s'est lui-même voulu pastoral et n'a prononcé ni canons ni anathèmes. La règle 5.3 s'applique donc pleinement : l'imprécision d'un texte pastoral n'équivaut pas à une négation. En sens inverse, ces textes ont été rédigés par des commissions de théologiens de métier et relus en plusieurs sessions : l'ambiguïté persistante sur un point central, maintenue à travers les révisions successives, pèse davantage que sous la plume d'un auteur isolé (règle 5.3 in fine).

**Structure du dossier.**

- `fiche-01-sacrosanctum-concilium.md` — Constitution sur la liturgie (4 déc. 1963)
- `fiche-02-lumen-gentium.md` — Constitution dogmatique sur l'Église (21 nov. 1964)
- `fiche-03-dei-verbum.md` — Constitution dogmatique sur la Révélation (18 nov. 1965)
- `fiche-04-gaudium-et-spes.md` — Constitution pastorale sur l'Église dans le monde (7 déc. 1965)
- fiches 05–07 : déclarations ; fiches 08–16 : décrets (lots 2 et 3)
- `99-SYNTHESE.md` — tableau comparatif final (après le lot 3)
- `sources/magistere/vatican2/LANGUES-REFERENCE-VATICAN2.md` — table des textes latins de référence et traductions de travail
- `sources/magistere/vatican2/ANNOTATIONS-ET-CORRECTIFS-VATICAN2-SOURCES.md` — journal technique des annotations, conversions et correctifs
- `sources/magistere/vatican2/langue-reference-latin/` — textes conciliaires latins de référence
- `sources/magistere/vatican2/traduction-travail-fr/` — traductions françaises officielles de travail
- `sources/magistere/vatican2/html-vatican-va-lt/` et `sources/magistere/vatican2/html-vatican-va-fr/` — HTML officiels bruts archivés

**Règles d'harmonisation inter-fiches** (fixées après vérification croisée du lot 1, applicables à toutes les fiches).

1. *Non-double comptage lexical.* Un même passage peut engager plusieurs critères doctrinaux s'il touche plusieurs thèses condamnées distinctes (ex. *Dei Verbum* 8, coté C3 et C4). En revanche, un même fait lexical n'est pas compté à la fois sous un critère doctrinal et sous C14 : C14 ne se cote que si le marqueur de « nouveauté des mots » subsiste indépendamment des points déjà cotés ailleurs (cas *Lumen Gentium* : C14 repose sur *veluti sacramentum* et « communautés ecclésiales », non sur *subsistit in*, déjà coté en C10).
2. *« Signes des temps ».* La mention ponctuelle d'un discernement providentiel opéré par l'autorité sur une réalité qu'elle régit ne se cote pas (*Sacrosanctum Concilium* 43 : note 0) ; le recours méthodique et répété aux « signes des temps » sans règle de discrimination des vrais signes se cote 1 (*Gaudium et Spes* 4, 11, 44). La différence est de structure, non d'humeur : dans le premier cas le critère reste extérieur et l'objet est disciplinaire ; dans le second, le procédé est érigé en méthode d'un texte doctrinal-pastoral.

**Rappel des limites (matrice § 6).** Un score mesure la conformité d'un texte aux condamnations de 1864–1950, rien d'autre. Il ne qualifie canoniquement ni le texte ni ses auteurs.
