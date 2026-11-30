# 003 — Modèles de décision ou LLM ?

> **Statut :** cadrage (proposition du 2026-11-19 : le protocole n'est pas figé, aucun run)
> **Domaines :** [`droit-consommation`](../../domains/droit-consommation/README.md)
> **Spec de notation :** étape 1 : [`withdrawal-decision/v1`](../../evals/spec/withdrawal-decision/v1/SPEC.md) (brouillon) ; étape 2 : à créer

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
| Articles codés | L221-18 (champ, point de départ), L221-19 (calcul), L221-20 (prolongation), L221-28 (exclusions, sauf le 8°) ; L221-1, I et II (contrat à distance, hors établissement, biens et services) ; L221-4 (eau, gaz, électricité, contenu numérique) |
| Article porté par un fait | L221-5, 7° : on sait seulement si l'information sur la rétractation a été donnée, pas si son contenu est conforme |
| Hors périmètre | L221-2 et L221-3 : le générateur ne produit que des contrats entre un professionnel et un consommateur, que L221-2 n'exclut pas. L221-28, 8° (réparation urgente), dont l'issue partielle n'entre pas dans les quatre sorties. L221-1, III (contenu numérique payé en données personnelles). L221-21 à L221-27 : modalités et effets de la rétractation, pas la décision |
| Source | `domains/droit-consommation/data/v1/articles.jsonl`, articles en vigueur au 13/07/2025 |

Le calcul du délai est fait par les règles, pas par un modèle. Le calendrier des jours fériés est donc une entrée des règles seulement, et aucun des deux bras n'a à le connaître.

**Schéma des faits** (fixé le 2026-11-19). Il s'écrit en quatre blocs, dans l'ordre où les règles s'en servent : le champ, le point de départ et le calcul du délai, la prolongation, les exclusions. Il est commun aux deux bras et suit quatre principes (tranchés le 2026-11-19) :

1. **Des faits élémentaires.** Un fait décrit ce qui s'est passé, jamais une conclusion juridique (« hors établissement », « exclu ») : c'est aux règles de la tirer.
2. **Chaque fait fermé se pose en question de l'API.** Un booléen devient une question `noul`, une énumération une question `choice`. Les dates ne sont lues par aucun des deux bras : elles viennent de l'oracle.
3. **Les faits sans objet.**
   - Un booléen est toujours posé, avec la consigne « faux si sans objet ». Les règles ne le lisent que sous sa condition.
   - Une énumération qui peut être sans objet a une option `not_applicable`.
   - Les deux bras suivent la même convention.
4. **Le seuil d'un `noul` est fixé une fois pour toutes :** une probabilité de 0,5 ou plus vaut « vrai ». Il ne fait pas partie de l'itération.

**Bloc 1 — Le champ** (tranché le 2026-11-19)

| Fait | Type | Valeurs et sens | Article |
|---|---|---|---|
| `conclusion_mode` | `choice` | `remote` : sans présence physique simultanée, par des techniques de communication à distance seulement, jusqu'à la conclusion. `in_person` : les deux parties sont présentes | L221-1, I, 1° et 2° |
| `conclusion_place` | `choice` | `professional_premises` : le lieu où le professionnel exerce d'habitude. `elsewhere` : domicile, lieu de travail, voie publique… `not_applicable` : contrat à distance | L221-1, I, 2° a |
| `after_phone_solicitation` | `noul` | Le professionnel a appelé le consommateur, et le contrat a été conclu à la suite de cet appel | L221-18, al. 1 |
| `solicited_elsewhere_just_before` | `noul` | Juste avant la conclusion, le consommateur a été sollicité personnellement, en présence physique des deux parties, hors des locaux du professionnel | L221-1, I, 2° b |
| `during_sales_excursion` | `noul` | Le contrat a été conclu pendant une excursion organisée par le professionnel pour vendre | L221-1, I, 2° c |
| `contract_object` | `choice` | `goods`. `service`. `goods_with_service` : un bien avec un service associé, livraison comprise. `utility` : eau, gaz ou électricité non conditionnés, ou chauffage urbain. `digital_content` : contenu numérique sans support matériel | L221-1, II ; L221-4 |

- `goods_with_service` est une option à part. L221-1, II assimile ce contrat à une vente, mais l'assimiler est une conclusion, que les règles doivent tirer. Il en va de même pour le gaz en bouteille : c'est un `goods`, parce qu'il est conditionné. Les cas proches de la frontière testent la lecture.
- Le « système organisé de vente à distance » (L221-1, I, 1°) n'a pas de fait. Le générateur ne produit que des contrats à distance conclus dans un système organisé : site marchand, vente par catalogue, centre d'appels.

**Bloc 2 — Le point de départ et le calcul du délai** (tranché le 2026-11-19)

| Fait | Type | Valeurs et sens | Article |
|---|---|---|---|
| `delivery_pattern` | `choice` | `single` : un seul envoi. `multiple_separate` : plusieurs biens livrés séparément, ou un bien en lots ou en pièces livrés de façon échelonnée. `regular_supply` : livraison régulière de biens pendant une période définie. `not_applicable` : pas de bien | L221-18, al. 3 et 4 |
| `conclusion_date` | date, fournie par l'oracle | Jour de la conclusion du contrat | L221-18, 1° |
| `receipt_dates` | liste de dates, fournie par l'oracle | Les réceptions, par le consommateur ou par un tiers qu'il a désigné, autre que le transporteur | L221-18, 2° |
| `withdrawal_date` | date, fournie par l'oracle | La date D, à laquelle le consommateur veut se rétracter | — |

- **Des dates sans ambiguïté.** Les dates viennent de l'oracle : un piège sur une date ne mesurerait rien. Le générateur rédige donc les dates clairement, pour que le cas reste lisible, et les cas difficiles portent sur les faits fermés.
- **Demande faite avant le début du délai.** Le générateur en produit seulement pour un bien vendu hors établissement : L221-18, 2° permet alors de se rétracter dès la conclusion, et la règle donne `oui`. Il n'en produit pas pour les autres contrats, parce que le texte ne le tranche pas.
- **Le calendrier.** C'est une entrée des règles. Il contient les onze fêtes légales de L3133-1 du Code du travail, en métropole, pour les années couvertes par les dates générées. Le domaine la calcule, sans bibliothèque (`domains/droit-consommation/consommation_holidays.py`). Pâques est calculé par l'algorithme de Meeus, et ses dates sont vérifiées avec `dateutil`, indépendant de l'algorithme. Le texte de L3133-1 a été vérifié sur Légifrance le 2026-11-21 (version en vigueur depuis le 10/08/2016). Les jours « chômés » qui ne sont ni un samedi, ni un dimanche, ni un jour férié ne sont pas traités.

**Bloc 3 — La prolongation** (tranché le 2026-11-19)

| Fait | Type | Valeurs et sens | Article |
|---|---|---|---|
| `withdrawal_info_before_conclusion` | `noul` | Avant la conclusion, le professionnel a donné les conditions, le délai et les modalités de la rétractation, ainsi que le formulaire type | L221-20, al. 1 ; L221-5, 7° |
| `withdrawal_info_late_date` | date, fournie par l'oracle | Si les informations sont arrivées plus tard : le jour où le consommateur les a reçues. Vide sinon | L221-20, al. 2 |

- **Des informations complètes ou absentes.** Une information partielle, par exemple sans formulaire type, demanderait de juger si elle a été donnée « dans les conditions prévues ». Le générateur n'en produit pas.
- **Pas d'information tardive pendant le délai initial.** L221-20, al. 2 ne vise que l'information reçue pendant la prolongation. Le générateur ne produit pas d'information reçue en retard mais avant la fin du délai initial.
- **D loin des échéances prolongées.** Deux points de calcul sont discutables : le report de L221-19, 3° vaut-il pour la fin des douze mois et pour celle des quatorze jours après l'information ? Le jour de réception de l'information compte-t-il ? Dans les cas prolongés, le générateur place donc D à au moins 7 jours de l'échéance, avant ou après, pour qu'aucune de ces conventions ne change l'issue. Les D tout près de l'échéance sont réservées au délai initial.

**Bloc 4 — Les exclusions de L221-28, sauf le 8°** (tranché le 2026-11-19)

*Exécution avant la fin du délai*

| Fait | Type | Valeurs et sens | Article (L221-28) |
|---|---|---|---|
| `service_fully_performed_date` | date, fournie par l'oracle | Jour où le service a été entièrement exécuté. Vide sinon | 1° |
| `performance_start_date` | date, fournie par l'oracle | Début de la fourniture du contenu numérique. Vide sinon | 13° |
| `payment_obligation` | `noul` | Le contrat oblige le consommateur à payer | 1° et 13° |
| `prior_express_consent` | `noul` | Le consommateur a donné son accord préalable et exprès pour que l'exécution commence avant la fin du délai | 1° et 13° a |
| `loss_acknowledged` | `noul` | Il a reconnu qu'il perdrait son droit de rétractation | 1° et 13° b |
| `consent_confirmation_provided` | `noul` | Le professionnel lui a confirmé cet accord (L221-13, al. 2) | 13° c |

*Nature du bien ou du service*

| Fait | Type | Valeurs et sens | Article (L221-28) |
|---|---|---|---|
| `price_fluctuation` | `choice` | Le prix dépend de fluctuations que le professionnel ne contrôle pas. `none` : non. `financial_market` : sur un marché financier. `other_market` : sur un autre marché | 2° et 7° |
| `made_to_spec_or_personalized` | `noul` | Bien confectionné selon les spécifications du consommateur, ou nettement personnalisé | 3° |
| `perishable` | `noul` | Bien qui se détériore ou se périme rapidement | 4° |
| `hygiene_sealed` | `noul` | Bien scellé qui ne peut pas être renvoyé, une fois ouvert, pour des raisons d'hygiène ou de santé | 5° |
| `sealed_media_or_software` | `noul` | Enregistrement audio ou vidéo, ou logiciel, livré scellé | 9° |
| `unsealed_by_consumer` | `noul` | Le consommateur a descellé le bien après la livraison | 5° et 9° |
| `inseparably_mixed` | `noul` | Après la livraison, le bien a été mélangé de manière indissociable avec d'autres articles | 6° |
| `alcoholic_beverage` | `noul` | Boisson alcoolisée | 7° |
| `delivery_deferred_over_30_days` | `noul` | Livraison différée de plus de trente jours après la conclusion | 7° |
| `press_publication` | `choice` | `single_issue` : journal, périodique ou magazine à l'unité. `subscription` : abonnement à cette publication. `not_applicable` : pas de presse | 10° |
| `public_auction` | `noul` | Contrat conclu lors d'une enchère publique | 11° |
| `service_category` | `choice` | `accommodation` (hébergement non résidentiel), `goods_transport`, `car_rental`, `catering`, `leisure`, `other`, `not_applicable` (pas un service) | 12° |
| `fixed_date_or_period` | `noul` | Le service doit être fourni à une date ou pendant une période déterminée | 12° |

- **L'exécution passe par des dates.** Les règles comparent les dates d'exécution à D et à la fin du délai. Un `noul` « exécuté avant D ? » ferait faire au modèle une comparaison de dates.
- **Des cas sans jugement.** « Nettement personnalisés », « rapidement », « raisons d'hygiène », « enchère publique » : le générateur ne produit que des cas tranchés. Il ne produit pas de vente sur une plateforme d'enchères en ligne, dont le statut d'enchère publique n'est pas dit par le texte du corpus.
- **Un seul statut par contrat.** Tous les biens d'un même contrat sont exclus, ou aucun ne l'est. Une issue partielle n'entre pas dans les quatre sorties.

**Ordre des « non ».** Quand plusieurs s'appliquent, le premier dans cet ordre l'emporte (tranché le 2026-11-19) : `non : hors champ`, puis `non : exclusion`, puis `non : délai expiré`. Le champ conditionne l'existence du droit. Une exclusion empêche de l'exercer, quel que soit le délai.

**Bilan du schéma.** Il compte 25 faits fermés (6 + 1 + 1 + 17), posés en un seul appel au modèle de décision, et 6 dates fournies par l'oracle.

**Les dates viennent de l'oracle (tranché le 2026-11-19 et le 2026-11-20).** L'API Decisions ne rend que des probabilités, des choix, des scores et des zones d'image : elle ne sait pas rendre une date. Le générateur connaît les vraies dates, puisqu'il les a tirées, et les règles les reçoivent directement. Aucun des deux bras ne les lit : la baseline et la variante ne lisent que les 25 faits fermés. Le levier est ainsi isolé, et aucune erreur de date ne vient bruiter les deux bras. La contrepartie : le verdict porte sur la lecture des faits fermés, pas sur une chaîne complète.

Deux options ont été écartées :
- **un extracteur LLM partagé :** une date fausse rendrait la décision fausse dans les deux bras, ce qui dilue l'écart sans rien dire du levier ;
- **le LLM de chaque paire :** les dates du bras « modèle de décision » changeraient d'une paire à l'autre.

### Étape 2 — « Cette clause relève-t-elle de la liste noire, de la liste grise, ou d'aucune des deux ? »

| Élément | Valeur |
|---|---|
| Entrée | Une courte fiche du contrat (type, durée déterminée ou indéterminée), puis une clause de ce contrat, rédigée en langage naturel. La fiche est la même pour les deux bras |
| Sortie | `noire` (R212-1, 12 cas, abusive de manière irréfragable), `grise` (R212-2, 10 cas, présumée abusive sauf preuve contraire), `aucune` |
| Articles codés | R212-1, R212-2 ; R212-4, al. 3 (modification du prix d'un contrat à durée indéterminée, avec un préavis raisonnable et la faculté de résilier) et al. 4 (modification liée à l'évolution technique, sans hausse de prix ni perte de qualité) ; L212-1 pour le cadre |
| Hors périmètre | R212-3, et R212-4, al. 1 et 2 : le générateur ne produit ni services financiers, ni produits au prix indexé sur un cours, ni devises. Leurs conditions (« motif légitime », « dans les meilleurs délais ») demandent un jugement |
| Source | `domains/droit-consommation/data/v1/articles.jsonl`, articles en vigueur au 13/07/2025 |

`aucune` veut dire « hors des deux listes », pas « non abusive » : une clause hors liste peut encore être abusive au sens général de L212-1, qui demande un jugement. L'expérience ne le tranche pas.

**Les exceptions de R212-4, al. 3 et 4** (tranché le 2026-11-20). Une clause couverte par l'une d'elles n'est plus dans les listes : son issue est `aucune`. Ces clauses sont courantes, par exemple un abonnement dont le prix peut évoluer après un préavis. Ce sont les quasi-cas les plus réalistes de l'issue `aucune`.
- **Une convention pour « délai raisonnable » (al. 3).** Le générateur ne produit que des cas tranchés.
  - Un préavis d'au moins un mois, avec la faculté de résilier dite explicitement, vaut délai raisonnable.
  - Aucun préavis, ou aucune faculté de résilier, ne vaut pas exception.
  - Les préavis plus courts qu'un mois ne sont pas produits.

## Hypothèse

Le sens attendu et le plus petit écart qui compte sont à trancher pour chaque étape.

- **Étape 1.**
  - **H1 :** à écrire. L'index AA place les modèles de décision au niveau des LLM en classification. On peut attendre l'égalité sur les faits fermés, et une perte sur les faits qui demandent de croiser plusieurs passages du cas.
  - **H0 :** pas de différence mesurable d'exactitude de la décision.
- **Étape 2.**
  - **H1 :** à écrire. Les probabilités d'un modèle de décision sont produites par construction. Il pourrait automatiser plus de cas qu'un LLM à exactitude égale, même s'il est moins exact sans seuil. L'index AA dit pourtant ces modèles surconfiants, sur des benchmarks de connaissances.
  - **H0 :** pas de différence mesurable de couverture.
- **Plus petit écart qui compte en pratique** (tranché le 2026-11-20) :
  - **étape 1 :** 5 points d'exactitude de la décision ;
  - **étape 2 :** 10 points de couverture, soit 10 % de clauses en moins envoyées à un humain. Avec 5 points, il faudrait environ 1 100 clauses, hors de portée en relecture.

  Le verdict dit si l'IC exclut cet écart, en gain et en perte.

## Protocole

| Élément | Étape 1 | Étape 2 |
|---|---|---|
| Baseline | Un LLM extrait les faits fermés en JSON (sortie structurée), les règles décident | Un LLM classe la clause en 10 tirages à T = 1. L'issue retenue est la plus votée, et sa confiance est sa part de votes |
| Variante | Un modèle de décision répond aux faits fermés (`noul`, `choice`), les règles décident | Un modèle de décision répond à une question `choice` à trois issues |
| Ce qui change | Le lecteur des faits fermés | Le modèle qui décide, et la source de la confiance |
| Ce qui est fixé | Le cas, les faits datés, les règles, le texte des articles fourni | La clause, le texte des articles fourni |
| Contexte fourni | Les articles du périmètre, fixes, sans récupération (la récupération a été mesurée par la 002) | R212-1, R212-2 et R212-4 en entier, fixes. R212-4 est fourni en entier, sans couper les alinéas 1 et 2, pour rester fidèle au texte |
| Modèles | LLM : `mistralai/mistral-small-2603`, `mistralai/mistral-large-4-0`, et `mistralai/ministral-14b-2512` sous condition (voir point 1). Modèles de décision : `typesafe/jev-1.14`, `perplexity/pplx-decider-v1.3:free`. Un verdict par paire « modèle de décision / LLM » | Idem |
| Golden set | À créer : `domains/droit-consommation/golden/<famille>/v1`, synthétique et seedé. n_dev = 150 ; n_test ≈ 400, à recalculer | Idem, autre famille. n_dev = 200 ; n_test ≈ 280, à recalculer |
| Répétitions | k = 3. L'API Decisions ne documente ni `temperature` ni `seed` : la dispersion se mesure, elle ne se suppose pas. Le score d'un cas est la moyenne de ses k passages | k = 3. Pour le LLM, une répétition est un lot de 10 tirages, soit 30 appels par cas |
| Implémentations | À trancher | Idem |

**Faits sans objet.** Ils suivent le principe 3 du schéma, le même pour les deux bras :
- un booléen sans objet vaut `false` ;
- une énumération sans objet prend l'option `not_applicable`, par exemple pour le lieu de conclusion d'un contrat à distance.

**Refus.** La doc OpenRouter demande de traiter un refus (`{"type": "refusal"}`), une réponse absente ou un type inattendu comme « non répondu ». Ici, une réponse non rendue compte comme une erreur à l'étape 1. À l'étape 2, elle compte comme une abstention. Elle est aussi comptée à part.

**Golden sets.** Synthétiques. Un script seedé tire les cas, les règles calculent la décision attendue, puis le cas est rédigé en langage naturel et relu.
- Étape 1 : les faits sont tirés dans l'espace du schéma.
- Étape 2 : chaque clause est tirée d'un cas de R212-1 ou de R212-2, ou rédigée hors liste. Les clauses `aucune` incluent des quasi-cas, par exemple une clause de résiliation réciproque, proche du 8° de R212-1.

**Taille de l'échantillon** (tranché le 2026-11-20). MDE = (t₀,₉₇₅ + t₀,₈₀) × s_d / √n_test. Les golden sets étant synthétiques, n_test se choisit d'après le plus petit écart qui compte, et ce qui borne la taille est la relecture des cas rédigés. Le calcul se fait en approximation normale, avec une puissance de 80 %. Le α retenu est celui du test le plus strict de Holm, α/m, puisque c'est lui qui borne la puissance.

| Étape | Écart qui compte | s_d supposé | Sans correction | m = 4 | m = 6 |
|---|---|---|---|---|---|
| 1 | 5 points | 0,3 | 282 | **402** | 436 |
| 2 | 10 points | 0,4 | 125 | 179 | 194 |
| 2 | 10 points | 0,5 | 196 | **279** | 303 |

- **À l'étape 2, s_d est plus élevé.** La couverture se note 0 ou 1 par cas, et l'écart dépend de la part des clauses que les deux bras automatisent ensemble.
- **n_test est recalculé avant le gel,** quand deux valeurs sont connues : le s_d mesuré sur le `dev`, et m, que fixe la règle de Ministral 14B.
- **Pourquoi n_dev = 200 à l'étape 2 :** il faut choisir un seuil à 98 %, et 200 cas tolèrent 4 erreurs au lieu de 3.
- **Le coût en relecture** est d'environ 1 000 textes pour les deux étapes. La stratégie de relecture se fixe avec les golden sets.

**Lancer un run :** à écrire.

## Discipline d'itération

Le split `dev` sert à mettre au point les variantes, le split `test` à les juger. Trois règles empêchent de biaiser le verdict :

1. **Même effort pour chaque variante.** Budget fixé avant de commencer : N cycles d'itération sur le `dev` par variante et par étape. Un cycle, c'est une modification suivie d'un run `dev`. Côté LLM, on modifie le prompt. Côté modèle de décision, on modifie les `instructions` et les `criteria` des questions.
2. **Gel avant le run final.** Les variantes sont figées par un commit, et plus rien ne change ensuite.
3. **Un seul run sur le `test`.** On ne relance pas pour obtenir un meilleur résultat. Un run raté pour une raison technique (panne, quota dépassé) se relance en entier, et l'incident est noté dans les Limites.

**Budget d'itération :** N = 3 cycles par bras et par étape (tranché le 2026-11-20). **Étape 1 : aucun cycle utilisé (tranché le 2026-11-27).** Trois bras sur quatre sont au plafond sur le `dev` au run de départ. Travailler le seul prompt de Mistral Small aurait donné plus d'effort à un bras qu'aux autres. Les quatre bras sont donc gelés tels qu'au run de départ. Un bras est un modèle : chacun des deux LLM (trois avec Ministral 14B) et chacun des deux modèles de décision.

**Journal d'itération**, sur le `dev` uniquement :

| # | Date | Étape | Variante | Modification | Motif | Métrique principale, dev |
|---|---|---|---|---|---|---|
| 0 | 2026-11-27 | 1 | les quatre bras | Aucune : run de départ, avant tout cycle | Mesurer le point de départ, constater la règle de Ministral 14B, mesurer s_d | Small 0,907 ; Large 1,000 ; Jev 1,000 ; Decider 1,000 |

**Protocole du run final de l'étape 1** (figé le 2026-11-30, avant le commit de gel) :

| Élément | Valeur |
|---|---|
| Golden set, spec | `withdrawal-decision` v1, split `test` (400 items, graine 2027) ; spec `withdrawal-decision/v1` |
| Bras | Gelés tels qu'au run de départ, sans cycle : `mistral:mistral-small-2603`, `mistral:mistral-large-4-0` (API Mistral, température 0), `typesafe/jev-1.14`, `perplexity/pplx-decider-v1.3:free` (API Decisions d'OpenRouter) |
| Répétitions | k = 3 par item et par bras ; pᵢ est la moyenne des 3 |
| Comparaisons | Les 4 paires « modèle de décision (B) contre LLM (A) » sur `correct`, en `higher_better` |
| Famille de Holm | Les 4 comparaisons de l'étape, α = 0,05 |
| Verdict de l'étape | **Le verdict corrigé de Holm** (`verdict_holm`) ; le verdict non corrigé est publié à côté |
| Lecture | Pour chaque paire, dire si l'IC exclut une perte de 5 points, et un gain de 5 points |
| Métriques secondaires | `facts_accuracy` (comparaison appariée), `valid`, coût par décision en dollars, latence médiane |
| Analyse | `python -m exp003_decision.analysis <items.jsonl> <runs…>` (`analysis.py`, figé au gel) |
| Incident technique | Un run raté pour une raison technique se relance en entier, et l'incident est noté |
| Langfuse | Non utilisé : le Langfuse local ne répond pas. Les fichiers JSONL sont la source de vérité |

**Commit de gel :** voir `git log` (message « 003 : geler l'étape 1 avant le run final »)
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

- **Métrique principale, qui porte le verdict :** la couverture à exactitude cible (tranché le 2026-11-20).
  - **Le seuil.** Sur le `dev`, on choisit pour chaque bras le seuil de confiance le plus bas qui garde au moins 98 % d'exactitude sur les cas automatisés. Il est ensuite appliqué tel quel au `test`.
  - **Le verdict.** Il porte sur l'écart apparié de couverture sur le `test`, c'est-à-dire la part des cas automatisés, notée 0 ou 1 par cas.
  - **La garde.** Un bras tient la cible si son exactitude sur les cas automatisés du `test` est d'au moins 98 %, jugée sur le point, sans IC : un IC demanderait des centaines de cas automatisés pour être informatif. Un bras qui ne tient pas la cible est signalé dans le verdict, à côté de son écart de couverture. Un gain de couverture obtenu en ratant la cible ne se lit pas comme un gain.
- **Écartées :** l'AURC et une utilité qui pèse −49 par erreur automatisée.
  - **L'AURC** se lit moins facilement qu'une part de cas automatisés. Elle souffrirait aussi des égalités nombreuses dans la part de votes du LLM, qui ne prend que 11 valeurs.
  - **L'utilité** serait trop bruitée : sur 300 cas, une seule erreur coûte 0,16 point.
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
2. **Schéma des faits de l'étape 1, et son périmètre d'articles.** Tranché le 2026-11-19 : voir [Décisions étudiées](#décisions-étudiées). Le JSON Schema viendra avec la spec de notation.
3. **Qui extrait les faits datés à l'étape 1.** Tranché le 2026-11-20 : personne, les dates viennent de l'oracle. Voir [Décisions étudiées](#décisions-étudiées).
4. **Règles de l'étape 1.** Tranché le 2026-11-20 :
   - **une seule écriture,** par Claude, en TDD, dans le domaine `droit-consommation`, à côté du générateur. C'est une fonction Python `decide(facts, dates, holidays) -> Decision` ;
   - **un contrôle par une table de 42 cas** écrits depuis les articles, avec leurs faits et leur issue attendue ([`retractation-cas-a-la-main.md`](../../domains/droit-consommation/retractation-cas-a-la-main.md)). Claude l'a proposée, le propriétaire l'a validée sans correction le 2026-11-21 : c'est la lecture indépendante du texte. Elle couvre chaque chemin des règles au moins une fois : le champ, chaque point de départ, le report de L221-19, la prolongation, les 12 exclusions et l'ordre des « non » ;
   - **des conventions pour une fonction totale.** Les faits lus par un modèle peuvent être incohérents. Pour les cas que le texte ne tranche pas, une convention donne l'issue. Chacune est écrite et testée dans `consommation_withdrawal_rules.py`, et le golden set n'en produit pas :
     - un bien pas encore reçu, hors d'un contrat hors établissement, donne `yes` ;
     - une information tardive reçue pendant le délai initial ne prolonge rien ;
     - le report de L221-19, 3° s'applique aussi aux échéances prolongées ;
     - une exécution (1°, 13°) compte si elle a lieu au plus tard le jour D et avant la fin du délai. Le golden set évite l'égalité ;
   - **pourquoi une seule écriture suffit :** les règles calculent l'étiquette et décident dans les deux bras, donc une erreur juridique ne biaise pas le delta. Une règle qui ignorerait un fait par erreur rendrait sa mauvaise lecture invisible sur la métrique principale, mais pas sur l'exactitude par fait fermé, qui ne passe pas par les règles.
5. **Confiance du LLM à l'étape 2.** Tranché le 2026-11-20 : l'accord sur 10 tirages à T = 1.
   - **La méthode :** l'issue retenue est la plus votée. La probabilité de chaque issue est sa part de votes, ce qui donne aussi le Brier et l'ECE.
   - **Pourquoi T = 1 :** à cette température, la part de votes estime la distribution du modèle lui-même. Elle est alors comparable aux probabilités d'un modèle de décision.
   - **Les logprobs sont exclus.** L'API Mistral directe les refuse pour les trois modèles : `HTTP 400 "Logprobs are not enabled for this model"` (code 3051), sur un appel de test par modèle le 2026-11-20.
   - **La confiance déclarée est écartée.** Sa calibration n'est pas connue. Si les réponses se concentrent près de 100, aucun seuil ne sépare les bons cas des mauvais.
   - **Une égalité de votes** se départage par l'ordre `noire`, `grise`, `aucune`. Une égalité donne une part de votes de 0,5 au plus, sous tout seuil plausible : elle ne joue que sur l'exactitude sans seuil.
6. **R212-3 et R212-4.** Tranché le 2026-11-20 :
   - R212-4, al. 3 et 4 sont codés dans l'oracle ;
   - R212-3 et R212-4, al. 1 et 2, qui portent sur la finance, sortent du générateur ;
   - l'entrée comprend une fiche du contrat ;
   - un préavis d'au moins un mois vaut délai raisonnable.

   Voir [Décisions étudiées](#décisions-étudiées).
7. **Métrique principale de l'étape 2.** Tranché le 2026-11-20 : la couverture à 98 % d'exactitude, avec un seuil choisi sur le `dev` et une garde jugée sur le point. Voir [Mesures](#mesures). Choisir le seuil demande assez de cas sur le `dev` : avec 150 cas, une cible de 98 % ne tolère que 3 erreurs. C'est une contrainte pour n_dev (point 8).
8. **Plus petit écart qui compte, k, n_dev, n_test, budget N.** Tranché le 2026-11-20 :
   - plus petit écart qui compte : 5 points à l'étape 1, 10 points à l'étape 2 ;
   - n_dev : 150 et 200 ;
   - n_test : environ 400 et 280, recalculés avant le gel ;
   - k = 3 et N = 3.

   Voir [Protocole](#protocole).
9. **Familles de Holm.** Tranché le 2026-11-20 : une famille par étape, avec m = 4 comparaisons, ou 6 si Ministral 14B entre. Une famille par LLM gonflerait le risque de faux positif sur la réponse de l'étape. Une famille pour toute l'expérience serait trop stricte, puisque les deux étapes posent deux questions.
10. **Langage et client de l'API Decisions.** Tranché le 2026-11-20 :
    - **Tout en Python,** dans le paquet `exp003-decision` du workspace uv.
      - Le bras LLM passe par `pydantic-ai-slim[mistral]` et l'API Mistral directe, comme dans la 002.
      - Le client Decisions est écrit sur `httpx`, avec une authentification Bearer par `OPENROUTER_API_KEY`.
      - Le nom `exp003-rag` est déjà pris par un paquet gelé de la 002, hérité d'une ancienne numérotation. On ne le renomme pas, puisque des rapports publiés citent ce code.
    - **Les scorers des deux nouvelles specs sont délégués à Claude,** en TDD, avec une revue à la fin. Il y a un scorer JUnit et un scorer DeepEval par famille, qui passent les mêmes vecteurs de conformance.

## Résultats

Aucun run `test` à ce jour.

### Étape 1 — premier run `dev`, avant tout cycle (2026-11-27, résultats `dev`, ne portent pas le verdict)

Golden set `withdrawal-decision` v1, split `dev`, 150 items, k = 1, spec `withdrawal-decision/v1`. Runs dans `runs/2026-11-27-dev0-*`.

| Bras | `correct` | Sorties invalides | `facts_accuracy` | Coût total | Latence médiane | Faits les plus souvent faux |
|---|---|---|---|---|---|---|
| Mistral Small 2603 | 0,907 | 0 % | 0,991 | 0,135 $ (barème) | 1,4 s | `solicited_elsewhere_just_before` (11), `contract_object` (7), `delivery_pattern` (7) |
| Mistral Large 4 | 1,000 | 0 % | 0,9995 | 1,087 $ (barème) | 17,1 s | `contract_object` (1), `fixed_date_or_period` (1) |
| Jev 1.14 | 1,000 | 0 % | 0,994 | 0,041 $ (`usage.cost`) | 0,3 s | `contract_object` (11), `solicited_elsewhere_just_before` (6) |
| Decider v1.3 gratuit | 1,000 | 0 % | 0,9995 | 0 $ (gratuit) | 3,2 s, rythme du quota | `contract_object` (1), `sealed_media_or_software` (1) |

**Règle de Ministral 14B : constatée le 2026-11-27, Ministral 14B n'entre pas.** Mistral Small n'a aucune sortie invalide sur 150 lectures, sous le seuil de 5 %. La famille de Holm de l'étape 1 compte donc m = 4 comparaisons.

**Incident.**
- **Ce qui s'est passé :** au premier passage, Mistral a renvoyé 15 HTTP 503 (« upstream connect error ») sur les 150 cas de Mistral Small. Le harnais les comptait comme des lectures ratées.
- **La correction :** le lecteur LLM relance maintenant les pannes du fournisseur (commit `d9941ac`). Le run de Mistral Small a été relancé en entier.
- **Ce qui reste :** le premier passage est gardé, dans `runs/2026-11-27-dev0-mistral-small-2603-incident-503`.

**Dispersion mesurée sur le `dev`** (paires « modèle de décision / LLM », `correct`, k = 1) :

| Paire | Delta `dev` | s_d | n_test pour un MDE de 5 points (m = 4) |
|---|---|---|---|
| Jev ou Decider contre Mistral Small | +0,093 | 0,292 | 380 |
| Jev ou Decider contre Mistral Large 4 | 0,000 | 0,000 | sans objet : aucun désaccord sur le `dev` |

**Effet de plafond.** Trois bras sur quatre décident juste sur les 150 cas du `dev`. Les comparaisons à Mistral Large 4 n'ont aucune dispersion sur le `dev`. Le `test` dira si la perte de 5 points est exclue.

## Verdict

À venir.

## Limites

Limites connues dès le cadrage, à compléter après les runs :

- **Une API en alpha.** `/api/alpha/decisions` peut changer. Elle ne documente ni `temperature` ni `seed`. Les versions des modèles et la date des runs seront citées.
- **Des cas synthétiques**, rédigés à partir de faits ou de cas de liste tirés au hasard, et non des litiges ou des contrats réels.
- **Des cas sans ambiguïté.** Le générateur ne produit que des cas que le texte tranche. À l'étape 1, cela exclut les exclusions de L221-28 qui demandent un jugement, les enchères sur une plateforme en ligne, et les contrats où certains biens seulement sont exclus. L'expérience ne dit rien des cas limites.
- **Étape 1 : un système organisé supposé.** Tous les contrats à distance sont conclus dans un système organisé de vente à distance. Un contrat conclu par un simple échange de messages, hors de tout système organisé, n'est pas couvert : le classer demanderait un jugement.
- **Étape 1 : un calendrier de métropole.** Il ne contient ni les jours fériés propres à l'Alsace-Moselle, ni ceux de l'outre-mer. Un jour chômé qui n'est ni un samedi, ni un dimanche, ni un jour férié de la liste n'est pas traité.
- **Étape 1 : une prolongation simplifiée.** Pas d'information partielle, pas d'information tardive reçue pendant le délai initial, et des dates D loin des échéances prolongées. Le calcul exact de ces échéances n'est donc pas mis à l'épreuve.
- **Étape 1 : des règles écrites une fois.** Une lecture erronée du texte, commune aux règles et à la table de cas relue, ne serait attrapée par personne. Elle ne biaiserait pas le delta, mais l'exactitude absolue ne vaut que pour les règles telles qu'elles sont écrites.
- **Étape 1 : des dates fournies par l'oracle.** Le verdict porte sur la lecture des 25 faits fermés, pas sur une chaîne complète. En production, il faudrait aussi un extracteur de dates. Le coût et la latence mesurés n'incluent pas la lecture des dates.
- **Étape 2 : « aucune » n'est pas « non abusive ».** Le critère général de L212-1 n'est pas jugé.
- **Étape 2 : ni finance, ni préavis court.** Le générateur ne produit pas de clauses de services financiers, de produits indexés ou de devises (R212-3, R212-4, al. 1 et 2). Il ne produit pas non plus de préavis de moins d'un mois : la convention d'un mois pour « délai raisonnable » n'est pas mise à l'épreuve.
- **Decider sur une version gratuite.** Trois conséquences :
  - **son coût n'est pas mesuré :** `usage.cost` vaut 0, et il n'existe pas de tarif payant de v1.3 pour le reconstituer ;
  - **sa latence peut ne pas représenter une version payante :** la priorité de service d'un endpoint gratuit n'est pas vérifiée ;
  - **ses quotas étalent les runs :** OpenRouter limite les modèles `:free` à 20 requêtes par minute, et à 1 000 par jour à partir de 10 $ de crédits achetés, 50 en dessous ([limites](https://openrouter.ai/docs/api/reference/limits), vérifié le 2026-11-19).
- **Étape 2 : un budget de calcul inégal.** Le LLM reçoit 10 appels par cas, le modèle de décision un seul. Le coût et la latence publiés le montrent.
- **Étape 2 : une confiance grossière pour le LLM.** Sur 10 tirages, la part de votes ne prend que des multiples de 0,1. Le seuil du LLM se choisit donc parmi peu de valeurs, alors que celui du modèle de décision est continu.
- **Étape 1 : un effet de plafond.** Au run de départ, Mistral Large 4, Jev et Decider décident juste sur les 150 cas du `dev`. Le golden set n'a pas été rendu plus difficile au vu de ces résultats (tranché le 2026-11-27) : régler la difficulté du `test` d'après le `dev` reviendrait à choisir l'écart à mesurer. Le verdict vaut pour des cas que le texte tranche. Face à Mistral Large 4, il dira si l'IC exclut une perte de 5 points, pas si un bras dépasse l'autre.
- **Une asymétrie de facturation.** Les modèles de décision ne facturent que l'entrée, ou presque ; les LLM facturent entrée et sortie.
- **Le français des modèles de décision : non vérifié** au 2026-11-19. L'index AA ne couvre que l'anglais.
- **La taille de contexte : vérifiée le 2026-11-19** (`context_length` de l'API des modèles). Elle va de 8 192 tokens (`jaredpalmer/kev-4b`) à 1 050 000 (`openai/gpt-6-luna-decisions`). Elle est de 262 144 pour Jev 1.14 et pour Decider v1.2. La taille des articles fournis, en tokens, n'est pas encore mesurée.
- **Le texte seul.** Les articles du corpus sont en vigueur au 13/07/2025, sans jurisprudence, sans les recommandations de la Commission des clauses abusives, et sans les directives européennes.
