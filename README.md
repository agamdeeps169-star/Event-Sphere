# Event Sphere

**An AI-Powered Smart Event Discovery, Registration and Management Platform**

Developed as a Minor Project – I under the Department of Computer Science & Engineering – Artificial Intelligence and Machine Learning, **Lakshmi Narain College of Technology & Science (LNCT&S), Bhopal (M.P.)**, affiliated to **Rajiv Gandhi Proudyogiki Vishwavidyalaya (RGPV), Bhopal**.

## Authors & Supervision
- **Agamdeep Singh** (`0157AL241014`)
- **Abhigyan Singh** (`0157AL241006`)
- **Supervisor:** Prof. Vinay Sahu

---

## Overview
Students and community members often miss hackathons, workshops, seminars, and cultural events because announcements are scattered across WhatsApp groups, posters, and multiple portals. **Event Sphere** reverses event discovery: users create a structured academic & interest profile once, and the platform deterministically matches eligible, clash-free events, generates QR-code digital passes, and uses Gemini AI strictly for grounded, plain-language explanations and preparation tips.

## Architecture
- **Frontend (`frontend/`)**: React + Vite + Tailwind CSS single-page application (Onboarding Wizard, Event Radar Dashboard, Event Directory & QR Pass, Organizer/Admin Verification Panel).
- **Backend (`backend/`)**: Spring Boot 3 (Java 17+) REST API with a pure, deterministic **Eligibility & Schedule-Conflict Engine** (`EligibilityEngine.java`) and grounded **Gemini AI Service** (`AiExplanationService.java`).
- **Database (`database/`)**: Supabase PostgreSQL relational schema (`schema.sql`) with Row-Level Security (RLS) and Supabase Auth (JWT).
- **Monitoring Worker (`monitor/`)**: Python 3 feed monitor (`event_monitor.py`) that tracks official event sources, detects schedule/venue/seat conflicts via authority-and-date ranking, and routes changes through admin review.
- **Project Report**:
  - [`Event_Sphere_Project_Report.pdf`](./Event_Sphere_Project_Report.pdf)
  - [`Event_Sphere_Project_Report.docx`](./Event_Sphere_Project_Report.docx)

## Core REST API Endpoints
| Method & Path | Role | Description |
| :--- | :--- | :--- |
| `POST /api/profile` | User | Create or update the logged-in user's profile |
| `GET /api/profile` | User | Read the logged-in user's profile |
| `GET /api/matches` | User | Evaluate profile against active events & schedule clashes |
| `GET /api/events/{id}` | User | Event details with rule-level breakdown |
| `GET /api/events/{id}/explanation` | User | Grounded Gemini AI explanation using verified context |
| `POST /api/events/{id}/register` | User | Register & issue QR ticket |
| `POST /api/events/{id}/save` | User | Bookmark an event |
| `POST /api/admin/events` | Admin | Add or edit an event and its structured rules |
| `GET /api/admin/updates` | Admin | List detected feed changes pending review |
| `POST /api/admin/updates/{id}/approve` | Admin | Approve or reject a detected change |

## Running Tests
```bash
python -m unittest discover -s tests -v
```
