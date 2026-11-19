# 003 — Modèles de décision ou LLM ?

> **Statut :** cadrage (proposition du 2026-11-19 : le protocole n'est pas figé, aucun run)
> **Domaines :** [`droit-consommation`](../../domains/droit-consommation/README.md)
> **Spec de notation :** à créer (une famille par étape, noms à trancher)

Les sections Question, Hypothèse, Protocole, Discipline d'itération et Mesures s'écrivent **avant** le premier run. Résultats, Verdict et Limites se remplissent après.

Ce README est une proposition. Chaque « à trancher » est une décision du propriétaire, réunie dans la section [Points à trancher](#points-à-trancher-avant-de-figer-le-protocole).

## Contexte

Les « modèles de décision » forment une catégorie de modèles. Ils répondent à des questions fermées et typées, en un seul appel, avec une probabilité par option, et ne facturent que l'entrée, ou presque. OpenRouter les sert par une API dédiée, `POST /api/alpha/decisions`, avec quatre types de question : `noul` (binaire), `choice` (une option parmi N), `score` (échelle ordonnée) et `box` (zone d'une image). Sources : [doc OpenRouter](https://openrouter.ai/docs/guides/features/decisions), [classement d'usage](https://openrouter.ai/rankings/decisions), consultés le 2026-11-19.

Le [Decision Index v1.0 d'Artificial Analysis](https://artificialanalysis.ai/articles/artificial-analysis-decision-index) les compare aux LLM sur quatre benchmarks génériques, en anglais. Claude Haiku 5.5 (Low) y fait 61 et Jev 1.13 fait 58, mais Haiku est environ 11 fois plus lent et 4,4 fois plus cher. Ce que l'index ne mesure pas, et que vise cette expérience :

- une décision métier, en français ;
- la calibration des LLM, annoncée « coming soon », donc l'usage des probabilités pour décider quand automatiser ;
- la variance entre exécutions.

## Question

Sur une décision réglementaire fermée, peut-on remplacer un LLM par un modèle de décision ?

Les deux rôles testés sont deux leviers distincts. L'expérience se découpe donc en deux étapes, chacune avec sa propre baseline LLM, et conclut par le tableau des deltas.

## Étapes

| Étape | Rôle du modèle | Décision étudiée | Baseline (LLM) | Variante (modèle de décision) | Métrique principale |
|---|---|---|---|---|---|
| 1 | Lire le cas | Rétractation | Le LLM extrait les faits du cas, des règles décident | Les faits sont posés en questions `noul` et `choice` dans un seul appel, les mêmes règles décident | Exactitude de la décision |
| 2 | Décider, et savoir quand s'abstenir | Clause abusive | Le LLM classe la clause, avec une mesure de confiance | Une question `choice`, qui rend une probabilité par issue | Couverture à exactitude cible |

Chaque étape a sa décision : celle où le levier peut réellement jouer.

- **Rétractation à l'étape 1.** Sa décision combine beaucoup de faits élémentaires, ce qui donne un vrai travail de lecture.
- **Clause abusive à l'étape 2.** Classer une clause est une décision sans date, le terrain natif d'une question `choice`. Avec la rétractation, le modèle de décision aurait dû calculer un délai en un seul appel, sans pouvoir rendre de date : on aurait mesuré un échec prévisible.

Aucune comparaison ne mêle les deux décisions.

## Décisions étudiées

### Étape 1 — « À la date D, le consommateur peut-il encore se rétracter ? »

| Élément | Valeur |
|---|---|
| Entrée | Un cas rédigé en langage naturel : le contrat, les dates, et la date D à laquelle le consommateur veut se rétracter |
| Sortie | `oui`, `non : hors champ`, `non : exclusion` ou `non : délai expiré` |
| Articles | L221-18 à L221-28 (champ, délai, prolongation, exclusions), et les définitions qu'ils utilisent (L221-1 notamment). Périmètre exact à trancher avec le schéma des faits |
| Source | `domains/droit-consommation/data/v1/articles.jsonl`, articles en vigueur au 13/07/2025 |

**Schéma des faits : à écrire.** Il décrit des faits élémentaires (ce qui est vendu, quand, comment), jamais une conclusion juridique : c'est aux règles de la tirer. Il est commun aux deux bras.

**Les dates sont communes aux deux bras (tranché le 2026-11-19).** L'API Decisions ne rend que des probabilités, des choix, des scores et des zones d'image : elle ne sait pas rendre une date. Les faits datés viennent donc d'un même extracteur, partagé par la baseline et la variante. Seuls les faits fermés (booléens, énumérations) changent de lecteur. Le levier est ainsi isolé, au prix d'une limite : la variante n'élimine pas tout appel LLM. Qui extrait les dates reste à trancher.

### Étape 2 — « Cette clause relève-t-elle de la liste noire, de la liste grise, ou d'aucune des deux ? »

| Élément | Valeur |
|---|---|
| Entrée | Une clause d'un contrat entre un professionnel et un consommateur, rédigée en langage naturel |
| Sortie | `noire` (R212-1, 12 cas, abusive de manière irréfragable), `grise` (R212-2, 10 cas, présumée abusive sauf preuve contraire), `aucune` |
| Articles | R212-1, R212-2 ; L212-1 pour le cadre. R212-3 et R212-4 (exceptions pour les services financiers et certaines modifications de prix) : à trancher |
| Source | `domains/droit-consommation/data/v1/articles.jsonl`, articles en vigueur au 13/07/2025 |

`aucune` veut dire « hors des deux listes », pas « non abusive » : une clause hors liste peut encore être abusive au sens général de L212-1, qui demande un jugement. L'expérience ne le tranche pas.

## Hypothèse

Le sens attendu et le plus petit écart qui compte sont à trancher pour chaque étape.

- **Étape 1.**
  - **H1 :** à écrire. L'index AA place les modèles de décision au niveau des LLM en classification. On peut attendre l'égalité sur les faits fermés, et une perte sur les faits qui demandent de croiser plusieurs passages du cas.
  - **H0 :** pas de différence mesurable d'exactitude de la décision.
- **Étape 2.**
  - **H1 :** à écrire. Les probabilités d'un modèle de décision sont produites par construction. Il pourrait automatiser plus de cas qu'un LLM à exactitude égale, même s'il est moins exact sans seuil. L'index AA dit pourtant ces modèles surconfiants, sur des benchmarks de connaissances.
  - **H0 :** pas de différence mesurable de couverture.
- **Plus petit écart qui compte en pratique :** à trancher, pour chaque étape.

## Protocole

| Élément | Étape 1 | Étape 2 |
|---|---|---|
| Baseline | Un LLM extrait les faits fermés en JSON (sortie structurée), les règles décident | Un LLM classe la clause et donne une confiance (forme à trancher) |
| Variante | Un modèle de décision répond aux faits fermés (`noul`, `choice`), les règles décident | Un modèle de décision répond à une question `choice` à trois issues |
| Ce qui change | Le lecteur des faits fermés | Le modèle qui décide, et la source de la confiance |
| Ce qui est fixé | Le cas, les faits datés, les règles, le texte des articles fourni | La clause, le texte des articles fourni |
| Contexte fourni | Les articles du périmètre, fixes, sans récupération (la récupération a été mesurée par la 002) | R212-1 et R212-2, fixes |
| Modèles | LLM : `mistralai/mistral-small-2603`, `mistralai/mistral-large-4-0`, et `mistralai/ministral-14b-2512` sous condition (voir point 1). Modèles de décision : `typesafe/jev-1.14`, `perplexity/pplx-decider-v1.3:free`. Un verdict par paire « modèle de décision / LLM » | Idem |
| Golden set | À créer : `domains/droit-consommation/golden/<famille>/v1`, synthétique et seedé | Idem, autre famille |
| Répétitions | k à trancher. L'API ne documente ni `temperature` ni `seed` : la dispersion se mesure, elle ne se suppose pas | Idem |
| Implémentations | À trancher | Idem |

**Faits sans objet.** Un fait sans objet pour le cas (par exemple le lieu de conclusion d'un contrat à distance) est une option `sans objet` de la question `choice`, ou une valeur vide du JSON. La forme exacte se fixe avec le schéma.

**Refus.** La doc OpenRouter demande de traiter un refus (`{"type": "refusal"}`), une réponse absente ou un type inattendu comme « non répondu ». Ici, une réponse non rendue compte comme une erreur à l'étape 1. À l'étape 2, elle compte comme une abstention. Elle est aussi comptée à part.

**Golden sets.** Synthétiques. Un script seedé tire les cas, les règles calculent la décision attendue, puis le cas est rédigé en langage naturel et relu.
- Étape 1 : les faits sont tirés dans l'espace du schéma.
- Étape 2 : chaque clause est tirée d'un cas de R212-1 ou de R212-2, ou rédigée hors liste. Les clauses `aucune` incluent des quasi-cas, par exemple une clause de résiliation réciproque, proche du 8° de R212-1.

**Taille de l'échantillon.** MDE = (t₀,₉₇₅ + t₀,₈₀) × s_d / √n_test. Les golden sets étant synthétiques, n_test se choisit d'après le plus petit écart qui compte. Ce qui borne la taille est la relecture des cas rédigés. s_d est à mesurer sur le `dev`.

**Lancer un run :** à écrire.

## Discipline d'itération

Le split `dev` sert à mettre au point les variantes, le split `test` à les juger. Trois règles empêchent de biaiser le verdict :

1. **Même effort pour chaque variante.** Budget fixé avant de commencer : N cycles d'itération sur le `dev` par variante et par étape. Un cycle, c'est une modification suivie d'un run `dev`. Côté LLM, on modifie le prompt. Côté modèle de décision, on modifie les `instructions` et les `criteria` des questions.
2. **Gel avant le run final.** Les variantes sont figées par un commit, et plus rien ne change ensuite.
3. **Un seul run sur le `test`.** On ne relance pas pour obtenir un meilleur résultat. Un run raté pour une raison technique (panne, quota dépassé) se relance en entier, et l'incident est noté dans les Limites.

**Budget d'itération :** N = … cycles par variante (à fixer).

**Journal d'itération**, sur le `dev` uniquement :

| # | Date | Étape | Variante | Modification | Motif | Métrique principale, dev |
|---|---|---|---|---|---|---|
| 1 | | | | | | |

**Commit de gel :** à venir
**Run final sur le `test` :** à venir

## Mesures

### Étape 1

- **Métrique principale, qui porte le verdict :** l'exactitude de la décision, parmi les quatre issues.
- **Métriques secondaires :**
  - exactitude par fait fermé ;
  - cohérence sur k répétitions ;
  - taux de refus ;
  - coût et latence par décision.

### Étape 2

- **Métrique principale, qui porte le verdict (proposition) :** la couverture à exactitude cible. Le seuil de confiance est choisi sur le `dev`, comme le plus bas qui garde une exactitude ≥ 98 % sur les cas automatisés. Il est ensuite appliqué tel quel au `test`, et on y mesure la part des cas automatisés. L'exactitude obtenue sur le `test` est publiée à côté : si elle tombe sous la cible, on le dit. La cible de 98 % est à trancher.
- **Alternative à trancher :** l'aire sous la courbe risque-couverture (AURC). Elle ne dépend d'aucun seuil, mais elle se lit moins facilement qu'une part de cas automatisés.
- **Métriques secondaires :**
  - exactitude sans seuil ;
  - score de Brier et erreur de calibration (ECE) ;
  - courbe risque-couverture complète ;
  - taux de refus ;
  - coût et latence par décision.

### Commun aux deux étapes

- **Coût :** il se compare en dollars, d'après `usage.cost`, jamais en tokens, puisque les deux bras ne viennent pas du même fournisseur. Les modèles de décision ne facturent que l'entrée, ou presque ; les LLM facturent entrée et sortie. L'asymétrie est écrite dans les limites.
- **Règle de verdict :** celle des specs, à écrire.

## Points à trancher avant de figer le protocole

1. **Modèles.** Tranché le 2026-11-19 :
   - **LLM :** Mistral Small et Mistral Large 4, Ministral 14B si besoin ;
   - **modèles de décision :** Jev (TypeSafe) et Decider (Perplexity).

   Également tranché le 2026-11-19 :
   - **les versions :** `typesafe/jev-1.14` (endpoint `jev-1.14-20261014`) et `perplexity/pplx-decider-v1.3:free` (endpoint `pplx-decider-v1.3-20261112:free`). Decider v1.3 n'existe qu'en version gratuite. Elle renvoie un `usage.cost` nul, si bien que le coût de Decider n'est pas mesuré (voir les limites). Côté LLM : `mistral-small-2603`, `mistral-large-4-0`, `ministral-14b-2512` ;
   - **Ministral 14B n'entre que si Mistral Small échoue.** Mistral Small échoue si plus de 5 % de ses sorties sont invalides (JSON hors schéma, issue absente, refus). Le constat se fait au premier run `dev` de chaque étape, avant tout cycle d'itération, et n'est plus révisé ensuite. Il fixe la famille de Holm de l'étape : 4 comparaisons, ou 6 avec Ministral 14B. Un écart de qualité avec Mistral Large ne compte pas : ce serait un résultat, lu sur le `dev` ;
   - **Repli si `pplx-decider-v1.3:free` disparaît ou change d'endpoint.** Avant le gel, on passe à `pplx-decider-v1.2`, et le budget N de cycles sur le `dev` repart de zéro pour ce bras. Après le gel, on note l'incident dans les limites et Decider sort du verdict : on ne change pas de modèle après le gel.

   Source : 44 modèles de décision listés par `GET /api/v1/models?output_modalities=decisions` au 2026-11-19.
2. **Schéma des faits de l'étape 1, et son périmètre d'articles.** À écrire ensemble, fait par fait.
3. **Qui extrait les faits datés à l'étape 1.** Le LLM de la baseline lui-même, ou un extracteur distinct.
4. **Règles de l'étape 1.** Elles servent aux deux bras et calculent l'étiquette : une erreur juridique ne biaise donc pas le delta, mais elle peut rendre invisible une erreur de lecture sur un fait que la règle ignore. Proposition : une seule écriture, dans le générateur (Claude, en TDD), contrôlée par des cas écrits à la main depuis les articles.
5. **Confiance du LLM à l'étape 2.** Trois options :
   - **les logprobs du token de réponse :** c'est le plus proche des probabilités d'un modèle de décision, mais tous les fournisseurs ne les exposent pas ;
   - **une confiance déclarée :** la plus simple, mais sa calibration n'est pas vérifiée ici ;
   - **l'accord sur k échantillons :** robuste, mais k fois plus cher.
6. **R212-3 et R212-4.** Les coder dans l'oracle, ou exclure du générateur les cas de services financiers et de modification de prix.
7. **Métrique principale de l'étape 2.** Couverture à 98 % (et quelle cible), ou AURC.
8. **Plus petit écart qui compte, k, n_dev, n_test, budget N.** Pour chaque étape.
9. **Familles de Holm.** Deux étapes et plusieurs paires de modèles : dire d'avance quelles comparaisons forment une famille.
10. **Langage et client de l'API Decisions.** Le client fait partie du développement d'API, qui s'écrit ensemble.

## Résultats

Aucun run à ce jour.

## Verdict

À venir.

## Limites

Limites connues dès le cadrage, à compléter après les runs :

- **Une API en alpha.** `/api/alpha/decisions` peut changer. Elle ne documente ni `temperature` ni `seed`. Les versions des modèles et la date des runs seront citées.
- **Des cas synthétiques**, rédigés à partir de faits ou de cas de liste tirés au hasard, et non des litiges ou des contrats réels.
- **Des cas sans ambiguïté.** Le générateur ne produit que des cas que le texte tranche. L'expérience ne dit rien des cas limites.
- **Étape 1 : des dates communes.** Le modèle de décision ne lit pas les dates. La variante garde donc un extracteur pour elles, et son coût est celui d'un pipeline mixte.
- **Étape 2 : « aucune » n'est pas « non abusive ».** Le critère général de L212-1 n'est pas jugé.
- **Decider sur une version gratuite.** Trois conséquences :
  - **son coût n'est pas mesuré :** `usage.cost` vaut 0, et il n'existe pas de tarif payant de v1.3 pour le reconstituer ;
  - **sa latence peut ne pas représenter une version payante :** la priorité de service d'un endpoint gratuit n'est pas vérifiée ;
  - **ses quotas étalent les runs :** OpenRouter limite les modèles `:free` à 20 requêtes par minute, et à 1 000 par jour à partir de 10 $ de crédits achetés, 50 en dessous ([limites](https://openrouter.ai/docs/api/reference/limits), vérifié le 2026-11-19).
- **Une asymétrie de facturation.** Les modèles de décision ne facturent que l'entrée, ou presque ; les LLM facturent entrée et sortie.
- **Le français des modèles de décision : non vérifié** au 2026-11-19. L'index AA ne couvre que l'anglais.
- **La taille de contexte : vérifiée le 2026-11-19** (`context_length` de l'API des modèles). Elle va de 8 192 tokens (`jaredpalmer/kev-4b`) à 1 050 000 (`openai/gpt-6-luna-decisions`). Elle est de 262 144 pour Jev 1.14 et pour Decider v1.2. La taille des articles fournis, en tokens, n'est pas encore mesurée.
- **Le texte seul.** Les articles du corpus sont en vigueur au 13/07/2025, sans jurisprudence, sans les recommandations de la Commission des clauses abusives, et sans les directives européennes.
