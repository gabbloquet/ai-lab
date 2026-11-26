package io.github.gabbloquet.ailab.evals.withdrawaldecision;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.within;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.UncheckedIOException;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.stream.Stream;

import org.junit.jupiter.api.Named;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.MethodSource;

import io.github.gabbloquet.ailab.evals.ragqa.Direction;
import io.github.gabbloquet.ailab.evals.ragqa.PairedScore;
import io.github.gabbloquet.ailab.evals.ragqa.PairedStatistics;
import tools.jackson.databind.JsonNode;
import tools.jackson.databind.json.JsonMapper;

// Rejoue les vecteurs de conformance de la spec withdrawal-decision v1 (SPEC.md § 7) : le scorer Java
// est conforme s'il reproduit exactement les entiers, les booléens, les chaînes, les listes et les
// null, et les réels à 1e-9 près.
class WithdrawalDecisionConformanceTest {

    private static final double TOLERANCE = 1e-9;
    private static final JsonMapper JSON = JsonMapper.builder().build();
    private static final String SPEC = "/withdrawal-decision/v1/";

    static Stream<Named<JsonNode>> execution() {
        return vectors("execution");
    }

    static Stream<Named<JsonNode>> comparison() {
        return vectors("comparison");
    }

    @ParameterizedTest
    @MethodSource("execution")
    void scoresEachExecutionLikeTheSpec(JsonNode vector) {
        Map<String, Object> result = WithdrawalDecisionScorer.score(vector.get("item"), vector.get("execution"));

        assertConforms(result, vector.get("expected"), vector.get("id").stringValue());
    }

    @ParameterizedTest
    @MethodSource("comparison")
    void comparesEachPairedSeriesLikeTheSpec(JsonNode vector) {
        List<PairedScore> pairs = new ArrayList<>();
        for (JsonNode entry : vector.get("items")) {
            pairs.add(new PairedScore(entry.get("item_id").stringValue(), entry.get("split").stringValue(),
                    entry.get("p_a").doubleValue(), entry.get("p_b").doubleValue()));
        }

        Map<String, Object> result = PairedStatistics.compare(pairs, Direction.of(vector.get("direction").stringValue()));

        assertConforms(result, vector.get("expected"), vector.get("id").stringValue());
    }

    @Test
    void factNamesFollowTheExecutionSchema() throws IOException {
        try (var stream = getClass().getResourceAsStream(SPEC + "execution.schema.json")) {
            JsonNode facts = JSON.readTree(stream).get("properties").get("facts").get("oneOf").get(1).get("properties");

            assertThat(new ArrayList<>(facts.propertyNames())).isEqualTo(WithdrawalDecisionScorer.FACT_NAMES);
        }
    }

    // Compare récursivement : mêmes clés, mêmes types, réels à TOLERANCE près.
    private static void assertConforms(Object actual, JsonNode expected, String where) {
        if (expected.isNull()) {
            assertThat(actual).as(where).isNull();
        } else if (expected.isObject()) {
            assertThat(actual).as(where).isInstanceOf(Map.class);
            Map<?, ?> map = (Map<?, ?>) actual;
            List<Object> keys = new ArrayList<>(map.keySet());
            assertThat(keys).as(where).containsExactlyInAnyOrderElementsOf(new ArrayList<>(expected.propertyNames()));
            for (String name : expected.propertyNames()) {
                assertConforms(map.get(name), expected.get(name), where + "." + name);
            }
        } else if (expected.isArray()) {
            assertThat(actual).as(where).isInstanceOf(List.class);
            List<?> list = (List<?>) actual;
            assertThat(list).as(where).hasSize(expected.size());
            for (int i = 0; i < expected.size(); i++) {
                assertConforms(list.get(i), expected.get(i), where + "[" + i + "]");
            }
        } else if (expected.isBoolean()) {
            assertThat(actual).as(where).isEqualTo(expected.booleanValue());
        } else if (expected.isString()) {
            assertThat(actual).as(where).isEqualTo(expected.stringValue());
        } else if (expected.isIntegralNumber()) {
            assertThat(actual).as(where).isEqualTo(expected.intValue());
        } else {
            assertThat(actual).as(where).isInstanceOf(Double.class);
            assertThat((Double) actual).as(where).isCloseTo(expected.doubleValue(), within(TOLERANCE));
        }
    }

    private static Stream<Named<JsonNode>> vectors(String kind) {
        var stream = WithdrawalDecisionConformanceTest.class.getResourceAsStream(SPEC + "conformance.jsonl");
        try (var reader = new BufferedReader(new InputStreamReader(stream, StandardCharsets.UTF_8))) {
            return reader.lines()
                    .filter(line -> !line.isBlank())
                    .map(JSON::readTree)
                    .filter(vector -> vector.get("kind").stringValue().equals(kind))
                    .map(vector -> Named.of(vector.get("id").stringValue(), vector))
                    .toList()
                    .stream();
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }
}
