package com.eventsphere.service;

import com.eventsphere.engine.EligibilityEngine;
import java.util.Map;
import java.util.stream.Collectors;

/**
 * Grounded prompt builder for the Gemini API.
 * Only verified event facts, deterministic rule results, and minimal non-sensitive profile fields are sent.
 */
public class AiExplanationService {

    public String buildPrompt(
            String eventName,
            String eventDate,
            String venue,
            String sourceUrl,
            String lastVerified,
            EligibilityEngine.EventSpec spec,
            EligibilityEngine.EvaluationOutcome outcome,
            Map<String, Object> minimalProfile) {

        StringBuilder rulesSummary = new StringBuilder();
        for (int i = 0; i < spec.rules().size(); i++) {
            rulesSummary.append("- ")
                .append(spec.rules().get(i).label())
                .append(": ")
                .append(outcome.ruleResults().get(i))
                .append("\n");
        }

        String profileText = minimalProfile.entrySet().stream()
            .map(e -> e.getKey() + "=" + e.getValue())
            .collect(Collectors.joining(", "));

        return """
            SYSTEM: Explain event eligibility and fit in simple language.
            Use ONLY the verified context below. If information is missing, say so.
            Never invent dates, fees, or seat availability, and never guarantee selection.
            Always end with the official source URL and last verified date.

            CONTEXT:
            Event: %s | Date: %s | Venue: %s
            Engine Status: %s
            Rule Breakdown:
            %s
            Minimal Profile: %s
            Official Source: %s (Last Verified: %s)

            USER: Why does this event match my profile and what do I need to register?
            """.formatted(eventName, eventDate, venue, outcome.status(), rulesSummary, profileText, sourceUrl, lastVerified);
    }
}
