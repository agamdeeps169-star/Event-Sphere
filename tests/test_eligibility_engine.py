import unittest
from datetime import date
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "monitor"))

from event_monitor import SourceObservation, resolve_conflict


EVENTS = [
    {
        "id": "E1",
        "name": "AI & ML Hackathon",
        "date": "2026-12-10",
        "seats_left": 18,
        "rules": [
            ("semester", "GTE", 3),
            ("semester", "LTE", 8),
            ("department", "IN", {"CSE", "CSE-AIML", "IT", "AIDS"}),
            ("seats_left", "GTE", 1),
            ("clash", "EQ", False),
        ],
    },
    {
        "id": "E2",
        "name": "Cloud & DevOps Bootcamp",
        "date": "2026-12-12",
        "seats_left": 12,
        "rules": [
            ("semester", "GTE", 3),
            ("skill_python", "EQ", True),
            ("department", "IN", {"CSE", "CSE-AIML", "IT", "ECE"}),
            ("seats_left", "GTE", 1),
        ],
    },
    {
        "id": "E3",
        "name": "Robotics & IoT Expo",
        "date": "2026-12-14",
        "seats_left": 5,
        "rules": [
            ("department", "IN", {"ECE", "ME", "CSE-AIML", "EEE"}),
            ("team_size", "LTE", 4),
            ("seats_left", "GTE", 1),
        ],
    },
    {
        "id": "E4",
        "name": "Campus Startup Pitch Fest",
        "date": "2026-12-16",
        "seats_left": 10,
        "rules": [
            ("semester", "GTE", 1),
            ("pitch_deck", "EQ", True),
            ("seats_left", "GTE", 1),
        ],
    },
    {
        "id": "E5",
        "name": "Annual Cultural Night",
        "date": "2026-12-18",
        "seats_left": 120,
        "rules": [
            ("semester", "GTE", 1),
            ("campus_id", "EQ", True),
            ("seats_left", "GTE", 1),
        ],
    },
]


def evaluate_event(profile, event):
    unmet = False
    missing = False
    details = []
    for field, op, val in event["rules"]:
        if field == "seats_left":
            v = event["seats_left"]
        elif field == "clash":
            v = event["date"] in profile.get("busy_dates", [])
        else:
            v = profile.get(field)

        if v is None:
            details.append("MISSING")
            missing = True
            continue
        if op == "LTE":
            ok = v <= val
        elif op == "GTE":
            ok = v >= val
        elif op == "EQ":
            ok = v == val
        elif op == "IN":
            ok = v in val
        else:
            raise ValueError(op)
        details.append("MET" if ok else "NOT_MET")
        if not ok:
            unmet = True

    if unmet:
        return "NOT_ELIGIBLE", details
    return ("POTENTIAL" if missing else "ELIGIBLE"), details


class EventSphereEngineTests(unittest.TestCase):
    def test_tc1_all_rules_satisfied(self):
        p1 = {
            "department": "CSE-AIML",
            "semester": 5,
            "skill_python": True,
            "team_size": 3,
            "pitch_deck": True,
            "campus_id": True,
            "busy_dates": [],
        }
        for ev in EVENTS:
            status, _ = evaluate_event(p1, ev)
            self.assertEqual(status, "ELIGIBLE")

    def test_tc2_schedule_clash_not_eligible(self):
        p2 = {"department": "CSE-AIML", "semester": 5, "busy_dates": ["2026-12-10"]}
        status, details = evaluate_event(p2, EVENTS[0])
        self.assertEqual(status, "NOT_ELIGIBLE")
        self.assertEqual(details[-1], "NOT_MET")

    def test_tc3_missing_attribute_potential(self):
        p4 = {"department": "ECE", "semester": 5, "skill_python": None, "busy_dates": []}
        status, details = evaluate_event(p4, EVENTS[1])
        self.assertEqual(status, "POTENTIAL")
        self.assertEqual(details[1], "MISSING")

    def test_tc4_membership_and_team_size_limit(self):
        p5 = {"department": "ME", "semester": 6, "team_size": 5, "busy_dates": []}
        status, details = evaluate_event(p5, EVENTS[2])
        self.assertEqual(status, "NOT_ELIGIBLE")
        self.assertEqual(details[1], "NOT_MET")

    def test_tc5_repeatability(self):
        p = {"department": "IT", "semester": 7, "skill_python": True, "busy_dates": []}
        r1 = evaluate_event(p, EVENTS[0])
        r2 = evaluate_event(p, EVENTS[0])
        self.assertEqual(r1, r2)

    def test_tc6_conflict_resolution_flags_official_disagreement(self):
        obs = [
            SourceObservation("venue", "Auditorium A", "https://campus.edu/notice", 1, date(2026, 11, 20)),
            SourceObservation("venue", "Seminar Hall 2", "https://campus.edu/dept", 2, date(2026, 11, 21)),
        ]
        res = resolve_conflict("Auditorium A", obs)
        self.assertEqual(res["action"], "flag_conflict")
        self.assertEqual(res["review_status"], "pending_review")


if __name__ == "__main__":
    unittest.main()
