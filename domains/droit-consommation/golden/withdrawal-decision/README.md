# Golden set `withdrawal-decision`

> **Expérience :** [003 — Modèles de décision ou LLM ?](../../../../experiments/003-modeles-de-decision-ou-llm/README.md), étape 1
> **Statut :** v1 construite le 2026-11-27 : `dev` (150 items) et `test` (400 items). Non publiée : elle le sera quand un rapport la citera.

Chaque item est un cas de consommation rédigé en français. Il raconte un contrat, puis le jour D où le consommateur demande à renoncer. Il porte la décision attendue : « à la date D, le consommateur peut-il encore se rétracter ? ». Il porte aussi les 25 faits fermés et les 6 dates dont les règles la tirent. Les cas sont synthétiques : aucun ne vient d'un litige réel.

## Format d'un item

`v1/items.jsonl`, une ligne par cas :

| Champ | Contenu |
|---|---|
| `id` | `wd-<split>-<cas>`, par exemple `wd-dev-W0042` |
| `split` | `dev` ou `test` |
| `family` | La famille de scénarios du plan : `plain`, `scope_out`, `deadline_near`, `start_variant`, `before_receipt`, `extension`, `exclusion`, `near_exclusion`, `order_conflict` |
| `exclusion` | L'article de L221-28 visé ou frôlé (`4°`, `12°`…), sinon `null` |
| `case_text` | Le texte du cas, seule entrée des modèles évalués |
| `facts` | Les 25 faits fermés (`consommation_withdrawal_facts.py` en donne le JSON Schema et les descriptions) |
| `dates` | Les 6 dates, au format ISO. Elles sont fournies par l'oracle aux règles, aucun modèle ne les lit |
| `expected` | `outcome` (`yes`, `out_of_scope`, `excluded`, `expired`) et `deadline` (le dernier jour pour se rétracter, ou `null`) |

## Construction

La chaîne tient en six scripts. Chacun est testé dans `domains/droit-consommation/tests/`.

| Étape | Script | Ce qu'il fait |
|---|---|---|
| 1. Plan | `consommation_withdrawal_plan.py` | Tire, avec une graine, les faits, les dates et la famille de chaque cas. L'issue vient toujours des règles (`consommation_withdrawal_rules.py`) : le tirage échoue si elles ne rendent pas l'issue que vise la famille |
| 2. Requêtes | `consommation_withdrawal_draft.py export` | Écrit, pour chaque cas, la liste des faits à raconter, sans l'issue |
| 3. Rédaction | `consommation_withdrawal_draft.py import` | Enregistre les textes rédigés dans la session Claude Code (Claude Opus 5.5) d'après le prompt `prompts/system.md`, avec l'empreinte du prompt |
| 4. Contrôle | `consommation_withdrawal_check.py` | Gemini 4 Carbon relit chaque texte et en extrait les 25 faits ; tout écart avec le plan signale le cas. Un repérage automatique attrape aussi les qualifications juridiques et les numéros d'article |
| 5. Relecture | `consommation_withdrawal_review.py` | Envoie chaque fichier `review/v1/<split>-<n>.md` à Gemini 4 Carbon sur Agent Platform, multi-région `eu`. Les verdicts (`ok` ou `rewrite`, un par cas) vont dans `review/v1/<split>-<n>-verdicts.jsonl` |
| 6. Build | `consommation_withdrawal_build.py` | Assemble `v1/items.jsonl` et `v1/MANIFEST.json`. Il bloque tant qu'un cas n'a pas de texte, d'extraction sans écart ou de verdict `ok` |

**Un cas signalé se réécrit, il n'est jamais retiré.** Retirer les cas que le contrôle trouve difficiles biaiserait le golden set vers les textes qu'un LLM lit facilement.

**Les modèles ne viennent d'aucune famille évaluée par la 003** (Mistral, TypeSafe, Perplexity) :
- **le rédacteur** est Claude Opus 5.5, dans la session ;
- **le contrôleur et le relecteur** sont Gemini 4 Carbon.

### Splits

| Split | Graine | Cas | État |
|---|---|---|---|
| `dev` | 2026 | 150 | Rédigé, contrôlé (aucun écart, le 2026-11-23), relu (150 `ok`, le 2026-11-27), construit |
| `test` | 2027 | 400 | Rédigé avec le même prompt et la même version du plan que le `dev`, sans cas commun avec lui. Contrôlé dans l'UE (aucun écart) et relu dans l'UE (400 `ok`), le 2026-11-27, construit |

## Ce que le contrôle a corrigé dans le schéma (dev, 2026-11-21 au 2026-11-23)

Le contrôle a fait apparaître trois faits mal définis. Il ne s'agissait pas de textes infidèles :
- **`solicited_elsewhere_just_before` :** sa description citait « chez lui ». Une vente à domicile la rendait donc vraie, alors que L221-1, I, 2° b vise le contrat conclu ailleurs que le lieu de la sollicitation ;
- **`payment_obligation` :** sa description ne disait pas qu'un achat est payant même si le texte ne le précise pas. Une tentative de le mettre à faux hors service a été annulée : un achat n'est jamais gratuit par défaut ;
- **`service_category` :** sa description ne disait pas qu'un bien avec un service associé n'a pas de catégorie de service.

Aucune issue n'a changé. Les 150 cas ont été recontrôlés avec les descriptions corrigées. Les trois biens avec service ont été recontrôlés après la dernière précision.

## Limites

- **Des cas synthétiques et sans ambiguïté.** Le plan ne produit que des cas que le texte tranche. Le [README de la 003](../../../../experiments/003-modeles-de-decision-ou-llm/README.md#limites) liste ceux qu'il écarte.
- **Un seul rédacteur.** Les textes portent le style d'un seul modèle.
- **Un contrôle et une relecture par le même modèle.** L'extraction inverse et la relecture viennent toutes deux de Gemini 4 Carbon : leurs erreurs peuvent se recouper. Aucun humain ne relit les textes.
- **Où les appels ont été traités.**
  - **La relecture** est passée par Agent Platform, multi-région `eu` (`aiplatform.eu.rep.googleapis.com`), où le traitement reste dans l'UE.
  - **L'extraction inverse du `dev`** est passée par l'API Gemini Developer (`generativelanguage.googleapis.com`), qui n'offre pas de garantie de région. **Celle du `test`** est passée par Agent Platform, multi-région `eu`.
  - **Ce qui est envoyé :** les cas sont synthétiques, et aucune donnée personnelle n'est envoyée.
- **Des textes courts.** Ils font 55 à 128 mots, avec une médiane de 73.

## Données et licence

Les articles cités viennent de `domains/droit-consommation/data/v1/` (LEGI, Licence Ouverte, articles en vigueur au 13/07/2025). Les cas sont générés par les scripts du dépôt et rédigés dans la session : ils ne reprennent aucun texte tiers.
