# Audit des langues de reference - modernisme

Date : 2026-07-09  
Objet : aligner le module modernisme sur la meme exigence que le module liberalisme : conserver ou pointer localement les textes dans leur langue de reference, pas seulement dans une traduction de travail.

## 1. Diagnostic

Le dossier `modernisme/05-sources/` contient deja trois textes intégraux utiles pour l'analyse :

- `pascendi-1907-texte-integral.md`
- `lamentabili-1907-texte-integral.md`
- `sacrorum-antistitum-1910-texte-integral.md`

Ces fichiers sont principalement en francais. Pour une evaluation forte, il faut ajouter la langue de reference, ou au minimum un fichier compagnon local permettant de verifier les citations decisives.

## 2. Regle a appliquer

Chaque source normative locale doit indiquer :

- auteur ou dicastere ;
- date ;
- titre ;
- langue de reference ;
- langue du fichier local ;
- URL de la langue de reference ;
- URL de la traduction de travail ;
- statut : texte integral, extrait, traduction, collation partielle ;
- points de doctrine ou criteres servis.

## 3. Table de priorite

| Texte | Date | Langue de reference | Etat local actuel | Action |
|---|---:|---|---|---|
| `Lamentabili sane exitu` | 1907 | Latin | Traduction francaise locale | Ajouter texte latin ou fichier compagnon latin |
| `Pascendi dominici gregis` | 1907 | Latin | Traduction francaise locale complete ou quasi complete | Ajouter texte latin ou fichier compagnon latin |
| `Praestantia Scripturae` | 1907 | Latin | Source signalee en bibliographie, pas de texte local integral | Rapatrier latin + traduction de travail |
| `Sacrorum antistitum` | 1910 | Latin | Traduction francaise locale | Ajouter texte latin ou fichier compagnon latin |
| Formule du serment antimoderniste | 1910 | Latin | Traduction francaise incluse dans `Sacrorum antistitum` | Isoler latin + traduction de travail |
| Vatican I, `Dei Filius` | 1870 | Latin | Source externe signalee | Rapatrier latin pour les points epistemologiques |
| Pie XII, `Humani generis` | 1950 | Latin | Source externe signalee | Rapatrier latin + traduction de travail |

## 4. Priorite immediate

1. Creer `pascendi-1907-latin.md`.
2. Creer `lamentabili-1907-latin.md`.
3. Creer `sacrorum-antistitum-1910-latin.md`.
4. Ajouter `praestantia-scripturae-1907-latin.md`.
5. Mettre a jour `bibliographie-sources.md` avec une colonne "langue de reference".

## 5. Note methodologique

Les traductions francaises restent utiles pour l'analyse courante, mais les propositions decisives, les censures et les formules techniques doivent etre verifiees dans la langue de reference. Cela vaut particulierement pour les termes comme `immanentia`, `agnosticismus`, `evolutio dogmatis`, `religiosus sensus`, `experientia`, `magisterium`, et pour la formule `omnium haereseon conlectum`.


## Cloture de l'audit (2026-07-10)

Les compagnons en langue de reference demandes par cet audit existent : les textes latins (Pascendi, Lamentabili, Sacrorum Antistitum, Dei Filius, Providentissimus Deus, Humani Generis, etc.) sont dans le corpus central `sources/magistere/preconciliaire/langue-reference-latin/`, avec provenances dans `neo-modernisme/05-sources/00-MANIFEST-SOURCES-LATINES-NEO-MODERNISME.md`. Les traductions de travail francaises de ce module ont demenage vers `sources/magistere/preconciliaire/traduction-travail-fr/` (migration ADR-0003). Table de renvoi : `00-RENVOI-SOURCES-CENTRALES.md`. Les actions restantes de cet audit sont closes.
