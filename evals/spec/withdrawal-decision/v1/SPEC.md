# Spec de notation — famille `withdrawal-decision`, v1

> **Statut : brouillon.** Cette version n'est pas encore publiée et peut donc changer. Elle sera figée dès qu'un rapport de `results/` la citera ; toute correction passera ensuite par une `v2`.

## 1. Objet

Cette spec note **la lecture d'un cas de rétractation** par un système, dans l'étape 1 de l'expérience 003. Le système lit les 25 faits fermés du texte, puis les règles du domaine (`decide`) en tirent une issue. La spec ne note ni les règles, qui sont les mêmes pour toutes les variantes, ni les dates, qui sont fournies par l'oracle.

Les scorers Java et Python l'implémentent tous les deux et doivent passer tous les vecteurs de `conformance.jsonl` (§ 7).

## 2. Vocabulaire

| Terme | Définition |
|---|---|
| **Item** | Un cas du golden set `withdrawal-decision` |
| **Variante** | Une configuration testée, par exemple un LLM ou un modèle de décision |
| **Exécution** | Une lecture d'un item par une variante, pour un modèle et une répétition donnés |
| **Faits lus** | Les 25 faits fermés rendus par la variante. Un fait non rendu (refus, réponse absente, valeur hors du schéma) est **manquant** |
| **Issue calculée** | L'issue que les règles du domaine tirent des faits lus et des dates de l'item. Elle n'existe que si aucun fait ne manque |

## 3. Entrées

### 3.1 Item du golden set

Fichier `domains/droit-consommation/golden/withdrawal-decision/vN/items.jsonl`, une ligne par item, validée par `golden.schema.json`. Le [README du golden set](../../../../domains/droit-consommation/golden/withdrawal-decision/README.md) en décrit les champs. La notation n'utilise que `id`, `split`, `facts` et `expected.outcome`.

### 3.2 Exécution observée

C'est la forme canonique, utilisée aussi par les vecteurs de conformance et les rapports. Elle est validée par `execution.schema.json` :

```json
{
  "item_id": "wd-dev-W0042",
  "variant": "jev",
  "model": "typesafe/jev-1.14",
  "repeat": 0,
  "facts": {"conclusion_mode": "remote", "perishable": null, "...": "..."},
  "outcome": null,
  "usage": {"input_tokens": 1234, "output_tokens": 0},
  "cost_usd": 0.00005,
  "latency_s": 0.42,
  "error": null
}
```

- `facts` contient les 25 clés du schéma des faits. Un fait manquant vaut `null`. Si la variante n'a rien rendu, `facts` vaut `null`.
- `outcome` est l'issue calculée par le harnais avec les règles du domaine, ou `null` si un fait manque. Le scorer ne recalcule pas l'issue : les règles font partie du système évalué, pas de la notation.
- `error` est non nul en cas d'erreur d'exécution : exception, délai dépassé, réponse illisible.
- `cost_usd` et `latency_s` peuvent être `null` quand ils ne sont pas mesurés, par exemple pour un modèle gratuit.

## 4. Métriques par exécution

On note F l'ensemble des 25 faits du schéma.

| Métrique | Définition |
|---|---|
| **`correct`** | `outcome` est égal à `expected.outcome` de l'item, et `error` est nul. **Métrique principale.** Un `outcome` nul ou une erreur valent faux |
| `valid` | `error` est nul, `facts` n'est pas nul, et aucun fait ne manque |
| `missing_facts` | Le nombre de faits manquants : 25 si `facts` est nul |
| `facts_correct` | Le nombre de faits lus égaux au fait attendu. Un fait manquant compte faux |
| `facts_accuracy` | `facts_correct` / 25. Il vaut `null` si `facts` est nul ou si `error` n'est pas nul |
| `wrong_facts` | La liste des faits lus différents du fait attendu, manquants compris, dans l'ordre du schéma |

**Égalité de deux faits.** L'égalité est stricte : même type, même valeur. Les valeurs d'énumération sont comparées exactement, sans normalisation de casse ni d'espaces : une valeur hors du schéma est un fait manquant, que le harnais marque `null` avant la notation.

**Erreur d'exécution.** `correct` et `valid` valent faux, et l'item **reste compté**. L'exclure biaiserait le résultat en faveur de la variante qui échoue. `missing_facts`, `facts_correct` et `wrong_facts` se calculent sur `facts` s'il n'est pas nul, ce qui dit ce que la variante avait lu.

**Coût et latence.** Ils ne sont pas notés : ils sont publiés en moyenne par variante. Un coût se compare en dollars, jamais en tokens, d'un fournisseur à l'autre.

## 5. Comparaison et verdict

Les règles sont celles de [`rag-qa` v2, § 8.1 et § 8.3](../../rag-qa/v2/SPEC.md#8-comparaison-et-verdict). Elles sont reprises ici sans changement :

1. **Le split `test` seul porte le verdict.** Les items `dev` sont exclus du calcul. Leurs résultats peuvent figurer dans le rapport, dans une section séparée et signalée comme telle. Les résultats détaillés des items `test` ne se consultent pas avant le run final.
2. **Comparaison d'une métrique m** (sens `higher_better` ou `lower_better`, fixé avant le run) :
   - pour chaque item, pᵢ(V) est la moyenne de m sur les k répétitions de la variante V où m n'est pas nul ;
   - on calcule la différence appariée dᵢ = pᵢ(B) − pᵢ(A) ;
   - **delta** = moyenne des dᵢ, et **IC à 95 %** = delta ± t(0,975 ; n−1) × s(d) / √n ;
   - verdict `b_better`, `b_worse` ou `inconclusive` selon les bornes et le sens.

   Si n < 2, le delta, l'IC et le verdict valent `null`.
3. **Comparaisons multiples :**
   - **p-value :** p-value bilatérale du test t apparié. Sans dispersion, elle vaut 1 si le delta est nul, 0 sinon ;
   - **ajustement :** Holm sur la famille fixée par le protocole, avec α = 0,05 sauf protocole contraire ;
   - **verdict corrigé :** `verdict_holm`.

**Critère principal :** `correct`, en `higher_better`. Le protocole de la 003 fixe une famille de Holm par étape, et dit si le verdict de l'étape est celui de la comparaison ou le verdict corrigé.

**Métriques secondaires**, publiées avec delta et IC, sans porter le verdict :
- `facts_accuracy`, en `higher_better` ;
- `valid`, en `higher_better` ;
- la part d'erreurs par fait, issue de `wrong_facts` et publiée par fait.

## 6. Taille du golden set

Ce n'est pas cette spec qui la fixe : c'est le protocole de l'expérience, par un calcul d'effet minimal détectable, comme au § 8.5 de `rag-qa` v2. On n'utilise jamais moins de 30 items `test`.

## 7. Conformance

`conformance.jsonl` contient deux types de vecteurs, un objet JSON par ligne :

- **`"kind": "execution"` :** un item (réduit aux champs notés), une exécution observée, et les métriques attendues (§ 4) ;
- **`"kind": "comparison"` :** des séries de pᵢ(A) et pᵢ(B) avec leur split, accompagnées des n, delta, bornes de l'IC, verdict et p-value attendus (§ 5). Au moins un vecteur mélange des items `dev` et `test`.

Une implémentation est conforme si elle reproduit exactement les entiers, les booléens, les chaînes, les listes et les `null`, et les nombres réels à 1e-9 près.

`covers` relie chaque vecteur aux cas à couvrir ; un test vérifie que chaque cas en a au moins un :
- **exécutions :**
  - lecture parfaite ;
  - un fait faux sans effet sur l'issue ;
  - un fait faux qui change l'issue ;
  - un fait manquant ;
  - `facts` nul ;
  - erreur d'exécution avec des faits lus ;
  - erreur d'exécution sans faits ;
  - valeur d'énumération voisine ;
  - plusieurs faits faux, dans l'ordre du schéma ;
- **comparaisons :**
  - B meilleure ;
  - B moins bonne ;
  - non concluant ;
  - items `dev` ignorés ;
  - n < 2 ;
  - sans dispersion.

## 8. Contenu d'un rapport

Chaque rapport doit citer :
- la version de cette spec et celle du golden set ;
- les modèles, leur configuration (température, nombre de tirages) et la date des runs ;
- n (items `test`), le nombre d'items `dev`, et k ;
- les lockfiles (`uv.lock`, catalogue de versions Gradle) ;
- pour chaque métrique : la valeur de A, la valeur de B, le delta, son IC et sa p-value ;
- le verdict sur `correct`, et le verdict corrigé de Holm avec la famille.
