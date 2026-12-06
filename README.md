<div align="center">

<img src="./assets/banner.svg" alt="Event Sphere Banner" width="100%" />

<br/><br/>

[![Java 17](https://img.shields.io/badge/Java_17-Spring_Boot_3-b91c1c?style=for-the-badge&logo=springboot&logoColor=white)](./backend)
[![React 18](https://img.shields.io/badge/React_18-Vite_+_Tailwind-2563eb?style=for-the-badge&logo=react&logoColor=white)](./frontend)
[![PostgreSQL](https://img.shields.io/badge/Supabase-PostgreSQL_+_RLS-16a34a?style=for-the-badge&logo=postgresql&logoColor=white)](./database/schema.sql)
[![Gemini AI](https://img.shields.io/badge/Gemini_API-Grounded_AI-7c3aed?style=for-the-badge&logo=googlegemini&logoColor=white)](./backend/src/main/java/com/eventsphere/service/AiExplanationService.java)
[![Python 3](https://img.shields.io/badge/Python_3-Feed_Monitor-d97706?style=for-the-badge&logo=python&logoColor=white)](./monitor/event_monitor.py)
[![Tests](https://img.shields.io/badge/Unit_Tests-6%2F6_Passing-15803d?style=for-the-badge&logo=pytest&logoColor=white)](./tests/test_eligibility_engine.py)

<p align="center">
  <a href="#-the-problem--solution">Problem &amp; Solution</a> •
  <a href="#-key-features">Key Features</a> •
  <a href="#-system-architecture">Architecture</a> •
  <a href="#-rest-api-endpoints">API</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-verification--test-matrix">Tests</a> •
  <a href="#-project-team">Team</a>
</p>

</div>

> **Event Sphere** flips traditional campus & community event discovery on its head: instead of scrolling through scattered WhatsApp broadcasts, posters, and Google Forms, students build their academic & skill profile **once**. Event Sphere deterministically filters eligible, clash-free events, explains *why* they fit using strictly grounded Gemini AI, and issues signed QR passes for effortless check-in.

---

## 💡 The Problem & Solution

<table>
  <thead>
    <tr>
      <th width="50%">❌ Conventional Event Discovery</th>
      <th width="50%">✅ With Event Sphere</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Announcements buried across WhatsApp groups &amp; noticeboards</td>
      <td><b>Profile-First Event Radar</b> automatically surfaces matching events</td>
    </tr>
    <tr>
      <td>Manually checking branch, semester, and team-size rules</td>
      <td><b>Deterministic Java Engine</b> outputs exact <code>MET</code> / <code>NOT_MET</code> / <code>MISSING</code> rules</td>
    </tr>
    <tr>
      <td>Discovering timetable clashes only after registering</td>
      <td><b>Automatic Date-Clash Detection</b> against busy dates &amp; booked slots</td>
    </tr>
    <tr>
      <td>Generic AI chatbots hallucinating deadlines or venues</td>
      <td><b>Grounded Gemini AI</b> strictly cites verified DB records &amp; source URLs</td>
    </tr>
    <tr>
      <td>Spreadsheet registrations &amp; manual gate attendance</td>
      <td><b>Signed QR Digital Passes</b> (<code>ES-&lt;ID&gt;-&lt;TOKEN&gt;</code>) for instant check-in</td>
    </tr>
  </tbody>
</table>

---

## ✨ Key Features

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🎯 Deterministic Eligibility Engine</h3>
      Pure Java 17 rule evaluator (<code>EligibilityEngine.java</code>) supporting <code>GTE</code>, <code>LTE</code>, <code>EQ</code>, and <code>IN</code> operators across branch, semester, skills, seat capacity, and date clashes with zero LLM guesswork.
    </td>
    <td width="50%" valign="top">
      <h3>🤖 Grounded Gemini AI Assistant</h3>
      <code>AiExplanationService.java</code> sends only verified event facts, rule-level traces, and minimal profile fields to Gemini—delivering clear fit summaries and prep checklists without inventing dates.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🎟️ One-Click QR Pass &amp; Check-In</h3>
      Confirms seat availability transactionally and generates a unique QR token stored in PostgreSQL for fast organizer gate verification and live capacity tracking.
    </td>
    <td width="50%" valign="top">
      <h3>🛡️ Authority-Ranked Feed Monitor</h3>
      <code>event_monitor.py</code> watches official campus/club feeds, resolves conflicting venue or deadline updates by authority rank (<code>1–5</code>) and date, and queues changes for admin review.
    </td>
  </tr>
</table>

### Three-Valued Evaluation Logic

```text
  All Rules MET      ──▶  🟢 ELIGIBLE      (Clash-free & seats available — ready to register)
  No NOT_MET + Gap   ──▶  🟡 POTENTIAL     (Prompts student for missing skill/pitch attribute)
  Any Rule NOT_MET   ──▶  🔴 NOT_ELIGIBLE  (Shows exact unmet prerequisite or schedule clash)
```

---

## 🏗️ System Architecture

```mermaid
flowchart LR
    U["🎓 Student / Organizer<br/>React 18 + Vite + Tailwind"] -->|HTTPS / REST + JWT| API["☕ Spring Boot 3 API"]
    API --> ENG["⚙️ Eligibility & Clash Engine<br/>(Pure Java 17)"]
    API --> AI["🤖 Grounded AI Service<br/>(Gemini API)"]
    API --> DB[("🐘 Supabase PostgreSQL<br/>11 Tables + Row-Level Security")]
    MON["🐍 Python 3 Feed Monitor"] -->|Authority-Ranked Deltas| API
```

<details>
<summary><b>📂 Click to expand full Repository Structure</b></summary>

```text
Event-Sphere/
├── assets/
│   └── banner.svg                                 # Vector hero banner
├── backend/
│   ├── pom.xml                                    # Spring Boot 3 / Java 17 Maven config
│   └── src/main/java/com/eventsphere/
│       ├── controller/EventController.java        # REST API (/api/events, /register, /health)
│       ├── engine/EligibilityEngine.java          # Pure 3-valued rule & clash evaluator
│       └── service/AiExplanationService.java      # Grounded Gemini prompt builder
├── frontend/
│   ├── index.html
│   ├── package.json                               # React 18, Vite, Tailwind CSS
│   └── src/
│       ├── App.jsx                                # App shell & navigation
│       └── components/Dashboard.jsx               # Personalized Event Opportunity Radar
├── database/
│   └── schema.sql                                 # 11 PostgreSQL tables + RLS policies
├── monitor/
│   └── event_monitor.py                           # Authority-ranked feed conflict detector
├── tests/
│   └── test_eligibility_engine.py                 # Automated unit tests (TC1–TC6)
├── .gitignore
└── README.md
```

</details>

---

## 🔌 REST API Endpoints

| Method & Endpoint | Access | Purpose |
| :--- | :---: | :--- |
| `GET /api/health` | `Public` | API service health & timestamp check |
| `POST /api/profile` · `GET /api/profile` | `User` | Create, update, or fetch student academic & skill profile |
| `GET /api/matches` | `User` | Evaluate profile against active events & schedule clashes |
| `GET /api/events` | `User` | List active campus & community events |
| `GET /api/events/{id}/explanation` | `User` | Generate grounded Gemini AI fit summary from verified facts |
| `POST /api/events/{id}/register` | `User` | Register & issue signed QR pass (`ES-<ID>-<TOKEN>`) |
| `POST /api/admin/events` · `GET /api/admin/updates` | `Admin` | Manage events, atomic rules, and pending feed conflict reviews |

---

## 🗄️ Database Schema & Privacy (`Supabase PostgreSQL`)

<details>
<summary><b>🐘 11 Relational Tables with Row-Level Security (RLS)</b></summary>

Defined in [`database/schema.sql`](./database/schema.sql):
- **Identity & Profiling:** `users`, `user_profiles` (department, semester, skills, interests, `busy_dates`)
- **Events & Rules:** `events`, `event_rules`, `event_perks`, `event_documents`, `event_sources`, `event_updates`
- **Matching & Ticketing:** `user_matches` (JSONB rule reasons), `registrations` (`qr_token`, `checked_in`), `saved_events`
- **Security:** `ENABLE ROW LEVEL SECURITY` with `auth.uid()` owner policies on `user_profiles`, `user_matches`, `registrations`, and `saved_events`.

</details>

---

## ⚡ Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/agamdeeps169-star/Event-Sphere.git
cd Event-Sphere

# 2. Run eligibility & conflict-resolution unit tests
python -m unittest discover -s tests -v

# 3. Start the React + Vite frontend
cd frontend && npm install && npm run dev

# 4. Run the Spring Boot 3 backend (Java 17+ & Maven)
cd ../backend && mvn spring-boot:run
```

---

## 🧪 Verification & Test Matrix

Verified across **6 student profiles × 5 events (30 evaluations)** and **6 automated unit tests** in [`tests/test_eligibility_engine.py`](./tests/test_eligibility_engine.py):

| Test | Scenario | Expected Outcome | Status |
| :---: | :--- | :--- | :---: |
| `TC1` | CSE-AIML Sem 5 student with Python, Pitch & no clash | `ELIGIBLE` across `E1–E5` | ✅ Pass |
| `TC2` | Busy date (`2026-12-10`) clashes with AI & ML Hackathon | `NOT_ELIGIBLE` (`clash = NOT_MET`) | ✅ Pass |
| `TC3` | Missing skill attribute (`skill_python = None`) | `POTENTIAL` (`MISSING`) | ✅ Pass |
| `TC4` | Team size `5` exceeds Robotics Expo limit (`<= 4`) | `NOT_ELIGIBLE` (`team_size = NOT_MET`) | ✅ Pass |
| `TC5` | Repeated evaluation on identical profile & event | Identical deterministic result | ✅ Pass |
| `TC6` | Official circular vs. department notice venue mismatch | `flag_conflict` (`pending_review`) | ✅ Pass |

---

## 👥 Project Team

<div align="center">

Developed as a **Minor Project – I** at the **Department of Computer Science & Engineering – Artificial Intelligence and Machine Learning**,  
**Lakshmi Narain College of Technology & Science (LNCT&S), Bhopal (M.P.)** · Affiliated to **RGPV, Bhopal**

| Team Member | Enrollment No. | Role |
| :--- | :---: | :--- |
| **Agamdeep Singh** | `0157AL241014` | Developer & Co-Author |
| **Abhigyan Singh** | `0157AL241006` | Developer & Co-Author |
| **Prof. Vinay Sahu** | — | Project Supervisor |

</div>
