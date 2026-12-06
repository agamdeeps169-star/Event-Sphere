package com.eventsphere.engine;

import java.util.ArrayList;
import java.util.Collection;
import java.util.List;
import java.util.Map;

/**
 * Pure, deterministic three-valued eligibility and schedule-clash engine for Event Sphere.
 * Evaluates user profile attributes against structured event rules without external dependencies.
 */
public final class EligibilityEngine {

    public enum Op { LTE, GTE, EQ, IN }

    public enum Result { MET, NOT_MET, MISSING }

    public enum Status { ELIGIBLE, POTENTIAL, NOT_ELIGIBLE }

    public record Rule(String field, Op op, Object value, String label) {}

    public record EventSpec(String code, String name, List<Rule> rules) {}

    public record EvaluationOutcome(Status status, List<Result> ruleResults) {}

    private EligibilityEngine() {}

    public static Result check(Rule rule, Map<String, Object> profile) {
        Object value = profile.get(rule.field());
        if (value == null) {
            return Result.MISSING;
        }
        boolean ok = switch (rule.op()) {
            case LTE -> ((Number) value).doubleValue() <= ((Number) rule.value()).doubleValue();
            case GTE -> ((Number) value).doubleValue() >= ((Number) rule.value()).doubleValue();
            case EQ -> value.equals(rule.value());
            case IN -> ((Collection<?>) rule.value()).contains(value);
        };
        return ok ? Result.MET : Result.NOT_MET;
    }

    public static EvaluationOutcome evaluate(EventSpec event, Map<String, Object> profile) {
        boolean unmet = false;
        boolean missing = false;
        List<Result> detail = new ArrayList<>(event.rules().size());
        for (Rule r : event.rules()) {
            Result res = check(r, profile);
            detail.add(res);
            if (res == Result.NOT_MET) {
                unmet = true;
            } else if (res == Result.MISSING) {
                missing = true;
            }
        }
        if (unmet) {
            return new EvaluationOutcome(Status.NOT_ELIGIBLE, detail);
        }
        return new EvaluationOutcome(missing ? Status.POTENTIAL : Status.ELIGIBLE, detail);
    }
}
