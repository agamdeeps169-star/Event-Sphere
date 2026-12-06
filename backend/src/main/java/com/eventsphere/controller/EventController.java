package com.eventsphere.controller;

import org.springframework.web.bind.annotation.*;
import java.time.Instant;
import java.util.List;
import java.util.Map;
import java.util.UUID;

/**
 * REST API endpoints for Event Sphere client and organizer/admin workflows.
 */
@RestController
@RequestMapping("/api")
public class EventController {

    @GetMapping("/health")
    public Map<String, Object> health() {
        return Map.of("service", "event-sphere-api", "status", "ok", "timestamp", Instant.now().toString());
    }

    @GetMapping("/events")
    public List<Map<String, Object>> listEvents() {
        return List.of(
            Map.of("code", "E1", "name", "AI & ML Hackathon", "category", "Technical", "date", "2026-12-10", "seatsLeft", 18),
            Map.of("code", "E2", "name", "Cloud & DevOps Bootcamp", "category", "Workshop", "date", "2026-12-12", "seatsLeft", 12),
            Map.of("code", "E3", "name", "Robotics & IoT Expo", "category", "Exhibition", "date", "2026-12-14", "seatsLeft", 5),
            Map.of("code", "E4", "name", "Campus Startup Pitch Fest", "category", "Entrepreneurship", "date", "2026-12-16", "seatsLeft", 10),
            Map.of("code", "E5", "name", "Annual Cultural Night", "category", "Cultural", "date", "2026-12-18", "seatsLeft", 120)
        );
    }

    @PostMapping("/events/{id}/register")
    public Map<String, Object> register(@PathVariable String id, @RequestHeader("X-User-Id") String userId) {
        String qrToken = "ES-" + id + "-" + UUID.randomUUID().toString().substring(0, 8).toUpperCase();
        return Map.of(
            "eventId", id,
            "userId", userId,
            "qrToken", qrToken,
            "status", "CONFIRMED"
        );
    }
}
