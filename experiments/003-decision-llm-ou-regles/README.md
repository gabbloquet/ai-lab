# 003 — Décision réglementaire : où placer le LLM ?

> **Statut :** cadrage (proposition du 2026-11-19 : le protocole n'est pas figé, aucun run)
> **Domaines :** [`droit-consommation`](../../domains/droit-consommation/README.md)
> **Spec de notation :** à créer (nouvelle famille, nom à trancher)

Les sections Question, Hypothèse, Protocole, Discipline d'itération et Mesures s'écrivent **avant** le premier run. Résultats, Verdict et Limites se remplissent après.

Ce README est une proposition. Chaque « à trancher » est une décision du propriétaire, réunie dans la section [Points à trancher](#points-à-trancher-avant-de-figer-le-protocole).

## Question

Pour une décision réglementaire dont les règles sont écrites dans un texte, où placer le LLM : le laisser décider, lui faire extraire les faits pour un moteur de règles, ou lui faire écrire les règles ?

L'expérience compare trois leviers. Elle se découpe donc en trois étapes, une par levier, et conclut par le tableau des deltas.

## Décision étudiée

**« À la date D, le consommateur peut-il encore se rétracter ? »**

| Élément | Valeur |
|---|---|
| Entrée | Un cas rédigé en langage naturel : le contrat, les dates, et la date D à laquelle le consommateur veut se rétracter |
| Sortie | `oui`, `non : hors champ`, `non : exclusion` ou `non : délai expiré`, et la date limite quand elle existe |
| Articles codés en règles | L221-18 (champ et point de départ du délai), L221-19 (calcul du délai), L221-20 (prolongation de douze mois), L221-28 (13 exclusions) |
| Articles lus pour les définitions | L221-1 (contrat à distance, contrat hors établissement), L221-4 (eau, gaz, électricité, contenu numérique), L221-5 (7° : information sur la rétractation), L221-13 (confirmation de l'accord) |
| Hors périmètre | L221-21 à L221-27 (modalités, remboursement, frais) : ce sont des conséquences de la rétractation, pas la décision. L221-2 (contrats exclus du chapitre) et L221-3 (extension à certains professionnels) : on suppose un consommateur et un contrat que L221-2 n'exclut pas |
| Source | `domains/droit-consommation/data/v1/articles.jsonl`, articles en vigueur au 13/07/2025 |

Le périmètre se limite à une décision. Coder tout le Code de la consommation demanderait des règles écrites à la main et juridiquement justes pour chaque décision : le risque d'erreur dans l'oracle grandit avec le périmètre.

## Schéma des faits

Le schéma est commun aux trois étapes. Un fait décrit ce qui s'est passé : ce qui est vendu, quand, comment, ce que le consommateur a accepté. Il ne porte jamais une conclusion juridique (« hors établissement », « exclu », « délai expiré ») : c'est aux règles de la tirer. Un fait sans objet pour le contrat reste vide.

Le JSON Schema viendra avec la spec de notation. Ce tableau en est la source : 31 faits, chacun avec l'article qui le justifie.

**Conclusion du contrat**

| Fait | Valeurs | Sens | Article |
|---|---|---|---|
| `conclusion_date` | date | Jour de la conclusion du contrat | L221-18, 1° |
| `conclusion_channel` | `remote`, `phone_solicitation`, `in_person` | `remote` : conclu sans présence physique simultanée, par des techniques de communication à distance seulement. `phone_solicitation` : conclu à la suite d'un appel du professionnel. `in_person` : conclu en présence des deux parties | L221-18, al. 1 ; L221-1, I, 1° |
| `conclusion_place` | `professional_premises`, `other_place`, vide | Pour `in_person` : le lieu où le professionnel exerce d'habitude, ou un autre lieu (domicile, lieu de travail) | L221-1, I, 2° a |
| `solicited_elsewhere_just_before` | booléen | Juste avant la conclusion, le consommateur a été sollicité en personne, hors de l'établissement du professionnel | L221-1, I, 2° b |
| `organized_excursion` | booléen | Conclu pendant une excursion organisée par le professionnel pour vendre | L221-1, I, 2° c |

**Objet et livraison**

| Fait | Valeurs | Sens | Article |
|---|---|---|---|
| `contract_kind` | `goods`, `service`, `utility`, `digital_content` | `goods` : vente de biens, y compris avec un service associé. `utility` : eau, gaz ou électricité non conditionnés, chauffage urbain. `digital_content` : contenu numérique sans support matériel | L221-18, 1° et 2° ; L221-4 ; L221-1, II |
| `delivery_pattern` | `single`, `multiple_separate`, `recurring`, vide | Pour `goods` : un seul envoi ; plusieurs biens, lots ou pièces livrés séparément ; livraison régulière pendant une période définie | L221-18, deux derniers alinéas |
| `receipt_dates` | liste de dates | Réceptions par le consommateur, ou par un tiers qu'il a désigné, autre que le transporteur | L221-18, 2° |

**Information sur le droit de rétractation**

| Fait | Valeurs | Sens | Article |
|---|---|---|---|
| `withdrawal_info_at_conclusion` | booléen | Les conditions, le délai, les modalités et le formulaire de rétractation ont été fournis avant la conclusion | L221-20, al. 1 ; L221-5, I, 7° |
| `withdrawal_info_date` | date, vide | Si ces informations sont arrivées plus tard : le jour où le consommateur les a reçues | L221-20, al. 2 |

**Exécution avant la fin du délai**

| Fait | Valeurs | Sens | Article |
|---|---|---|---|
| `performance_start_date` | date, vide | Début de l'exécution du service ou de la fourniture du contenu numérique | L221-28, 13° |
| `fully_performed_date` | date, vide | Jour où le service a été entièrement exécuté | L221-28, 1° |
| `payment_obligation` | booléen | Le contrat oblige le consommateur à payer | L221-28, 1° et 13° |
| `prior_express_consent` | booléen | Le consommateur a donné son accord préalable et exprès pour que l'exécution commence avant la fin du délai | L221-28, 1° et 13° a |
| `loss_acknowledged` | booléen | Il a reconnu qu'il perdrait son droit de rétractation | L221-28, 1° et 13° b |
| `consent_confirmation_provided` | booléen | Le professionnel lui a fourni la confirmation de cet accord | L221-28, 13° c ; L221-13, al. 2 |

**Nature du bien ou du service**

| Fait | Valeurs | Sens | Article (L221-28) |
|---|---|---|---|
| `price_fluctuation` | `none`, `financial_market`, `other_market` | Le prix dépend de fluctuations que le professionnel ne contrôle pas, sur un marché financier ou sur un autre marché | 2° et 7° |
| `made_to_order_or_personalized` | booléen | Bien confectionné selon les spécifications du consommateur, ou nettement personnalisé | 3° |
| `perishable` | booléen | Bien qui se détériore ou se périme rapidement | 4° |
| `hygiene_sealed` | booléen | Bien scellé, qui ne peut pas être renvoyé une fois ouvert, pour des raisons d'hygiène ou de santé | 5° |
| `sealed_recording_or_software` | booléen | Enregistrement audio ou vidéo, ou logiciel, livré scellé | 9° |
| `unsealed_after_delivery` | booléen | Le consommateur a descellé le bien après la livraison | 5° et 9° |
| `inseparably_mixed` | booléen | Bien mélangé de manière indissociable avec d'autres articles après la livraison | 6° |
| `alcoholic_beverage` | booléen | Boisson alcoolisée | 7° |
| `delivery_deferred_over_30_days` | booléen | Livraison différée de plus de trente jours | 7° |
| `press_publication` | booléen | Journal, périodique ou magazine | 10° |
| `subscription` | booléen | Contrat d'abonnement à cette publication | 10° |
| `public_auction` | booléen | Contrat conclu lors d'une enchère publique | 11° |
| `service_category` | `accommodation`, `goods_transport`, `car_rental`, `catering`, `leisure`, `other`, vide | Pour `service`. `accommodation` : hébergement autre que résidentiel | 12° |
| `fixed_date_or_period` | booléen | Le service doit être fourni à une date ou à une période déterminée | 12° |

**Demande**

| Fait | Valeurs | Sens | Article |
|---|---|---|---|
| `withdrawal_date` | date | La date D, à laquelle le consommateur veut se rétracter | L221-21 |

**Sortie**

| Champ | Valeurs | Sens |
|---|---|---|
| `decision` | `oui`, `non : hors champ`, `non : exclusion`, `non : délai expiré` | Quand plusieurs « non » s'appliquent, le premier dans cet ordre l'emporte |
| `deadline` | date, vide | Dernier jour pour se rétracter. Rendu pour `oui` et `non : délai expiré`, vide sinon |

**Cas que le générateur ne produit pas.** Le texte ne les tranche pas, ou leur issue n'entre pas dans les quatre sorties :

- l'exclusion 8° de L221-28 (réparation urgente), qui ne vaut que dans la limite des pièces et travaux strictement nécessaires ;
- une demande faite avant que le délai ait commencé, par exemple avant la réception du bien. L221-18 ne le permet expressément que pour les contrats hors établissement ;
- des informations sur la rétractation fournies en retard, mais avant la fin du délai initial : L221-20 ne vise que la prolongation ;
- un contrat négocié en personne puis conclu à distance, ou conclu dans un lieu dont le statut se discute (foire, salon) ;
- un jour « chômé » qui ne serait ni un samedi, ni un dimanche, ni un jour férié.

## Étapes

| Étape | Levier | Baseline gelée | Variante |
|---|---|---|---|
| 1 | Qui décide | Le LLM seul, avec les articles en contexte | Le LLM extrait les faits, des règles écrites à la main décident |
| 2 | Comment les règles sont appelées | Étape 1 : enchaînement fixe, extraction puis règles | Les mêmes règles en outil MCP, que le LLM choisit d'appeler |
| 3 | Qui écrit les règles | Étape 1 : règles écrites à la main | Une table de décision écrite par le LLM, gelée, puis exécutée sans LLM |

Les étapes 2 et 3 se jugent contre la variante de l'étape 1, et non contre le LLM seul : sinon chacune mêlerait deux leviers. La comparaison au LLM seul reste possible en comparaison secondaire, à déclarer avant le run.

## Hypothèse

Les hypothèses ci-dessous sont des propositions. Le sens attendu et le plus petit écart qui compte sont à trancher.

- **Étape 1.**
  - **H1 :** l'extraction suivie des règles décide plus juste que le LLM seul.
  - **H0 :** pas de différence mesurable.
- **Étape 2.**
  - **H1 :** à écrire. L'outil MCP n'ajoute pas de règle : on attend au mieux l'égalité avec l'étape 1, et une perte si le LLM n'appelle pas l'outil ou lui passe de mauvais faits. La question est donc de savoir si la perte dépasse le plus petit écart qui compte.
  - **H0 :** pas de différence mesurable.
- **Étape 3.**
  - **H1 :** à écrire. Les règles écrites à la main servent d'oracle : la table du LLM ne peut pas faire mieux sur le contenu des règles. La question est la même qu'à l'étape 2 : combien perd-on ? Le gain attendu est ailleurs, dans le temps d'écriture des règles, qui n'est pas mesuré ici.
  - **H0 :** pas de différence mesurable.
- **Plus petit écart qui compte en pratique :** 5 points d'exactitude de la décision, pour les trois étapes (tranché le 2026-11-19). Aux étapes 2 et 3, où l'on attend une perte, le verdict dit si l'IC exclut une perte de 5 points.

## Protocole

| Élément | Valeur |
|---|---|
| Baseline et variante | Voir [Étapes](#étapes) |
| Ce qui change | Un levier par étape |
| Contexte donné au LLM | Les 12 articles L221-18 à L221-28 (dont L221-26-1), fixes, sans récupération. Chercher dans tout le code ajouterait un levier de récupération, déjà mesuré par la 002 |
| Schéma des faits | Voir [Schéma des faits](#schéma-des-faits). Fixé avant l'étape 1 et commun aux trois étapes. Si le LLM de l'étape 3 choisissait son schéma, l'extraction changerait aussi et le levier ne serait plus isolé |
| Ce qui est fixé | Modèle, prompt système, température, nombre maximal d'étapes : à écrire |
| Modèles | À trancher (un verdict par modèle) |
| Golden set | À créer : `domains/droit-consommation/golden/<famille>/v1`. Synthétique : un script seedé tire les cas dans l'espace des faits, les règles calculent la décision attendue, puis le cas est rédigé en langage naturel et relu. n_dev et n_test à dimensionner |
| Répétitions | k à trancher. À l'étape 3, l'unité de répétition est la table générée, pas l'appel : il faut k générations pour mesurer une dispersion |
| Implémentations | À trancher (`java/`, `python/`) |

**Taille de l'échantillon.** MDE = (t₀,₉₇₅ + t₀,₈₀) × s_d / √n_test. Le golden set est synthétique : n_test se choisit d'après le plus petit écart qui compte, et non l'inverse. Ce qui borne la taille est la relecture des cas rédigés. Avec l'hypothèse s_d ≈ 0,3, à mesurer sur le `dev`, un MDE de 5 points demande environ 280 cas ; 3 points en demanderaient environ 780. n_test est à recalculer avec le s_d du `dev`, avant le gel.

**Lancer un run :** à écrire.

## Discipline d'itération

Le split `dev` sert à mettre au point les variantes, le split `test` à les juger. Trois règles empêchent de biaiser le verdict :

1. **Même effort pour chaque variante.** Budget fixé avant de commencer : N cycles d'itération sur le `dev` par variante. Un cycle, c'est une modification suivie d'un run `dev`. Aux étapes 2 et 3, la baseline compte les cycles qu'elle a reçus à l'étape 1, et le levier a droit au même nombre.
2. **Gel avant le run final.** Les variantes sont figées par un commit, et plus rien ne change ensuite.
3. **Un seul run sur le `test`.** On ne relance pas pour obtenir un meilleur résultat. Un run raté pour une raison technique (panne, quota dépassé) se relance en entier, et l'incident est noté dans les Limites.

Le golden set étant synthétique, chaque étape peut recevoir un `test` neuf, tiré avec une autre graine. À trancher : un `test` par étape, ou un seul `test` lu une fois par un run consolidé.

**Budget d'itération :** N = … cycles par variante (à fixer).

**Journal d'itération**, sur le `dev` uniquement :

| # | Date | Étape | Variante | Modification | Motif | Métrique principale, dev |
|---|---|---|---|---|---|---|
| 1 | | | | | | |

**Commit de gel :** à venir
**Run final sur le `test` :** à venir

## Mesures

- **Métrique principale, qui porte le verdict :** l'exactitude de la décision, parmi les quatre issues (tranché le 2026-11-19). La date limite n'y entre pas : la question posée est « peut-il encore se rétracter ? ». Pour que la décision mette le calcul du délai à l'épreuve, le générateur place une part des dates D à quelques jours de l'échéance, avant ou après. La part et l'écart sont à fixer avec le générateur.
- **Métriques secondaires, publiées sans porter le verdict :**
  - exactitude de la date limite ;
  - exactitude des faits extraits (étapes 1 et 2) ;
  - cohérence : sur k répétitions du même cas, la décision est-elle la même ?
  - taux d'appel de l'outil (étape 2) ;
  - coût et latence par décision, à modèle constant.
- **Règle de verdict :** celle de la spec, à écrire.

## Points à trancher avant de figer le protocole

1. **Schéma des faits.** Tranché le 2026-11-19 : des faits élémentaires que les règles combinent, et non un champ « motif d'exclusion » que le LLM qualifierait. Avec un tel champ, le LLM ferait le raisonnement juridique et les règles n'auraient presque plus rien à décider. Le [schéma](#schéma-des-faits) fixe aussi l'ordre des « non » et écarte les demandes faites avant le début du délai.
2. **Renvois hors périmètre.** Tranché le 2026-11-19 : L221-1, L221-4, L221-5 (7°) et L221-13 sont lus et portés par des faits du schéma ; L221-2 et L221-3 restent hors périmètre.
3. **Calendrier.** Tranché le 2026-11-19. L221-19 reporte l'échéance qui tombe un samedi, un dimanche ou un jour férié ou chômé. Le calendrier est une entrée de la fonction, `decide(facts, holidays)`, et le LLM seul reçoit la même liste dans son contexte. La liste reprend les onze fêtes légales de L3133-1 du Code du travail, en métropole : 1ᵉʳ janvier, lundi de Pâques, 1ᵉʳ mai, 8 mai, Ascension, lundi de Pentecôte, 14 juillet, 15 août, Toussaint, 11 novembre, 25 décembre. Source : [code.travail.gouv.fr](https://code.travail.gouv.fr/fiche-ministere-travail/les-jours-feries-et-les-ponts), page mise à jour le 03/07/2025, vérifiée le 2026-11-19. Le texte n'a pas été relu sur Légifrance. « Chômé » n'est pas traité, puisqu'il ne se définit pas sans connaître le professionnel.
4. **Métrique principale et plus petit écart qui compte.** Tranché le 2026-11-19 : l'exactitude de la décision, et 5 points pour les trois étapes. Voir [Hypothèse](#hypothèse) et [Mesures](#mesures).
5. **Modèles, k, n_dev et n_test.**
6. **Forme des règles et langage.** Tranché le 2026-11-19 : une fonction Python `decide(facts) -> Decision`, de signature fixe, écrite deux fois (oracle et règles de l'expérience), et réécrite par le LLM à l'étape 3. Le détail est dans le [plan](PLAN.md).
7. **Étape 3 : avec ou sans relecture humaine de la table.** Ce sont deux variantes différentes.
8. **Familles de Holm.** Trois étapes et plusieurs modèles : dire d'avance quelles comparaisons forment une famille.

## Résultats

Aucun run à ce jour.

## Verdict

À venir.

## Limites

Limites connues dès le cadrage, à compléter après les runs :

- **Une seule décision, dans un seul code.** Rien ne dit que le classement des leviers tient pour une autre décision.
- **Les règles écrites à la main sont aussi l'oracle.** Aux étapes 1 et 2, la variante ne peut se tromper que sur les faits : ces étapes mesurent l'extraction et l'appel d'outil, pas le contenu des règles. Une erreur juridique dans les règles compterait à tort contre le LLM seul. Seule l'étape 3 met le contenu des règles à l'épreuve.
- **Des cas sans ambiguïté.** Plusieurs exclusions de L221-28 demandent un jugement (« nettement personnalisés », « se périmer rapidement », « raisons d'hygiène »). Pour que l'oracle soit sûr, le générateur ne produit que des cas tranchés : l'expérience ne dit rien des cas limites, ni des cas listés sous « Cas que le générateur ne produit pas ».
- **Un champ d'application supposé.** L221-2 exclut treize types de contrats du chapitre, et L221-3 étend le droit à certains professionnels. Aucun des deux n'est codé : tous les cas mettent en scène un consommateur et un contrat que L221-2 n'exclut pas.
- **Un calendrier de métropole.** Les jours fériés sont les onze de L3133-1 du Code du travail, sans ceux de l'Alsace-Moselle ni de l'outre-mer. Un jour chômé qui ne serait ni un samedi, ni un dimanche, ni un jour férié de la liste n'est pas traité.
- **Le texte seul.** Les règles suivent les articles du corpus, en vigueur au 13/07/2025. Elles ne tiennent compte ni de la jurisprudence, ni des décrets, ni des directives européennes.
- **Des cas synthétiques**, rédigés à partir de faits tirés au hasard, et non des litiges réels.
- **Travaux existants : non vérifié** au 2026-11-19. La littérature sur ces comparaisons n'a pas été consultée.
