# Revérification ciblée du 2026-07-10 (ADR-0004)

Périmètre : les 16 fiches Vatican II modernisme, les réanalyses 99D/99E, le 99B néo-modernisme, et l'arithmétique de tous les scores corpus livrés (31 fichiers de niveau corpus). Méthode : 15 agents de vérification en lecture seule, recalcul systématique Σ(note × coefficient) contre les valeurs déclarées, recherche de tout usage du magistère postérieur au corpus clos comme norme à décharge (ancienne règle n°4, refondée par ADR-0002). Codeur unique par fichier ; extraction scriptée pour les grands corpus.

## 1. Résultat d'ensemble

- **Arithmétique : 16/16 fiches Vatican II exactes** (scores, coefficients, classifications). Le 99D modernisme et le 99B néo-modernisme sont exacts. **3 erreurs arithmétiques trouvées et corrigées** sur l'ensemble des corpus (voir § 3) — aucune ne change une classification.
- **Ancienne règle n°4 (Dei Verbum à décharge) : effet réel quasi nul.** La méthodologie du cycle Vatican II avait déjà suspendu localement la règle (« règle 5.4 suspendue ; corpus clos au 8 décembre 1965 »). 15 fiches sur 16 n'utilisent aucun magistère post-1962 à décharge ; la seule décharge magistérielle mobilisée est *Divino Afflante Spiritu* (1943), conforme à la règle refondée. **Aucune re-cotation n'est justifiée au titre du biais Dei Verbum**, à une exception atténuée près (§ 2).
- **Double lecture plancher/borne** : présente et chiffrée dans 12 fiches sur 16 ; absente ou seulement qualitative dans les fiches 01 (Sacrosanctum Concilium), 02 (Lumen Gentium), 03 (Dei Verbum) et 07 (Gravissimum Educationis) — confirmation du constat d'audit initial. Ces quatre fiches pratiquent la double lecture qualitative (« lecture suspecte / lecture catholique ») point par point, mais sans second score chiffré ni déclaration de stabilité.

## 2. Constats doctrinaux et méthodologiques (à traiter par re-analyse, pas par correctif)

1. **fiche-07-gravissimum-educationis.md — usage atténué du magistère post-1962 à décharge.** Deux passages invoquent des documents postérieurs au 11 octobre 1962 comme précédent légitimant : *Pacem in terris* (avril 1963) au § 5.a.2 et *Ecclesiam Suam* (1964) au § 5.a.9. La fiche fixait sa clôture au 8 décembre 1965 au lieu de 1950 (borne modernisme d'ADR-0002). L'usage est auxiliaire (d'autres arguments internes portent les notes 0 : telos surnaturel, saint Thomas, note 35 renvoyant à *Humani Generis*), et le score 0/90 paraît robuste — mais la fiche devra, lors d'une future révision, refonder ces deux décharges sur le corpus clos à 1950 ou les requalifier en faits de texte.
2. **99C (leon-xiv-catecheses-vatican2) — incohérence inter-fichiers.** Le 99C déclare un score « Vatican II seul » de 11/90 (C10 = 1 au plancher) alors que sa source, le 99D, donne 9/90 (C10 = 0 au plancher). Conséquence de classe : le corpus combiné retomberait de « tendances, seuil bas » à « aucun indice sérieux » (frontière à 10). Le 99C doit être resynchronisé sur le 99D lors de sa prochaine révision.
3. **99C § 6 — cadre contraire à la règle refondée.** Le 99C pose qu'« une réception autoritative postérieure peut faire baisser une borne sévère » et évalue si les catéchèses de Léon XIV (2026) réduisent la cotation de Vatican II — structurellement l'usage du magistère postérieur comme norme à décharge exclu par ADR-0002. Effet numérique nul (le 99C conclut lui-même à l'absence de baisse), mais le cadre du § 6 est à réécrire.
4. **99E libéralisme — agrégation mécanique manquante.** Le 99E ne produit ni score brut cumulé, ni moyenne, ni distribution des 16 fiches (exigés par la méthode corpus § 4) ; ses fourchettes corpus (A « 8 à 24 », B « 6 à 13 ») ne se déduisent pas de sa propre grille sans étape non explicitée ; les notes corpus de L1 et L3 (0) sont inférieures aux notes des fiches (1 dans plusieurs) sans justification de l'écart. À compléter lors d'une révision.
5. **paul-vi fiches 06 (Sacerdotalis Caelibatus) et 07 (Humanae Vitae)** : borne déclarée « 3/90 (C14=1 possible…) » alors que C14 seul, coefficient 1, donne 1/90 — soit la borne est 1/90, soit la justification est incomplète. Non corrigé (la note citée est hypothétique) ; à instruire lors d'une révision. L'agrégat 21/630 de la synthèse reflète fidèlement les fiches telles quelles.
6. **CEF 99-SYNTHESE** : la liste « textes avec borne sévère la plus élevée » s'arrête à la fiche n° 254 et omet 10 fiches à borne ≥ 4/90 situées après (255, 262, 269, 270, 272, 273, 274…). Les agrégats sont exacts ; la liste est incomplète.
7. **99-SYNTHESE-CYCLES-1-2** : « cinq ne le sont pas [stables] » contre 6 lignes « Non stable » dans son propre tableau (la 6e « à la marge ») ; note (*) incomplète (les fiches 01 et 07 du cycle 1 ne déclarent pas non plus de borne chiffrée) ; mention périmée « non analysés : les 9 décrets conciliaires » alors que les fiches 08-16 existent avec scores. Synthèse d'étape à rafraîchir.
8. **99B néo-modernisme Vatican II** : coté sous les 5 anciennes classes et les drapeaux « signal » (seuil ≥ 2) antérieurs à l'harmonisation. Les scores (12,5/90 et 19,2/90) tombent dans la même classe sous les 4 classes canoniques : aucune re-cotation nécessaire ; le marquage figure dans `neo-modernisme/00-INDEX.md`.
9. **99D modernisme** (mineurs) : l'énumération du corpus normatif omet le *Syllabus* (pourtant source de C13/C14) ; la phrase « accumulation d'ambiguïtés de niveau 1 » minimise la note 2 de C14 en borne sévère ; terminologie « score corpus doctrinal » à harmoniser. Arithmétique exacte.

## 3. Corrections arithmétiques appliquées (avec note datée dans chaque fichier)

| Fichier | Avant | Après | Motif |
|---|---|---|---|
| `liberalisme/04-analyses/vatican2/textes-individuels/fiche-05-dignitatis-humanae.md` | Score B 9/90 | 8/90 | La grille somme à 8 (L4 1×3 + L5 1×3 + L12 1×2) ; le 99E utilisait déjà 8/90 |
| `modernisme/04-analyses/ponctuelles/pie-xii/fiche-05-divino-afflante-spiritu.md` | Borne 2/90 | 4/90 | La borne était la somme brute des notes (C5=1, C7=1) sans les coefficients (famille C, coef 2) |
| `modernisme/04-analyses/ponctuelles/pie-xii/99-SYNTHESE-PIE-XII.md` | Borne cumulée 6/3690 | 9/3690 | 6 ne correspondait pas à la somme du propre tableau (7) ; repondération DAS 2→4 |

Vérification des cinq autres bornes 1/90 de Pie XII (Mediator Dei, Evangelii Praecones, Musicae Sacrae, Fidei Donum, Miranda Prorsus) : toutes portées par C14 (coefficient 1) — correctes.

## 4. Vérifications sans écart

99D modernisme (plancher 9/90, borne, distributions) ; 99B néo-modernisme (bruts /108, normalisation ×90/108) ; synthèses Pie IX (77 fiches), Pie X, Pie XI, Paul VI (agrégats), Jean-Paul II (agrégats ; composition des bornes non décomposée dans les fiches — limite de vérifiabilité) ; corpus homélies Benoît XVI (335), François, Léon XIV, catéchèses Léon XIV (99-SYNTHESE et 99B) ; CEF (304 fiches, correspondance fiche↔tableau 304/304) ; Synodaler Weg ; regard-theologique-blog (les deux modules) ; François encycliques (double colonne A/B recalculée) ; Mgr Lefebvre (les deux modules).

## 5. Statut

Les fiches et scores antérieurs au 2026-07-10 restent marqués « avant uniformisation 2026-07 » dans les index de modules (ADR-0004). Les constats § 2 ne sont pas des correctifs mécaniques : ils attendent une révision doctrinale explicite, à mener sous les skills uniformisés.

## 6. Addendum — révisions exécutées le jour même

Les constats du § 2 ont été traités le 2026-07-10 en fin de journée, sous les skills uniformisés (workflow « revisions-doctrinales ») ; les états décrits aux § 2-4 sont donc antérieurs à ces révisions :

1. Les fiches 01, 02, 03 et 07 ont reçu leur double lecture chiffrée (§ 4bis : bornes 3, 3, 9 et 3/90, classification stable) et leurs en-têtes sont harmonisés sur ADR-0002 ; les deux décharges post-1962 de la fiche 07 sont requalifiées en faits de texte (le vocable « dialogue » monte en borne sous C14).
2. Cascade : la borne sévère du 99D passe de 23 à 25/90 (intégration de C9 corpus, seuil exact de la classe « orientation caractérisée » — fragilité signalée dans le fichier) ; le 99C est resynchronisé (Vatican II seul : 9/90 ; borne cumulée 76/1440 ; corpus combiné reclassé « aucun indice sérieux » au plancher) et son § 6 refondé (le magistère postérieur ne peut jamais faire baisser une borne).
3. Le 99E reçoit l'agrégation mécanique manquante et recote L1 et L3 en colonne A par récurrence (score corpus A : 13 → 19/90, classe inchangée ; fourchettes corrigées A « 8 à 30 », B « 5 à 13 »).
4. Les bornes des fiches Paul VI 06 et 07 sont instruites à 1/90 chacune (agrégat de synthèse : 21 → 17/630) — la phrase du § 2.5 ci-dessus décrit l'état antérieur.
5. La liste CEF est complétée (10 fiches ajoutées), la synthèse cycles 1-2 corrigée et datée comme état intermédiaire, le 99B néo-modernisme mis à niveau (4 classes, drapeaux contraignants, formule verbatim ; scores inchangés).
