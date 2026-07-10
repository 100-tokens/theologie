# Audit des manques - structure et sources pour le liberalisme

Date : 2026-07-09  
Objet : verifier si le module `liberalisme/` dispose du meme niveau d'appareil doctrinal et documentaire que le module `modernisme/`, en vue des cotations L1-L12.

## 1. Diagnostic

Le module liberalisme possede deja une matrice exploitable (`03-matrice/`) et une base normative synthetique (`01-magistere/base-normative-liberalisme.md`). Le manque principal n'est donc pas l'existence d'une grille, mais l'absence d'un appareil de doctrine et de sources comparable a celui du modernisme.

Avant cet audit, le module ne disposait pas de :

- dossier doctrinal developpe (`02-doctrine/`) ;
- dossier de sources locales (`05-sources/`) ;
- textes integraux normatifs locaux ;
- bibliographie critique et provenance des sources ;
- table de correspondance entre les propositions du `Syllabus` et les criteres L1-L12 ;
- dossier specifique sur la tension `Dignitatis humanae` / magistere preconciliaire ;
- banque d'extraits probants par critere.

Consequence : les fiches peuvent appliquer correctement la matrice, mais elles risquent de s'appuyer sur des resumes trop compresses, surtout pour les textes post-Vatican II.

## 2. Comparaison avec le module modernisme

| Zone | Modernisme | Liberalisme avant audit | Manque fonctionnel |
|---|---|---|---|
| `01-magistere/` | Plusieurs fichiers de base et corpus deja articules | Un seul fichier synthetique | Manque de dossiers par texte normatif |
| `02-doctrine/` | Systeme, protagonistes, hierarchie du magistere | Absent | Manque de concepts stabilises |
| `03-matrice/` | Matrice et methode | Matrice L1-L12 presente | Correct, mais sources d'appui trop minces |
| `05-sources/` | Bibliographie + textes integraux de base | Absent | Manque critique majeur |
| Analyses | Fiches reliees a un appareil local plus dense | Beaucoup de fiches, parfois avant appareil source complet | Risque de cotations fragiles |

## 3. Textes normatifs manquants

### P0 - Socle obligatoire avant nouvelle cotation sensible

Ces textes devraient etre presents localement, au moins sous forme de texte integral ou d'extraits numerotes.

| Texte | Role doctrinal | Criteres servis |
|---|---|---|
| Gregoire XVI, `Mirari vos` (1832) | Indifferentisme, liberte de conscience/presse, premier anti-liberalisme romain contre Lamennais | L3, L4, L6, L12 |
| Gregoire XVI, `Singulari nos` (1834) | Condamnation de la these lamennaisienne et du liberalisme catholique naissant | L1, L4, L9, L12 |
| Pie IX, `Quanta cura` (1864) | Naturalime politique, liberte de conscience/cultes comme droit indifferentiste, opinion publique | L1, L2, L4, L5, L7 |
| Pie IX, `Syllabus errorum` (1864) | Catalogue central des propositions condamnees | L1-L12 |
| Leon XIII, `Diuturnum illud` (1881) | Origine divine de l'autorite politique ; limites de la souverainete populaire | L2, L9 |
| Leon XIII, `Immortale Dei` (1885) | Constitution chretienne des Etats, devoirs publics envers Dieu, distinction Eglise/Etat | L5, L6, L7, L8, L9 |
| Leon XIII, `Libertas praestantissimum` (1888) | Definition de la vraie liberte et critique du liberalisme | L1, L2, L4, L5, L10, L12 |
| Leon XIII, `Sapientiae christianae` (1890) | Devoirs publics des catholiques, non-separation de la foi et de la cite | L1, L5, L10, L12 |
| Leon XIII, `Au milieu des sollicitudes` (1892) | Garde-fou : ralliement prudentiel sans adhesion au liberalisme doctrinal | Decharges L5, L6, L9, L12 |
| Pie X, `Vehementer nos` (1906) | Condamnation de la separation francaise comme these | L5, L6, L7, L8 |
| Pie X, `Une fois encore` (1907) | Suite pratique et doctrinale de la crise francaise de separation | L6, L7, L8 |
| Pie X, `Notre charge apostolique` (1910) | Democratie, fraternite et emancipation detachees de la verite catholique | L1, L3, L9, L12 |
| Pie XI, `Quas primas` (1925) | Royauté sociale du Christ, droits de Dieu sur les societes | L5, L6, L12 |
| Pie XI, `Mortalium animos` (1928) | Faux oecumenisme, indifferentisme et latitudinarisme | L3, L12 |
| Pie XI, `Divini illius magistri` (1929) | Education chretienne contre education naturaliste/secularisee | L10 |
| Pie XI, `Casti connubii` (1930) | Mariage chretien, famille, divorce, competence civile | L11 |
| Pie XI, `Quadragesimo anno` (1931) | Garde-fou social : anti-liberalisme sans socialisme/etat absolutise | L2, L5, decharges |
| Pie XI, `Divini redemptoris` et `Mit brennender Sorge` (1937) | Contre-modele : anti-liberalisme catholique distinct du totalitarisme | Decharges L5, L9 |
| Pie XII, radio-messages de Noel, surtout 1942 et 1944 | Democratie, droits de la personne, ordre moral objectif | Decharges L2, L4, L5, L9 |

### P1 - Extensions fortement utiles

- Leon XIII, `Humanum genus` (1884) : naturalisme, maconnerie, secularisation antichretienne.
- Leon XIII, `Rerum novarum` (1891) : garde-fou social, droits naturels, propriete, justice.
- Leon XIII, `Graves de communi re` (1901) : democratie chretienne et limites doctrinales.
- Pie X, `Il fermo proposito` (1905) : action catholique et ordre social.
- Pie X, `Gravissimo officii munere` (1906) : associations cultuelles et droits de l'Eglise en France.
- Pie XI, `Dilectissima nobis` (1933), `Acerba animi` (1932), `Non abbiamo bisogno` (1931) : Etat, droits de l'Eglise, totalitarismes.
- Pie XII, allocution `Ci riesce` (1953) : tolerance du mal et ordre international.
- Jean XXIII, `Mater et magistra` et `Pacem in terris` : droits, dignite, bien commun, loi naturelle.
- Vatican II, `Dignitatis humanae`, `Gaudium et spes`, `Nostra aetate`, `Unitatis redintegratio` : zone postconciliaire de tension et de relecture.

## 4. Fichiers doctrinaux a creer ou a completer

| Fichier cible | Fonction |
|---|---|
| `01-systeme-liberalisme-catholique.md` | Definir liberalisme philosophique, doctrinal, politique, institutionnel et liberalisme catholique |
| `02-droit-public-chretien-et-societes-parfaites.md` | Exposer les devoirs publics envers Dieu, la societe parfaite, les deux puissances |
| `03-liberte-religieuse-tolerance-droit-erreur.md` | Distinguer acte de foi libre, immunite de coercition, tolerance du mal, droit a l'erreur |
| `04-democratie-droits-personne-garde-fous.md` | Eviter de confondre democratie, droits naturels et liberalisme condamne |
| `05-syllabus-vers-criteres-l1-l12.md` | Mapper chaque proposition utile du `Syllabus` vers L1-L12 |
| `06-dignitatis-humanae-tensions.md` | Traiter explicitement les points de tension avec `Quanta cura`, `Syllabus`, `Immortale Dei`, `Libertas` |
| `07-education-mariage-famille.md` | Documenter L10 et L11 avec `Divini illius magistri` et `Casti connubii` |
| `08-oecumenisme-indifferentisme.md` | Documenter L3 avec `Mortalium animos` et les garde-fous postconciliaires |

## 5. Manques par critere L1-L12

| Critere | Etat actuel | Manque prioritaire |
|---|---|---|
| L1 | Assez bien defini | Extraits `Libertas`, `Quanta cura`, `Singulari nos` |
| L2 | Correct mais peu source | Extraits `Syllabus` 39, 56-61 ; `Diuturnum`, `Libertas` |
| L3 | Fragile pour le post-V2 | Texte local `Mirari vos`, `Mortalium animos`, dossier oecumenisme |
| L4 | Critere central mais tension DH insuffisante | Dossier liberte religieuse, tolerance, immunite, droit a l'erreur |
| L5 | Central et sensible | Droit public chretien, `Immortale Dei`, `Quas primas`, `Dignitatis humanae` |
| L6 | Central mais demande distinctions | `Vehementer nos`, separation comme these vs regime de fait |
| L7 | Besoin de preuves institutionnelles | `Syllabus` 19-38, 41-44 ; textes francais de Pie X |
| L8 | Trop peu developpe | Societe parfaite, droits publics propres de l'Eglise |
| L9 | Garde-fous necessaires | `Diuturnum`, Pie XII, democratie non absolutisee |
| L10 | Sous-documente | `Divini illius magistri`, `Syllabus` 45-48 |
| L11 | Sous-documente | `Casti connubii`, `Syllabus` 65-74 |
| L12 | Bon critere, mais sources incompletes | `Syllabus` 80, `Notre charge apostolique`, dossier liberalisme catholique |

## 6. Risques methodologiques actuels

1. Surcotation possible si une formule postconciliaire est lue sans les distinctions internes a `Dignitatis humanae`.
2. Sous-cotation possible si l'analyse ne voit pas que neutralite, pluralisme ou droits sont parfois utilises comme presupposes doctrinaux.
3. Fragilite particuliere sur L4-L6 : liberte religieuse, laicite, separation Eglise-Etat.
4. Fragilite sur L10-L11 : education et mariage sont dans la matrice mais les sources propres ne sont pas encore locales.
5. Risque de melanger anti-liberalisme catholique et autoritarisme politique si Pie XII et les garde-fous de Leon XIII ne sont pas documentes.

## 7. Ordre de travail recommande

1. Remplir `05-sources/00-MANIFEST-SOURCES-NORMATIVES-LIBERALISME.md`.
2. Rapatrier les textes P0 en local, avec provenance et langue.
3. Creer la table `Syllabus` -> L1-L12.
4. Rediger les fichiers doctrinaux L4-L6 et `Dignitatis humanae` en premier.
5. Completer L10-L11 avec education et mariage.
6. Mettre a jour la matrice pour citer les fichiers doctrinaux et sources locales.
7. Revoir les fiches sensibles deja produites.

## 8. Fiches deja produites a re-auditer en priorite

Ces fiches ne sont pas necessairement fausses ; elles sont simplement les plus exposees au manque d'appareil source.

- `liberalisme/04-analyses/vatican2/textes-individuels/fiche-05-dignitatis-humanae.md`
- `liberalisme/04-analyses/vatican2/textes-individuels/fiche-04-gaudium-et-spes.md`
- `liberalisme/04-analyses/vatican2/textes-individuels/fiche-06-nostra-aetate.md`
- `liberalisme/04-analyses/vatican2/textes-individuels/fiche-10-unitatis-redintegratio.md`
- `liberalisme/04-analyses/francois-encycliques/fiche-03-fratelli-tutti.md`
- les fiches d'homelies ou catecheses portant sur pluralisme religieux, fraternite universelle, droits humains, democratie, laicite ou oecumenisme.

## 9. Conclusion

Le module liberalisme peut deja coter, mais il n'a pas encore la profondeur documentaire du module modernisme. Pour un usage academique fort, il faut traiter comme priorite critique la construction de `02-doctrine/` et `05-sources/`. La matrice doit ensuite etre reliee a ces dossiers, surtout pour les points de tension autour de `Dignitatis humanae`.
