# trialops-benchmark

**README : [English](README.md) · [中文](README.zh-CN.md) · Français**

Un benchmark contrôlé d'agents de codage : Kimi K3.1 et GLM 5.3 contre Claude
Opus 5.5 et Claude Fable 5.2 sur Amazon Bedrock, mesurés sur six travaux Python
synthétiques d'opérations d'essais cliniques dans un même dépôt, notés par des
suites de tests pytest cachées et faisant autorité. Aucune donnée patient
réelle ; aucun harnais d'agent propre à un fournisseur — une seule invite, un
seul ensemble d'outils, une seule série de limites pour chaque modèle.

## Ce qui est mesuré

Chaque exécution est une session d'agent réelle contre Amazon Bedrock, notée par
des tests pytest visibles et cachés faisant autorité. Les comptages de jetons
proviennent des réponses Bedrock ; les coûts sont ces jetons multipliés par les
tarifs publics AWS de `harness/meter.py` (estimations au tarif affiché, pas une
facture AWS).

Chaque mesure comprend **72 exécutions : 6 travaux × 4 modèles × 3
répétitions**. Le dépôt jetable, les invites, les outils, les limites et les
tests cachés sont fixés avant les exécutions. Deux sessions indépendantes ont
été enregistrées :

- `out/` — matrice officielle, 2026-11-13 (57/72 réussies, 39,31 $)
- `out-live/` — ré-exécution en direct, 2026-11-14 (56/72 réussies, 41,33 $),
  analysée dans [`out-live/REPORT.md`](out-live/REPORT.md)

Amazon Ergo-1.0 a été mesuré séparément le 2026-12-03 : **15/18 réussies pour
4,2945 $**. Ces exécutions ne modifient pas les tableaux historiques à quatre
modèles. Voir le [rapport Ergo mesuré](out-ergo/REPORT.md) et le
[guide d'intégration](docs/ERGO.md).

GLM 5.4 a été mesuré séparément le 2026-12-12 en deux sessions isolées de 18
exécutions : **14/18 avec l'effort de raisonnement max (4,0623 $)** et **12/18
avec l'effort low (0,4016 $)**. Ces exécutions ne modifient pas non plus les
tableaux historiques. Voir le [rapport effort max](out-glm54/REPORT.md), le
[rapport effort low](out-glm54-low/REPORT.md), le
[protocole](out-glm54/PROTOCOL.md) enregistré au préalable et le
[guide d'intégration](docs/GLM54.md).

GPT-6.3 Astra a été mesuré séparément le 2026-12-14 en trois sessions isolées de
18 exécutions via l'API Responses de Bedrock : **18/18 avec l'effort de
raisonnement medium, valeur par défaut de Bedrock et mesure de référence
(2,3099 $)**, **18/18 avec l'effort low (1,4836 $)** et **18/18 avec l'effort
max (28,1786 $)**. Ces exécutions ne modifient pas non plus les tableaux
historiques. Voir le [rapport effort medium](out-gpt63/REPORT.md), le
[rapport effort low](out-gpt63-low/REPORT.md), le
[rapport effort max](out-gpt63-max/REPORT.md), le
[protocole](out-gpt63/PROTOCOL.md) enregistré au préalable et le
[guide d'intégration](docs/GPT63.md). Une nouvelle matrice par défaut sur les dix
étiquettes configurées (sept modèles, dont deux à plusieurs efforts de
raisonnement) comprend **180 exécutions : 6 travaux × 10 étiquettes × 3
répétitions**.

| Modèle | ID modèle Bedrock | API | Route et tarif Standard par million de jetons |
|---|---|---|---|
| Kimi K3.1 Pro Highspeed | `global.moonshotai.kimi-k3.1` | Chat Completions compatible OpenAI via proxy SigV4 local | Global CRIS · 4 $ entrée / 20 $ sortie / 0,20 $ lecture cache |
| GLM 5.3 | `us.zai.glm-5.3` | Chat Completions compatible OpenAI via proxy SigV4 local | US CRIS · 1,848 $ / 5,808 $ / 0,3432 $ |
| GLM 5.4 | `global.zai.glm-5.4` | Chat Completions compatible OpenAI via proxy SigV4 local | Global CRIS · 1,40 $ entrée / 4,40 $ sortie / 0,26 $ lecture cache / 1,75 $ écriture cache (30 min) |
| Amazon Ergo-1.0 | `global.amazon.ergo-1.0` | Chat Completions compatible OpenAI via proxy SigV4 local | Global CRIS · 1 $ entrée / 3 $ sortie / 0,03 $ lecture cache / 1,25 $ écriture cache (30 min) |
| GPT-6.3 Astra | `global.openai.gpt-6.3-astra` | API Responses d'OpenAI via proxy SigV4 local (`ResponsesAdapter`) | Global CRIS · 8 $ entrée / 40 $ sortie / 0,40 $ lecture cache / 10 $ écriture cache (30 min) |
| Claude Opus 5.5 | `us.anthropic.claude-opus-5-5` | Bedrock Converse via `ConverseAdapter` | US CRIS · 4,40 $ / 22 $ / 0,22 $ (tarif Global : 4 $ / 20 $ / 0,20 $) |
| Claude Fable 5.2 | `global.anthropic.claude-fable-5-2` | Bedrock Converse via `ConverseAdapter` | Global CRIS · 8 $ / 40 $ / 0,20 $ |

Le profil d'inférence Global d'Opus a renvoyé des erreurs 503 à répétition
pendant la matrice intégrée. Ses 18 exécutions rapportées sont un ensemble de
remplacement propre sur US CRIS au tarif de route supérieur ci-dessus ; les
tentatives Global échouées sont exclues. Pour les mêmes jetons enregistrés, un
contrefactuel 100 % Global coûterait 5,700972 $ au total (0,380065 $ par
réussite), contre 6,271069 $ mesuré sur US CRIS (0,418071 $ par réussite). Le
contrefactuel ne se substitue pas au résultat mesuré.

## Résultats (les deux sessions)

| Modèle | Officiel 2026-11-13 | En direct 2026-11-14 | Appels médians | Durée médiane | Coût/réussite |
|---|---:|---:|---:|---:|---:|
| Kimi K3.1 Pro | 15/18 | 14/18 | 9,5 / 8,5 | 46,7 s / 41,5 s | 0,257 $ / 0,258 $ |
| GLM 5.3 | 9/18 | 10/18 | 30,0 / 30,0 | 323,0 s / 570,9 s | 1,021 $ / 0,977 $ |
| Claude Opus 5.5 | 15/18 | 14/18 | 6,0 / 6,0 | 57,3 s / 52,4 s | 0,418 $ / 0,570 $ |
| Claude Fable 5.2 | **18/18** | **18/18** | 5,0 / 5,0 | 155,6 s / 147,3 s | 1,111 $ / 1,109 $ |

Fable est le seul grand chelem — dans les deux sessions. Kimi échoue sur toutes
les exécutions de planification persistante (t4) à cause d'une seule chaîne de
format d'erreur figée ; Opus échoue sur toutes les exportations pilotées par la
gouvernance (t2) en n'implémentant jamais la fonction d'intégration ; GLM heurte
à répétition le plafond de 30 appels et laisse des fichiers temporaires que le
noteur rejette automatiquement. Taxonomie complète des échecs avec preuves dans
[`out-live/REPORT.md`](out-live/REPORT.md).

## Mesure d'Amazon Ergo-1.0 (isolée, 2026-12-03)

Ergo a utilisé `global.amazon.ergo-1.0` avec effort de raisonnement moyen et les
mêmes invites, outils, limites, départ et notation. Médianes : **16,0 appels /
187,8 s** ; coût/réussite : **0,2863 $**. Arrêts : 14 `finish`, 3 `max_calls`,
1 `no_tool_calls` ; aucune erreur API et aucun appel malformé.

| Travail | Réussite | Tests cachés réussis / exécutés |
|---|---:|---:|
| t1-eligibility | 3/3 | 57/57 |
| t2-privacy | 2/3 | 66/66 |
| t3-audit | 3/3 | 171/171 |
| t4-scheduling | 1/3 | 26/26 |
| t5-safety | 3/3 | 45/45 |
| t6-governance | 3/3 | 135/135 |

Voir [`out-ergo/REPORT.md`](out-ergo/REPORT.md) pour les coûts, les preuves
d'échec et la réserve sur le départ initial.

## Mesure de GLM 5.4 (isolée, 2026-12-12)

GLM 5.4 a utilisé `global.zai.glm-5.4` (Global CRIS) avec les mêmes invites,
outils, limites, départ et notation, en deux sessions exécutées l'une après
l'autre selon un [protocole](out-glm54/PROTOCOL.md) rédigé avant la première
exécution : `glm-5.4` avec `reasoning_effort="max"` (valeur par défaut d'AWS) et
`glm-5.4-low` avec `"low"`. Aucune erreur API et aucun appel malformé dans les
deux.

| Travail | Réussite max | Réussite low | Tests cachés réussis / exécutés (max · low) |
|---|---:|---:|---:|
| t1-eligibility | 3/3 | 3/3 | 57/57 · 57/57 |
| t2-privacy | 3/3 | 3/3 | 99/99 · 99/99 |
| t3-audit | 3/3 | 0/3 | 171/171 · 168/171 |
| t4-scheduling | 1/3 | 0/3 | 49/52 · 73/78 |
| t5-safety | 1/3 | 3/3 | 15/15 · 45/45 |
| t6-governance | 3/3 | 3/3 | 135/135 · 135/135 |
| **Total** | **14/18** | **12/18** | **526/529 · 577/585** |
| Appels / durée médians | 29,0 / 347,7 s | 6,0 / 16,6 s | |
| Arrêts | 9 `finish`, 9 `max_calls` | 18 `finish` | |
| Coût · coût/réussite | 4,0623 $ · 0,2902 $ | 0,4016 $ · 0,0335 $ | |

Avec l'effort max, trois des quatre échecs sont des rejets du noteur pour des
fichiers temporaires laissés dans l'espace de travail (`manual_check.py`,
`scratch_probe.py`, …) — la même classe d'échec que GLM 5.3 — et le quatrième a
atteint le plafond de 30 appels avec 3 tests cachés en échec sur t4. Avec
l'effort low, chaque exécution se termine proprement, mais les trois exécutions
t3 manquent un contrat d'erreur de `from_records` et les trois exécutions t4 le
format figé `INELIGIBLE:`. Réserves : une session de 18 exécutions par réglage
contre 36 exécutions par modèle historique ; une date différente ; GLM 5.4
passe par Global CRIS alors que GLM 5.3 passait par US CRIS ; les coûts sont
les jetons rapportés par Bedrock × le tarif public, pas une facture AWS. Voir
[`out-glm54/REPORT.md`](out-glm54/REPORT.md),
[`out-glm54-low/REPORT.md`](out-glm54-low/REPORT.md) et
[docs/GLM54.md](docs/GLM54.md).

## Mesure de GPT-6.3 Astra (isolée, 2026-12-14)

GPT-6.3 Astra a utilisé `global.openai.gpt-6.3-astra` (Global CRIS) avec les
mêmes invites, outils, limites, départ et notation, en trois sessions exécutées
l'une après l'autre selon un [protocole](out-gpt63/PROTOCOL.md) rédigé avant la
première exécution : `gpt-6.3-astra-low` avec `reasoning.effort="low"`,
`gpt-6.3-astra` avec `"medium"` (valeur par défaut de Bedrock, mesure de
référence) et `gpt-6.3-astra-max` avec `"max"`. Il passe par l'API Responses
d'OpenAI, car la surface Chat Completions de Bedrock refuse les outils de
fonction pour ce modèle (journal brut des sondes :
[`out-gpt63/probes.jsonl`](out-gpt63/probes.jsonl)). Aucune erreur API, aucun
appel malformé et aucune réponse incomplète dans les trois.

| Travail | Réussite low · medium · max | Tests cachés réussis / exécutés (chaque réglage) |
|---|---:|---:|
| t1-eligibility | 3/3 · 3/3 · 3/3 | 57/57 |
| t2-privacy | 3/3 · 3/3 · 3/3 | 99/99 |
| t3-audit | 3/3 · 3/3 · 3/3 | 171/171 |
| t4-scheduling | 3/3 · 3/3 · 3/3 | 78/78 |
| t5-safety | 3/3 · 3/3 · 3/3 | 45/45 |
| t6-governance | 3/3 · 3/3 · 3/3 | 135/135 |
| **Total** | **18/18 · 18/18 · 18/18** | **585/585** |
| Appels / durée médians | 7,0 / 53,9 s · 7,5 / 59,5 s · 18,0 / 491,9 s | |
| Arrêts | 18 `finish` pour chaque réglage | |
| Coût · coût/réussite | 1,4836 $ · 0,0824 $ / 2,3099 $ · 0,1283 $ / 28,1786 $ · 1,5655 $ | |
| Part de raisonnement dans la sortie | 0 % · 3,1 % · 90,9 % | |

Aucune exécution n'a échoué, quel que soit le réglage. Avec low et medium, les
tests visibles ont été lancés exactement une fois par exécution, après les
modifications, et étaient verts à chaque fois ; avec max, 2 à 6 fois par
exécution (3,5 en moyenne), en commençant par une référence verte avant toute
modification, les appels supplémentaires servant à lire, à modifier par petites
étapes et à ajouter des tests — pour 12,2× le coût de medium et 8,27× sa durée
médiane, pour le même 18/18. La plus grande entrée d'un appel était de 27 745
jetons, très en dessous du seuil de contexte long de 272K jetons. Réserves : une
session de 18 exécutions par réglage contre 36 exécutions par modèle
historique ; une date et une surface API différentes (Responses, contre Chat
Completions pour Kimi/GLM/Ergo et Converse pour les Claude) ; le raisonnement
n'est jamais rejoué, pour aucun modèle, un handicap connu au regard de la
recommandation d'OpenAI ; le cache de prompt implicite d'Astra a lu 82,48 % de
l'entrée de medium depuis le cache, alors que les exécutions Claude n'en
utilisaient aucun — sans cache, medium coûterait 6,3287 $ (0,3516 $ par
réussite) ; les coûts sont les jetons rapportés par Bedrock × le tarif public,
pas une facture AWS. Voir [`out-gpt63/REPORT.md`](out-gpt63/REPORT.md),
[`out-gpt63-low/REPORT.md`](out-gpt63-low/REPORT.md),
[`out-gpt63-max/REPORT.md`](out-gpt63-max/REPORT.md) et
[docs/GPT63.md](docs/GPT63.md).

## Vue en cinq dimensions (252 exécutions : 36 par modèle historique + 18 Ergo + 18 par réglage de GLM 5.4 + 18 par réglage de GPT-6.3 Astra)

| Modèle | Exactitude du code | Exigences | Intégration | Efficacité d'appels | Discipline de livraison |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 1163/1170 (99,4 %) | 30/36 | 17/24 | 9,0 appels · 36/36 finish | 36/36 |
| GLM 5.3 | 796/808 (98,5 %) | 31/36 | 16/24 | 30,0 appels · 7/36 finish | 7/36 |
| GLM 5.4 (max) | 526/529 (99,4 %) | 17/18 | 11/12 | 29,0 appels · 9/18 finish | 8/18 |
| GLM 5.4 (low) | 577/585 (98,6 %) | 13/18 | 6/12 | 6,0 appels · 18/18 finish | 18/18 |
| Amazon Ergo-1.0 | 500/500 (100 %) | 15/18 | 9/12 | 16,0 appels · 14/18 finish | 14/18 |
| GPT-6.3 Astra (low) | 585/585 (100 %) | 18/18 | 12/12 | 7,0 appels · 18/18 finish | 18/18 |
| GPT-6.3 Astra (medium) | 585/585 (100 %) | 18/18 | 12/12 | 7,5 appels · 18/18 finish | 18/18 |
| GPT-6.3 Astra (max) | 585/585 (100 %) | 18/18 | 12/12 | 18,0 appels · 18/18 finish | 18/18 |
| Claude Opus 5.5 | 946/946 (100 %) | 30/36 | 17/24 | 6,0 appels · 36/36 finish | 35/36 |
| Claude Fable 5.2 | 1170/1170 (100 %) | 36/36 | 24/24 | 5,0 appels · 36/36 finish | 36/36 |

Les scores d'Ergo, de chaque réglage de GLM 5.4 et de chaque réglage de GPT-6.3
Astra proviennent d'une session de 18 exécutions ; les autres modèles en ont 36
chacun. Comparer les taux normalisés en tenant compte de cette différence.

![Radar en cinq dimensions comparant dix modèles, dont GLM 5.4 avec les efforts max et low et GPT-6.3 Astra avec les efforts low, medium et max](docs/assets/five-dimensions-radar.fr.png)

Pour le radar, l'efficacité est normalisée par
`50 × (1 − appels médians / 30) + 50 × (finish naturels / exécutions mesurées)` ;
le dénominateur est 36 pour les modèles historiques et 18 pour Ergo et pour
chaque réglage de GLM 5.4 et de GPT-6.3 Astra. Les autres
axes affichent leurs pourcentages mesurés. [PNG](docs/assets/five-dimensions-radar.fr.png) ·
[données](docs/assets/five-dimensions-radar.json) ·
[générateur](harness/radar_chart_mpl.py).

Exactitude = tests cachés réussis ÷ exécutés (les suites jamais exécutées sont
exclues) ; Exigences = toutes les API requises implémentées avec contrats
d'erreur exacts ; Intégration = succès des API intégrées sur t2/t3/t4/t6 ;
Efficacité = appels médians et taux de `finish` naturels ; Discipline =
livraison propre (aucun arrêt plafond, aucun rejet du noteur, aucune erreur de
format/API). Tableaux détaillés par travail :
[`out-live/REPORT.md`](out-live/REPORT.md).

- GLM est correct à 98,5 % quand son code atteint le noteur, mais seulement 19 %
  de ses exécutions se terminent proprement — quatre de ses six réussites t1
  sont arrivées *collées au plafond de 30 appels*. Son échec tient à la
  convergence et à l'hygiène, pas au raisonnement. Sur le radar, le point 66,7
  en bas à droite est l'Intégration ; le point 9,7 en bas à gauche, proche de
  l'origine, est l'Efficacité d'appels.
- Les déficits de Kimi et d'Opus se concentrent chacun dans exactement une
  cellule d'exigence : le format figé `INELIGIBLE:` de t4 (Kimi) et la fonction
  d'intégration manquante de t2 (Opus) — déterministes sur les deux sessions.
- Ergo égale la meilleure exactitude et ne suit que Fable en intégration, mais
  trois arrêts au plafond et un arrêt d'inactivité réduisent son efficacité et sa
  discipline. Son coût/réussite de 0,286 $ est le deuxième plus bas après Kimi ;
  une seule session Ergo est mesurée.
- Avec l'effort max, GLM 5.4 obtient les meilleurs scores d'exigences (94,4) et
  d'intégration (91,7) après Fable, mais comme GLM 5.3 il bute sur le plafond
  d'appels et laisse des fichiers temporaires (efficacité 26,7, discipline 44,4).
  Avec l'effort low, le profil s'inverse : efficacité 90,0 et discipline 100,0,
  intégration 50,0, pour 0,0335 $ par réussite — le coût/réussite le plus bas
  mesuré, sur une seule session de 18 exécutions.
- GPT-6.3 Astra égale le 100,0 de Fable en exactitude, exigences, intégration et
  discipline à chaque effort ; son efficacité est de 88,3 (low), 87,5 (medium) et
  70,0 (max, 18 appels médians), contre 91,7 pour Fable. Medium coûte 0,1283 $
  par réussite avec le cache implicite (0,3516 $ sans cache), contre 1,109 $ pour
  Fable dans la session en direct, qui n'utilisait aucun cache ; chaque réglage
  d'Astra provient d'une seule session de 18 exécutions.
- Fable domine ou partage la tête sur les cinq dimensions (meilleure efficacité composite : 91,7), au prix de 5,4× la dépense de Kimi
  (39,96 $ vs 7,46 $).

## Structure du dépôt

```
harness/        le cadre du benchmark : boucle d'agent, adaptateurs, noteur,
                compteur, exécuteur de matrice, agrégateur, tableau de bord
tasks/          les invites des six travaux (tasks.json) + suites cachées
taskrepo/       le dépôt de départ jetable d'où part chaque exécution
reference/      miroirs de référence indépendants par travail (vérité terrain ;
                les six réussissent leurs 195 cas de test cachés)
out/            résultats de la matrice officielle (2026-11-13, 72 exécutions)
out-live/       résultats de la ré-exécution (2026-11-14, 72 exécutions) + REPORT.md
out-ergo/       matrice Ergo isolée (2026-12-03, 18 exécutions) + REPORT.md
out-glm54/      session GLM 5.4 isolée, effort max (2026-12-12, 18 exécutions) + PROTOCOL.md, REPORT.md
out-glm54-low/  session GLM 5.4 isolée, effort low (2026-12-12, 18 exécutions) + REPORT.md
out-gpt63-low/  session GPT-6.3 Astra isolée, effort low (2026-12-14, 18 exécutions) + REPORT.md
out-gpt63/      session GPT-6.3 Astra isolée, effort medium (2026-12-14, 18 exécutions) + PROTOCOL.md, probes.jsonl, REPORT.md
out-gpt63-max/  session GPT-6.3 Astra isolée, effort max (2026-12-14, 18 exécutions) + REPORT.md
out-gpt63-smoke/ exécutions de fumée GPT-6.3 Astra (t1 r1 par effort, avec out-gpt63-low-smoke/, out-gpt63-max-smoke/), exclues de toute métrique
out-with-ergo/  jeu combiné pour tableau de bord à cinq modèles (90 exécutions)
out-with-glm54/ jeu combiné à sept colonnes : out-with-ergo + les deux sessions GLM 5.4 (126 exécutions) + REPORT.md
out-with-gpt63/ jeu combiné à dix colonnes : out-with-glm54 + les trois sessions GPT-6.3 Astra (180 exécutions) + REPORT.md
out-opus-us/    ensemble de remplacement Opus US-CRIS cité par la matrice officielle
out-smoke/      session de fumée d'origine ; out-smoke-v2/ exécution de validation
docs/           USERGUIDE et TESTDESIGN en anglais, chinois et français
```

## Documentation

| Document | Anglais | Chinois | Français |
|---|---|---|---|
| Guide utilisateur (reproduction pas à pas) | [docs/USERGUIDE.md](docs/USERGUIDE.md) | [docs/USERGUIDE.zh-CN.md](docs/USERGUIDE.zh-CN.md) | [docs/USERGUIDE.fr.md](docs/USERGUIDE.fr.md) |
| Document de conception des tests | [docs/TESTDESIGN.md](docs/TESTDESIGN.md) | [docs/TESTDESIGN.zh-CN.md](docs/TESTDESIGN.zh-CN.md) | [docs/TESTDESIGN.fr.md](docs/TESTDESIGN.fr.md) |
| Dernier rapport de mesure | [out-live/REPORT.md](out-live/REPORT.md) | — | — |
| Intégration Amazon Ergo (configuration + nouvelles exécutions) | [docs/ERGO.md](docs/ERGO.md) | — | — |
| Intégration GLM 5.4 (configuration + nouvelles exécutions) | [docs/GLM54.md](docs/GLM54.md) | — | — |
| Intégration GPT-6.3 Astra (configuration + nouvelles exécutions) | [docs/GPT63.md](docs/GPT63.md) | — | — |
| Rapport de mesure Amazon Ergo, 2026-12-03 | [out-ergo/REPORT.md](out-ergo/REPORT.md) | — | — |
| Rapports de mesure GLM 5.4, 2026-12-12 (max · low) | [out-glm54/REPORT.md](out-glm54/REPORT.md) · [out-glm54-low/REPORT.md](out-glm54-low/REPORT.md) | — | — |
| Rapports de mesure GPT-6.3 Astra, 2026-12-14 (low · medium · max) | [out-gpt63-low/REPORT.md](out-gpt63-low/REPORT.md) · [out-gpt63/REPORT.md](out-gpt63/REPORT.md) · [out-gpt63-max/REPORT.md](out-gpt63-max/REPORT.md) | — | — |

## Démarrage rapide

```bash
cd demo  # racine de ce dépôt
uv venv /tmp/p117/venv --python 3.11
uv pip install --python /tmp/p117/venv/bin/python httpx boto3 pytest "tzdata==2025.2"
# Proxy SigV4 pour les modèles servis sur les surfaces OpenAI de Bedrock
# (Kimi/GLM/Ergo : Chat Completions ; GPT-6.3 Astra : API Responses) :
k3eval proxy --region us-west-2 --profile <your-aws-profile> --host 127.0.0.1 --port 8787 \
  --model us.moonshotai.kimi-k3 &

P117_OUT=out-smoke-v2 /tmp/p117/venv/bin/python harness/run_matrix.py \
  --models kimi-k3.1-pro --tasks t1 --reps 1     # fumée : une exécution, ≈ 0,10–0,40 $
python3 harness/dashboard.py --out out-smoke-v2 --port 8788   # suivre en direct
/tmp/p117/venv/bin/python harness/run_matrix.py --reps 3      # dix étiquettes, matrice de 180
/tmp/p117/venv/bin/python harness/summarize.py                # agréger les résultats
```

Prérequis complets (profil AWS, accès aux modèles Bedrock, proxy) et dépannage :
[docs/USERGUIDE.fr.md](docs/USERGUIDE.fr.md).

## Tableau de bord en temps réel

![Tableau de bord à dix colonnes avec Amazon Ergo, GLM 5.4 en efforts max et low et GPT-6.3 Astra en efforts low, medium et max](docs/assets/dashboard.png)

`harness/dashboard.py` offre une vue en lecture seule de la progression, des
taux de réussite et des coûts par modèle, du statut de chaque répétition, des
appels en vol et des événements de cycle de vie. Lancez-le dans un second
terminal :

```bash
python3 harness/dashboard.py --out out-with-gpt63 --port 8788
# ouvrir http://127.0.0.1:8788
```

`--out` doit pointer sur le répertoire `P117_OUT` du runner. La page se
rafraîchit toutes les deux secondes. Image : [`out-with-gpt63/`](out-with-gpt63/REPORT.md),
le jeu enregistré live + Ergo + GLM 5.4 fusionné avec les trois sessions GPT-6.3
Astra sans aucun appel de modèle (180 exécutions, 151 réussies, 82,06 $ au tarif
public), avec une carte et une colonne de matrice par étiquette. La vue à sept
colonnes reste disponible avec `--out out-with-glm54` et la vue à cinq modèles
avec `--out out-with-ergo`.

## Notes de sécurité

- **Aucun identifiant dans ce dépôt.** L'authentification AWS a lieu à
  l'exécution via votre profil AWS CLI local et le proxy SigV4 local ; le
  harnais n'écrit jamais d'identifiants sur le disque. Ne commettez jamais de
  fichiers `.env`, de fichiers d'identifiants ou de jetons.
- **Le code généré par LLM s'exécute sur votre machine.** Exécuter du code
  écrit par un modèle (via pytest) est l'objet même de ce benchmark, et il
  n'est **pas** mis en bac à sable : ne l'exécutez que dans un environnement
  dédié, hors production, avec des identifiants AWS à moindre privilège. Le
  confinement de l'espace de travail limite les *outils* de l'agent, pas le
  code Python exécuté par pytest.
- **Données synthétiques uniquement.** `taskrepo/` et toutes les fixtures sont
  fictifs ; aucune donnée patient réelle, aucun système de production.
- **Signalement :** utilisez GitHub Security Advisories pour les vulnérabilités.

## Limites

Il s'agit de six travaux Python plus difficiles mais toujours bien spécifiés
dans un même dépôt, et non d'ingénierie logicielle de longue haleine. Trois
exécutions par travail peuvent révéler un grand écart de fiabilité mais ne
permettent pas de classer de façon fiable des modèles à une exécution d'écart.
La même invite et le même ensemble d'outils ne favorisent aucun harnais d'agent
propre à un fournisseur ; l'agent de codage d'un fournisseur peut se comporter
différemment. GLM 5.3 et GLM 5.4 sont soumis à une porte d'éligibilité
entreprise et à un routage inter-région uniquement ; le résultat de GLM 5.4
dépend fortement du réglage d'effort de raisonnement. GPT-6.3 Astra n'accepte
les outils de fonction que via l'API Responses de Bedrock, si bien que son format
d'échange diffère de celui de tous les autres modèles ; ses éléments de
raisonnement ne sont jamais rejoués (la même règle de parité d'historique que
pour tous les modèles, contraire à la recommandation d'OpenAI), et chacun de ses
réglages d'effort repose sur une seule session de 18 exécutions. Les travaux, les
tests cachés et le noteur sont l'œuvre d'un seul auteur.

