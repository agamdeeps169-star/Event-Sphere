<div align="center">

# 🌐 Event Sphere

### *An AI-Powered Smart Event Discovery, Registration & Management Platform*

[![Java](https://img.shields.io/badge/Backend-Spring%20Boot%203%20%7C%20Java%2017-b91c1c?style=for-the-badge&logo=springboot&logoColor=white)](./backend)
[![Frontend](https://img.shields.io/badge/Frontend-React%2018%20%7C%20Vite%20%7C%20Tailwind-1e40af?style=for-the-badge&logo=react&logoColor=white)](./frontend)
[![Database](https://img.shields.io/badge/Database-Supabase%20PostgreSQL%20%2B%20RLS-15803d?style=for-the-badge&logo=postgresql&logoColor=white)](./database/schema.sql)
[![AI](https://img.shields.io/badge/AI%20Assistant-Gemini%20API%20(Grounded)-7c3aed?style=for-the-badge&logo=googlegemini&logoColor=white)](./backend/src/main/java/com/eventsphere/service/AiExplanationService.java)
[![Python](https://img.shields.io/badge/Feed%20Monitor-Python%203-ca8a04?style=for-the-badge&logo=python&logoColor=white)](./monitor/event_monitor.py)

---

**Stop hunting through scattered WhatsApp groups, posters, and Google Forms.**  
Build your academic & skill profile once—**Event Sphere** deterministically matches eligible, clash-free events, explains *why* they fit using grounded Gemini AI, and issues QR passes for instant check-in.

</div>

---

## ✨ Key Highlights

| Feature | How Event Sphere Solves It |
| :--- | :--- |
| 🎯 **Profile-First Discovery** | Students enter branch, semester, skills, team size, and busy dates once—matching events surface automatically. |
| ⚙️ **Deterministic Eligibility & Clash Engine** | Pure Java engine evaluates atomic rules (`GTE`, `LTE`, `EQ`, `IN`), seat capacity, and date clashes with `MET` / `NOT_MET` / `MISSING` traceability. |
| 🤖 **Grounded Gemini AI Assistant** | Gemini receives **only** verified event facts and deterministic rule outputs—never inventing dates, venues, or eligibility. |
| 🎟️ **One-Click QR Ticketing** | Generates unique signed QR pass tokens (`ES-<ID>-<TOKEN>`) stored in PostgreSQL for fast organizer gate check-in. |
| 🛡️ **Feed Monitor & Admin Review** | Python monitoring worker detects venue/deadline changes, resolves conflicts by source authority rank, and queues updates for approval. |
| 🔒 **Privacy by Design** | Supabase Auth (JWT) + PostgreSQL Row-Level Security (`RLS`) ensures students only access their own profiles, matches, and passes. |

---

## 🏗️ System Architecture

```mermaid
flowchart LR
    U["Student / Organizer<br/>React + Vite + Tailwind"] -->|HTTPS / REST + JWT| API["Spring Boot 3 API"]
    API --> ENG["Deterministic Eligibility<br/>& Clash Engine (Java)"]
    API --> AI["Grounded AI Service<br/>(Gemini API)"]
    API --> DB[("Supabase PostgreSQL<br/>Auth + RLS")]
    MON["Python 3 Feed Monitor"] -->|Authority-Ranked Deltas| API
```

---

## 📂 Repository Structure

```text
Event-Sphere/
├── backend/
│   ├── pom.xml
│   └── src/main/java/com/eventsphere/
│       ├── controller/EventController.java        # REST endpoints (/api/events, /register, /health)
│       ├── engine/EligibilityEngine.java          # Pure 3-valued rule & clash evaluator
│       └── service/AiExplanationService.java      # Grounded Gemini prompt builder
├── frontend/
│   ├── index.html
│   ├── package.json
│   └── src/
│       ├── App.jsx                                # Top-level layout & navigation
│       └── components/Dashboard.jsx               # Personalized Event Opportunity Radar
├── database/
│   └── schema.sql                                 # 11 PostgreSQL tables + Row-Level Security policies
├── monitor/
│   └── event_monitor.py                           # Authority-ranked feed conflict detector
├── tests/
│   └── test_eligibility_engine.py                 # Unit tests (TC1–TC6)
├── .gitignore
└── README.md
```

---

## 🔌 Core REST API Endpoints

| Method & Endpoint | Role | Description |
| :--- | :--- | :--- |
| `GET /api/health` | Public | Service health check |
| `POST /api/profile` | User | Create or update student academic, skill & busy-date profile |
| `GET /api/profile` | User | Fetch authenticated user's profile |
| `GET /api/matches` | User | Run deterministic eligibility & clash checks across active events |
| `GET /api/events` | User | List active campus & community events |
| `GET /api/events/{id}/explanation` | User | Generate grounded Gemini AI explanation from verified context |
| `POST /api/events/{id}/register` | User | Confirm registration and issue unique QR pass token |
| `POST /api/admin/events` | Admin | Create or update events and atomic eligibility rules |
| `GET /api/admin/updates` | Admin | Review feed changes and flagged source conflicts |

---

## 🗄️ Database Design

Defined in [`database/schema.sql`](./database/schema.sql) for **Supabase PostgreSQL**:
- **Identity & Profiles:** `users`, `user_profiles`
- **Events & Rules:** `events`, `event_rules`, `event_perks`, `event_documents`, `event_sources`, `event_updates`
- **Matching & Passes:** `user_matches`, `registrations`, `saved_events`
- **Security:** `ENABLE ROW LEVEL SECURITY` with `auth.uid()` owner policies on user-owned tables.

---

## 🧪 Running Verification Tests

The deterministic matching engine and feed conflict resolver are verified with unit tests in [`tests/test_eligibility_engine.py`](./tests/test_eligibility_engine.py):

```bash
python -m unittest discover -s tests -v
```

| Test Case | Scenario | Expected Result |
| :--- | :--- | :--- |
| `TC1` | All rules satisfied (CSE-AIML, Sem 5, Python, Pitch, No clash) | `ELIGIBLE` across all 5 events |
| `TC2` | Busy date clashes with event date (`2026-12-10`) | `NOT_ELIGIBLE` (`clash = NOT_MET`) |
| `TC3` | Missing skill attribute (`skill_python = None`) | `POTENTIAL` (`MISSING`) |
| `TC4` | Team size exceeds limit (`5 > 4`) | `NOT_ELIGIBLE` (`team_size = NOT_MET`) |
| `TC5` | Repeated evaluation on identical input | Identical deterministic output |
| `TC6` | Official sources disagree on event venue | `flag_conflict` (`pending_review`) |

---

## 👥 Project Team & Institution

Developed as a **Minor Project – I** at the **Department of Computer Science & Engineering – Artificial Intelligence and Machine Learning**, **Lakshmi Narain College of Technology & Science (LNCT&S), Bhopal (M.P.)**, affiliated to **Rajiv Gandhi Proudyogiki Vishwavidyalaya (RGPV), Bhopal**.

| Name | Enrollment No. | Role |
| :--- | :--- | :--- |
| **Agamdeep Singh** | `0157AL241014` | Developer & Co-Author |
| **Abhigyan Singh** | `0157AL241006` | Developer & Co-Author |
| **Prof. Vinay Sahu** | — | Project Supervisor |
