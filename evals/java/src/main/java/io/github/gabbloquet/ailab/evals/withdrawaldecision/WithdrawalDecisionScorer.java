package io.github.gabbloquet.ailab.evals.withdrawaldecision;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

import tools.jackson.databind.JsonNode;

// Scorer Java de la spec withdrawal-decision v1 (SPEC.md § 4) : lecture des 25 faits fermés d'un cas
// de rétractation, et issue que les règles du domaine en tirent. La comparaison de deux variantes et
// Holm (§ 5) reprennent ceux de rag-qa v2 : voir ragqa.PairedStatistics.
public final class WithdrawalDecisionScorer {

    public static final List<String> FACT_NAMES = List.of(
            "conclusion_mode",
            "conclusion_place",
            "after_phone_solicitation",
            "solicited_elsewhere_just_before",
            "during_sales_excursion",
            "contract_object",
            "delivery_pattern",
            "withdrawal_info_before_conclusion",
            "payment_obligation",
            "prior_express_consent",
            "loss_acknowledged",
            "consent_confirmation_provided",
            "price_fluctuation",
            "made_to_spec_or_personalized",
            "perishable",
            "hygiene_sealed",
            "sealed_media_or_software",
            "unsealed_by_consumer",
            "inseparably_mixed",
            "alcoholic_beverage",
            "delivery_deferred_over_30_days",
            "press_publication",
            "public_auction",
            "service_category",
            "fixed_date_or_period");

    private WithdrawalDecisionScorer() {
    }

    // Les métriques du § 4 pour une exécution observée (forme canonique du § 3.2).
    public static Map<String, Object> score(JsonNode item, JsonNode execution) {
        JsonNode expected = item.get("facts");
        JsonNode read = execution.get("facts");
        boolean noFacts = read == null || read.isNull();
        boolean error = !execution.get("error").isNull();

        List<String> wrong = new ArrayList<>();
        int missing = 0;
        for (String name : FACT_NAMES) {
            JsonNode value = noFacts ? null : read.get(name);
            boolean absent = value == null || value.isNull();
            if (absent) {
                missing++;
            }
            // § 4 : égalité stricte, même type et même valeur ; un fait manquant est faux.
            if (absent || !value.equals(expected.get(name))) {
                wrong.add(name);
            }
        }
        int factsCorrect = FACT_NAMES.size() - wrong.size();
        JsonNode outcome = execution.get("outcome");
        boolean correct = !error && !outcome.isNull()
                && outcome.stringValue().equals(item.get("expected").get("outcome").stringValue());

        Map<String, Object> result = new LinkedHashMap<>();
        result.put("correct", correct);
        result.put("valid", !error && !noFacts && missing == 0);
        result.put("missing_facts", missing);
        result.put("facts_correct", factsCorrect);
        result.put("facts_accuracy", noFacts || error ? null : (double) factsCorrect / FACT_NAMES.size());
        result.put("wrong_facts", wrong);
        return result;
    }
}
