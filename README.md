<div align="center">

<img src="./assets/banner.svg" alt="EventSphere Banner" width="100%" />

<br/><br/>

# EventSphere Project Documentation

**A Unified Event Discovery, Ticketing and Networking Platform**

[![Next.js](https://img.shields.io/badge/Frontend-React_(Next.js)-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)](https://nextjs.org)
[![Node.js](https://img.shields.io/badge/Backend-Node.js_%2B_Express-15803d?style=for-the-badge&logo=nodedotjs&logoColor=white)](https://expressjs.com)
[![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-2563eb?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org)
[![Stripe](https://img.shields.io/badge/Payments-Stripe_API-635bff?style=for-the-badge&logo=stripe&logoColor=white)](https://stripe.com)
[![JWT](https://img.shields.io/badge/Auth-JWT_%2B_bcrypt-b91c1c?style=for-the-badge&logo=jsonwebtokens&logoColor=white)](https://jwt.io)

<p>
  <a href="#1-problem-domain">Problem</a> •
  <a href="#2-literature-survey">Survey</a> •
  <a href="#3-major-objective-and-scope-of-the-project">Scope</a> •
  <a href="#4-problem-analysis-and-requirement-specification">Requirements</a> •
  <a href="#5-detailed-design-modeling-and-erddfd">Architecture &amp; ERD/DFD</a> •
  <a href="#6-coding">Coding &amp; API</a> •
  <a href="#7-snapshots-output">Wireframes &amp; Logs</a> •
  <a href="#8-project-limitation-and-future-scope">Future Scope</a> •
  <a href="#9-references">References</a>
</p>

</div>

---

## 1. Problem Domain

The events ecosystem—covering conferences, workshops, concerts, college fests, and community meetups—is large but poorly connected. Three core problems motivate **EventSphere**:

<table>
  <tr>
    <td width="33%" valign="top">
      <h3>🔍 1.1 Fragmentation</h3>
      Listings are scattered across social media pages, notice boards, and messaging groups with no single place to search by interest, location, and date—causing attendees to miss events and organizers to miss audiences.
    </td>
    <td width="33%" valign="top">
      <h3>⚙️ 1.2 Operational Inefficiency</h3>
      Organizers stitch together separate tools for ticketing, guest lists, check-in spreadsheets, promotion, and emails—leading to duplicate entry, reconciliation errors, overbooking, and weak visibility.
    </td>
    <td width="33%" valign="top">
      <h3>🤝 1.3 Networking Gaps</h3>
      Attendees mostly meet people by chance. There is no centralized hub for connecting <b>before</b> (who else is attending?), <b>during</b> (who shares my interests?), and <b>after</b> an event.
    </td>
  </tr>
</table>

> **EventSphere** unifies discovery, seat-safe booking, organizer operations, real-time analytics, and attendee community features inside one platform.

---

## 2. Literature Survey

### 2.1 Comparison of Existing Platforms

| Aspect | **Eventbrite** | **Meetup** | **LinkedIn Events** | **EventSphere (Proposed)** |
| :--- | :--- | :--- | :--- | :--- |
| **Primary focus** | Ticketing and event discovery | Recurring interest-based groups | Professional networking events | **Discovery + ticketing + networking in one hub** |
| **Ticketing & payments** | Strong, built in | Limited; mainly RSVP | Mostly free RSVP | **Built-in secure booking with Stripe** |
| **Organizer tools** | Good dashboards, check-in apps | Group management, basic RSVP | Minimal | **Unified dashboard with real-time analytics** |
| **Networking features** | Weak (post-registration emails) | Group discussion and chat | Strong via professional graph | **Pre-, during- and post-event connections** |
| **Analytics** | Sales and attendance reports | Basic attendance counts | Limited | **Live registration, revenue & engagement stats** |
| **Feedback loop** | Basic surveys | Ratings and comments | Limited | **Structured reviews feeding organizer insights** |
| **Typical drawbacks** | Service fees; weak networking | Subscription fee; weak ticketing | Not built for paid/detailed ops | Scope limited to first release (Section 8) |

*Feature descriptions reflect the platforms' general positioning; verify specific details against current official documentation before final submission.*

### 2.2 Gap Analysis

1. **No real-time, AI-powered networking recommendations:** Existing platforms recommend events, but rarely recommend *people* to meet based on shared interests, sessions, and goals.
2. **Integration complexity for small organizers:** Small clubs and independent organizers must combine ticketing, email, analytics, and check-in tools themselves.
3. **Weak feedback loops:** Post-event feedback is usually a disconnected survey rather than data feeding into organizer dashboards and future recommendations.
4. **Networking disconnected from ticketing:** Networking and ticketing live in separate products, so booking/attendance context is never leveraged for connections.

---

## 3. Major Objective and Scope of the Project

### 🎯 Objectives

1. **Unified Dashboard:** Attendees view discovered events, bookings, and connections while organizers manage events, guests, and promotion in one place.
2. **Secure Booking System:** Seat-safe ACID transactions, Stripe payment gateway integration, and tamper-resistant QR digital tickets.
3. **Real-Time Analytics:** Live tracking of ticket sales, revenue, check-ins, and audience insights.
4. **Community Engagement:** Attendee profiles, pre- and post-event networking, and verified reviews.

### 📦 Scope

<table>
  <tr>
    <th width="50%">✅ In Scope (First Release)</th>
    <th width="50%">🚫 Out of Scope (First Release)</th>
  </tr>
  <tr>
    <td valign="top">
      <ul>
        <li>User authentication &amp; profiles (Attendee, Organizer)</li>
        <li>Event CRUD, categories, venues &amp; ticket tiers</li>
        <li>Search &amp; filters (location, category, date, price)</li>
        <li>Stripe checkout, confirmation &amp; QR tickets</li>
        <li>Organizer sales, attendance &amp; audience analytics</li>
        <li>Email notifications &amp; post-event review system</li>
      </ul>
    </td>
    <td valign="top">
      <ul>
        <li>Native mobile apps, VR, or virtual-event hosting</li>
        <li>Multi-currency international payments &amp; cross-border tax</li>
        <li>On-site physical turnstiles or access-control hardware</li>
      </ul>
    </td>
  </tr>
</table>

---

## 4. Problem Analysis and Requirement Specification

<details open>
<summary><b>📋 Functional Requirements (FR1–FR12)</b></summary>

| ID | Requirement |
| :---: | :--- |
| `FR1` | **Authentication:** Users register, log in, and reset passwords; roles are `Attendee`, `Organizer`, and `Admin`. |
| `FR2` | **Search and filter:** Events searched by keyword and filtered by location, category, date, and price. |
| `FR3` | **Event management:** Organizers create, edit, publish, and cancel events with multiple ticket tiers and capacities. |
| `FR4` | **Booking:** Attendees select tickets and quantity; system reserves seats and prevents overselling. |
| `FR5` | **Secure payment:** Processed via Stripe; booking is confirmed only after verified payment webhook. |
| `FR6` | **Ticket issuance:** Unique QR-coded ticket issued per booked seat in the attendee's account. |
| `FR7` | **Email notifications:** Booking confirmation, event reminders, and change/cancellation notices. |
| `FR8` | **Organizer analytics:** Real-time dashboard with ticket sales, revenue, check-in rate, and trends. |
| `FR9` | **Attendee profiles:** Users maintain bio/interests and view public attendee lists with privacy controls. |
| `FR10` | **Check-in:** Organizers validate tickets by QR scan or code entry. |
| `FR11` | **Feedback:** Attendees rate and review attended events; organizers view aggregated ratings. |
| `FR12` | **Admin moderation:** Admins manage users, approve/remove events, and handle reports. |

</details>

<details>
<summary><b>🛡️ Non-Functional Requirements</b></summary>

| Category | Requirement |
| :--- | :--- |
| **Scalability** | Stateless API servers behind a load balancer; DB indexing and Redis caching for horizontal scale. |
| **Security & Privacy** | bcrypt password hashing; HTTPS everywhere; Stripe handles card data; GDPR-aligned consent, export &amp; deletion. |
| **Responsiveness** | Mobile-first responsive UI across phones, tablets, and desktops. |
| **Low Latency** | Booking transactions &lt; 2s under normal load; common read APIs &lt; 500 ms. |
| **Reliability** | ACID transactions for booking; idempotent Stripe webhooks; automated backups. |
| **Maintainability** | Modular architecture (`Auth`, `Booking`, `Analytics`), documented APIs, automated tests. |
| **Availability** | Target 99% uptime with health checks and monitoring. |

</details>

---

## 5. Detailed Design (Modeling and ERD/DFD)

### 5.1 System Architecture (Client–Server)

A three-tier client–server architecture separates the **Next.js / React** frontend, **Node.js (Express)** REST API, and **PostgreSQL** relational database (chosen for strict relational integrity and ACID seat-locking transactions), with optional **Redis** caching.

```mermaid
flowchart LR
    subgraph Client
        A[Next.js / React Web App]
    end
    subgraph Backend
        LB[Load Balancer]
        B[Express REST API]
        M[Auth and RBAC Middleware]
        S1[AuthModule]
        S2[EventModule]
        S3[BookingModule]
        S4[AnalyticsModule]
        S5[NotificationModule]
    end
    subgraph Data
        DB[(PostgreSQL)]
        R[(Redis Cache - optional)]
    end
    ST[Stripe Payment API]
    EM[Email Service - SMTP]

    A -->|HTTPS / JSON| LB --> B --> M
    M --> S1 & S2 & S3 & S4 & S5
    S1 & S2 & S3 & S4 --> DB
    S2 --> R
    S3 <-->|Payment intents and webhooks| ST
    S5 --> EM
```

### 5.2 Database Design (ERD & Schema)

```mermaid
erDiagram
    USER ||--o| ORGANIZER : "can be"
    ORGANIZER ||--o{ EVENT : hosts
    CATEGORY ||--o{ EVENT : classifies
    EVENT ||--o{ TICKET : offers
    USER ||--o{ BOOKING : makes
    EVENT ||--o{ BOOKING : receives
    TICKET ||--o{ BOOKING : "purchased in"
    USER ||--o{ REVIEW : writes
    EVENT ||--o{ REVIEW : "reviewed in"

    USER {
        uuid user_id PK
        string full_name
        string email UK
        string password_hash
        enum role "attendee, organizer, admin"
        text bio
        text interests
        boolean profile_public
        timestamp created_at
    }
    ORGANIZER {
        uuid organizer_id PK
        uuid user_id FK
        string org_name
        text description
        string contact_email
        boolean verified
    }
    CATEGORY {
        int category_id PK
        string name UK
    }
    EVENT {
        uuid event_id PK
        uuid organizer_id FK
        int category_id FK
        string title
        text description
        string venue_name
        string city
        timestamp start_time
        timestamp end_time
        enum status "draft, published, cancelled, completed"
        string banner_url
    }
    TICKET {
        uuid ticket_id PK
        uuid event_id FK
        string tier_name
        numeric price
        int quantity_total
        int quantity_sold
    }
    BOOKING {
        uuid booking_id PK
        uuid user_id FK
        uuid event_id FK
        uuid ticket_id FK
        int quantity
        numeric total_amount
        enum status "pending, confirmed, cancelled, refunded"
        string payment_intent_id UK
        string qr_code UK
        boolean checked_in
        timestamp booked_at
    }
    REVIEW {
        uuid review_id PK
        uuid user_id FK
        uuid event_id FK
        int rating "1 to 5"
        text comment
        timestamp created_at
    }
```

**Key Integrity Rules:**
- `quantity_sold <= quantity_total` enforced transactionally via `SELECT ... FOR UPDATE` row locking + `CHECK` constraint.
- `payment_intent_id` is `UNIQUE` to guarantee idempotent Stripe webhook handling.
- `UNIQUE (user_id, event_id)` on `REVIEW` permits one verified review per checked-in attendee.

<details>
<summary><b>🐘 Click to expand Core PostgreSQL Schema (DDL)</b></summary>

```sql
CREATE TABLE users (
  user_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  full_name VARCHAR(100) NOT NULL,
  email VARCHAR(150) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  role VARCHAR(20) NOT NULL DEFAULT 'attendee'
       CHECK (role IN ('attendee','organizer','admin')),
  bio TEXT,
  interests TEXT,
  profile_public BOOLEAN DEFAULT FALSE,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE events (
  event_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  organizer_id UUID NOT NULL REFERENCES organizers(organizer_id),
  category_id INT REFERENCES categories(category_id),
  title VARCHAR(200) NOT NULL,
  description TEXT,
  venue_name VARCHAR(150),
  city VARCHAR(100),
  start_time TIMESTAMPTZ NOT NULL,
  end_time TIMESTAMPTZ NOT NULL,
  status VARCHAR(20) DEFAULT 'draft',
  banner_url VARCHAR(255)
);

CREATE TABLE tickets (
  ticket_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  event_id UUID NOT NULL REFERENCES events(event_id) ON DELETE CASCADE,
  tier_name VARCHAR(80) NOT NULL,
  price NUMERIC(10,2) NOT NULL CHECK (price >= 0),
  quantity_total INT NOT NULL CHECK (quantity_total > 0),
  quantity_sold INT NOT NULL DEFAULT 0,
  CHECK (quantity_sold <= quantity_total)
);

CREATE TABLE bookings (
  booking_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES users(user_id),
  event_id UUID NOT NULL REFERENCES events(event_id),
  ticket_id UUID NOT NULL REFERENCES tickets(ticket_id),
  quantity INT NOT NULL CHECK (quantity > 0),
  total_amount NUMERIC(10,2) NOT NULL,
  status VARCHAR(20) NOT NULL DEFAULT 'pending',
  payment_intent_id VARCHAR(100) UNIQUE,
  qr_code VARCHAR(100) UNIQUE,
  checked_in BOOLEAN DEFAULT FALSE,
  booked_at TIMESTAMPTZ DEFAULT NOW()
);
```

</details>

### 5.3 Data Flow Diagrams

**Level 0 – Context Diagram**

```mermaid
flowchart LR
    AT[Attendee] -->|Search, book, pay, review| SYS((EventSphere))
    SYS -->|Event results, tickets, confirmations| AT
    OR[Organizer] -->|Create events, check-in guests| SYS
    SYS -->|Analytics, guest lists, feedback| OR
    AD[Admin] -->|Moderation actions| SYS
    SYS <-->|Payment requests and status| PG[Stripe Payment Gateway]
    SYS -->|Email requests| EM[Email Service]
```

**Level 1 – Search → Selection → Payment Confirmation → Ticket Issuance**

```mermaid
flowchart TB
    U[Attendee] -->|1. Search and filter query| P1[1.0 Event Discovery]
    P1 <--> D1[(D1: Events and Categories)]
    P1 -->|2. Matching events| U

    U -->|3. Select event and ticket tier| P2[2.0 Seat Reservation]
    P2 <--> D2[(D2: Tickets / Inventory)]
    P2 -->|4. Hold seats, create pending booking| D3[(D3: Bookings)]

    P2 -->|5. Create payment intent| P3[3.0 Payment Processing]
    P3 <-->|6. Pay and verify| PG[Stripe]
    PG -->|7. Webhook: payment succeeded| P3

    P3 -->|8. Mark booking confirmed| D3
    P3 --> P4[4.0 Ticket Issuance]
    P4 -->|9. Generate unique QR code| D3
    P4 --> P5[5.0 Notification]
    P5 -->|10. Confirmation email| EM[Email Service]
    P4 -->|11. Ticket displayed in account| U
```

### 5.4 Booking Sequence

```mermaid
sequenceDiagram
    actor A as Attendee
    participant UI as Next.js App
    participant API as Booking API
    participant DB as PostgreSQL
    participant S as Stripe
    participant M as Email Service

    A->>UI: Select tickets and click Pay
    UI->>API: POST /api/bookings (JWT)
    API->>DB: BEGIN, lock ticket row, check availability
    API->>DB: Create PENDING booking, reserve seats
    API->>S: Create PaymentIntent
    S-->>API: client_secret
    API-->>UI: client_secret and booking id
    UI->>S: Confirm card payment
    S-->>API: Webhook payment_intent.succeeded
    API->>DB: Mark CONFIRMED, generate QR code
    API->>M: Send confirmation and ticket
    API-->>UI: Booking confirmed
```

*Pending bookings unpaid after 10 minutes are automatically cancelled and their held seats released.*

---

## 6. Coding

### 6.1 Tech Stack & Modules

| Layer | Technology | Why It Was Chosen |
| :--- | :--- | :--- |
| **Frontend** | React + Next.js + Tailwind CSS | SSR for SEO-friendly event pages and responsive UI |
| **Backend** | Node.js + Express.js | Fast REST API sharing JavaScript/TypeScript ecosystem |
| **Database** | PostgreSQL (+ optional Redis) | ACID transactions and relational integrity for bookings |
| **Payments** | Stripe API | PCI-compliant payment intents & webhooks |
| **Auth & Email** | JWT + bcrypt · Nodemailer (SMTP) | Stateless auth and reliable transactional emails |
| **Tooling** | Git, Postman, Jest, Docker | Version control, API testing, unit tests, containers |

*MERN alternative: swap PostgreSQL for MongoDB using multi-document transactions for booking.*

<details>
<summary><b>🧩 Backend Modules & Project Structure</b></summary>

| Module | Responsibilities |
| :--- | :--- |
| **AuthModule** | Registration, login, bcrypt hashing, JWT issuance, RBAC, profile management |
| **EventModule** | Event CRUD, ticket tiers, categories, search/filtering, publishing workflow |
| **BookingModule** | Seat locking, Stripe PaymentIntents, webhook confirmation, QR issuance, check-in |
| **AnalyticsModule** | Sales, revenue, check-in rate, and post-event review aggregation |
| **NotificationModule** | Confirmation, reminder, and cancellation emails via SMTP |
| **CommunityModule** | Attendee profiles, privacy-controlled attendee lists, reviews |

```text
eventsphere/
├── client/                         # Next.js front end
│   ├── app/                        # Home, events/[id], dashboard, login
│   ├── components/                 # EventCard, SearchBar, TicketView, Charts
│   ├── lib/                        # API client, auth helpers
│   └── package.json
├── server/
│   ├── src/
│   │   ├── config/                 # db.js, stripe.js, env
│   │   ├── modules/                # auth, events, booking, analytics, community
│   │   ├── middleware/             # authenticate, authorize, validate, errors
│   │   ├── utils/                  # qr.js, mailer.js
│   │   └── app.js
│   ├── tests/
│   └── server.js
├── database/                       # schema.sql, seed.sql
├── .env.example
└── README.md
```

</details>

### 6.2 REST API Endpoints

| Method | Endpoint | Access | Description |
| :---: | :--- | :---: | :--- |
| `POST` | `/api/auth/register` · `/api/auth/login` | `Public` | Register user or login and receive JWT |
| `GET` / `PUT` | `/api/auth/me` · `/api/users/me` | `Auth` | Fetch or update attendee profile |
| `GET` | `/api/events` · `/api/events/:id` | `Public` | Search/filter events (`?q=&city=&category=&date=&price=`) |
| `POST` / `PUT` / `DELETE` | `/api/organizer/events` · `/api/organizer/event/:id` | `Organizer` | Create, update/publish, or cancel events |
| `POST` / `GET` / `PATCH` | `/api/booking` · `/api/booking/me` · `/api/booking/:id/cancel` | `Attendee` | Reserve seats, view QR tickets, or cancel |
| `POST` | `/api/payments/webhook` | `Stripe` | Verify payment signature & confirm booking |
| `POST` / `GET` | `/api/checkin` · `/api/organizer/analytics/:eventId` | `Organizer` | Validate QR check-in & fetch live analytics |
| `POST` / `GET` | `/api/events/:id/reviews` | `Attendee / Public` | Submit or list post-event reviews |
| `GET` | `/api/admin/users` | `Admin` | User and platform moderation |

<details>
<summary><b>💻 Key Code Samples (Seat-Safe Booking, Stripe Webhook, Search & Analytics)</b></summary>

**Seat-safe booking and payment intent (`modules/booking/booking.service.js`)**

```javascript
const pool = require('../../config/db');
const stripe = require('../../config/stripe');

exports.createBooking = async (userId, { eventId, ticketId, quantity }) => {
  const client = await pool.connect();
  try {
    await client.query('BEGIN');

    // Lock the ticket tier row to prevent overselling under concurrency
    const { rows: [tier] } = await client.query(
      `SELECT price, quantity_total, quantity_sold
         FROM tickets WHERE ticket_id = $1 AND event_id = $2 FOR UPDATE`,
      [ticketId, eventId]
    );
    if (!tier) throw new Error('TICKET_NOT_FOUND');
    if (tier.quantity_sold + quantity > tier.quantity_total) throw new Error('SOLD_OUT');

    const total = Number(tier.price) * quantity;

    await client.query(
      'UPDATE tickets SET quantity_sold = quantity_sold + $1 WHERE ticket_id = $2',
      [quantity, ticketId]
    );

    const intent = await stripe.paymentIntents.create({
      amount: Math.round(total * 100),
      currency: 'inr',
      metadata: { userId, eventId, ticketId, quantity }
    });

    const { rows: [booking] } = await client.query(
      `INSERT INTO bookings (user_id, event_id, ticket_id, quantity,
                             total_amount, status, payment_intent_id)
       VALUES ($1,$2,$3,$4,$5,'pending',$6) RETURNING booking_id`,
      [userId, eventId, ticketId, quantity, total, intent.id]
    );

    await client.query('COMMIT');
    return { bookingId: booking.booking_id, clientSecret: intent.client_secret };
  } catch (err) {
    await client.query('ROLLBACK');
    throw err;
  } finally {
    client.release();
  }
};
```

**Stripe webhook – confirm booking & issue QR (`modules/booking/webhook.controller.js`)**

```javascript
const crypto = require('crypto');
const stripe = require('../../config/stripe');
const pool = require('../../config/db');

exports.handleWebhook = async (req, res) => {
  let event;
  try {
    event = stripe.webhooks.constructEvent(
      req.body,
      req.headers['stripe-signature'],
      process.env.STRIPE_WEBHOOK_SECRET
    );
  } catch (err) {
    return res.status(400).send('Invalid signature');
  }

  if (event.type === 'payment_intent.succeeded') {
    const qr = crypto.randomUUID();
    await pool.query(
      `UPDATE bookings SET status = 'confirmed', qr_code = $1
        WHERE payment_intent_id = $2 AND status = 'pending'`,
      [qr, event.data.object.id]
    );
  }
  res.json({ received: true });
};
```

**Search & filter (`modules/events/events.service.js`)**

```javascript
exports.searchEvents = async ({ q, city, category, from, maxPrice }) => {
  const sql = `
    SELECT e.*, MIN(t.price) AS from_price
      FROM events e JOIN tickets t ON t.event_id = e.event_id
     WHERE e.status = 'published' AND e.start_time >= COALESCE($1, NOW())
       AND ($2::text IS NULL OR e.title ILIKE '%' || $2 || '%')
       AND ($3::text IS NULL OR e.city ILIKE $3)
       AND ($4::int  IS NULL OR e.category_id = $4)
     GROUP BY e.event_id
    HAVING ($5::numeric IS NULL OR MIN(t.price) <= $5)
     ORDER BY e.start_time ASC LIMIT 50`;
  const { rows } = await pool.query(sql, [from, q, city, category, maxPrice]);
  return rows;
};
```

**Organizer analytics query (`modules/analytics/analytics.service.js`)**

```javascript
exports.eventStats = async (eventId) => {
  const { rows: [stats] } = await pool.query(
    `SELECT COALESCE(SUM(quantity),0)                         AS tickets_sold,
            COALESCE(SUM(total_amount),0)                     AS revenue,
            COALESCE(SUM(quantity) FILTER (WHERE checked_in),0) AS checked_in
       FROM bookings
      WHERE event_id = $1 AND status = 'confirmed'`,
    [eventId]
  );
  const { rows: [rev] } = await pool.query(
    'SELECT ROUND(AVG(rating),2) AS avg_rating, COUNT(*) AS reviews FROM reviews WHERE event_id = $1',
    [eventId]
  );
  return { ...stats, ...rev };
};
```

</details>

### 6.3 Quick Setup

```bash
git clone https://github.com/agamdeeps169-star/Event-Sphere.git && cd Event-Sphere

# 1. PostgreSQL Setup
createdb eventsphere
psql eventsphere < database/schema.sql
psql eventsphere < database/seed.sql

# 2. Configure /server/.env
# DATABASE_URL, JWT_SECRET, STRIPE_SECRET_KEY, STRIPE_WEBHOOK_SECRET, SMTP_*

# 3. Start Backend & Frontend
cd server && npm install && npm run dev      # API on :5000
cd client && npm install && npm run dev      # UI on :3000

# 4. Forward Stripe Webhooks Locally
stripe listen --forward-to localhost:5000/api/payments/webhook
```

---

## 7. Snapshots Output

<details>
<summary><b>🖼️ 7.1 UI/UX Wireframes (Home, Event Detail & Organizer Dashboard)</b></summary>

*Low-fidelity wireframes. Replace or supplement with final screenshots or Figma exports.*

```text
+--------------------------------------------------------------+
|  EventSphere     [ Search events... ] [City v] [Search] Login|
+--------------------------------------------------------------+
|  Categories:  [Music] [Tech] [Workshops] [Sports] [Community]|
|                                                              |
|  Featured Events                                             |
|  +-------------+  +-------------+  +-------------+           |
|  |  [banner]   |  |  [banner]   |  |  [banner]   |           |
|  |  Event name |  |  Event name |  |  Event name |           |
|  |  Date, City |  |  Date, City |  |  Date, City |           |
|  |  From Rs.499|  |  Free       |  |  From Rs.999|           |
|  +-------------+  +-------------+  +-------------+           |
+--------------------------------------------------------------+
```

```text
+--------------------------------------------------------------+
|  [ Large banner image ]                                      |
|  Event Title                         * 4.6 (128 reviews)     |
|  Date | Time | Venue, City | Organizer: Org Name             |
+------------------------------------------+-------------------+
|  About this event                        |  Tickets          |
|  Agenda / Speakers                       |  Early Bird Rs.499|
|  Who's attending (public profiles)       |  [ - 1 + ]        |
|  (o)(o)(o)(o) +120 others                |  [ Book Now ]     |
|  Reviews                                 |  12 seats left    |
+------------------------------------------+-------------------+
```

```text
+--------------------------------------------------------------+
|  Organizer Dashboard                [ + Create Event ]       |
+--------------------------------------------------------------+
|  Tickets Sold    Revenue       Check-in Rate    Avg Rating   |
|     842          Rs.4.2L          61%              4.5       |
+--------------------------------------------------------------+
|  Sales over time (line chart)      | Ticket tier split (bar) |
|     /\    /\___/\                  |  Early Bird  ########   |
|  __/  \__/                         |  General     #####      |
+--------------------------------------------------------------+
```

</details>

<details>
<summary><b>📟 7.2 Sample Terminal Logs & Stripe Webhook Output</b></summary>

```text
$ npm run dev
[INFO] PostgreSQL connected: eventsphere@localhost:5432
[INFO] Stripe client initialised (test mode)
[INFO] EventSphere API listening on http://localhost:5000

[INFO]  POST /api/booking 201  user=7c1e...  event=a93f...  qty=2  (184 ms)
[INFO]  Seats reserved: tier "Early Bird" sold 118/150
[INFO]  Stripe PaymentIntent created: pi_3Nx...  amount=99800 currency=inr
[INFO]  Webhook received: payment_intent.succeeded  pi_3Nx...
[INFO]  Booking 5d2b... status pending -> confirmed | QR issued: 3f6a1b9e-...
[INFO]  POST /api/checkin 200  ticket=3f6a1b9e-...  Check-in successful
[WARN]  POST /api/checkin 409  ticket=3f6a1b9e-...  Ticket already used
```

</details>

---

## 8. Project Limitation and Future Scope

<table>
  <tr>
    <th width="50%">⚠️ Current Limitations</th>
    <th width="50%">🚀 Future Scope</th>
  </tr>
  <tr>
    <td valign="top">
      <ul>
        <li><b>Massive concurrent traffic:</b> Flash-sale bursts need queueing &amp; autoscaling.</li>
        <li><b>Multi-currency payments:</b> Single currency per event; no regional tax engine.</li>
        <li><b>Physical security:</b> Validates digital QR only (no turnstile hardware).</li>
        <li><b>Networking depth:</b> Profile-based without AI matchmaking yet.</li>
        <li><b>Platform &amp; alerts:</b> Web-only UI and email-only notifications.</li>
      </ul>
    </td>
    <td valign="top">
      <ul>
        <li><b>AI Matchmaking:</b> Real-time event &amp; attendee ("people to meet") recommendations.</li>
        <li><b>VR &amp; Hybrid Events:</b> Live-stream &amp; immersive virtual venue support.</li>
        <li><b>Blockchain Ticketing:</b> Tamper-proof, verifiable, controlled ticket transfers.</li>
        <li><b>Native Mobile Apps:</b> Offline camera QR check-in &amp; push alerts.</li>
        <li><b>Scale &amp; Integrations:</b> Microservices, seat maps, Google Calendar &amp; LinkedIn.</li>
      </ul>
    </td>
  </tr>
</table>

---

## 9. References

<details>
<summary><b>📚 Official Documentation, Platforms &amp; Books (22 References)</b></summary>

**Official documentation**
1. React Documentation – https://react.dev
2. Next.js Documentation – https://nextjs.org/docs
3. Node.js Documentation – https://nodejs.org/docs
4. Express.js – https://expressjs.com
5. PostgreSQL Documentation – https://www.postgresql.org/docs
6. node-postgres (`pg`) – https://node-postgres.com
7. Stripe API Reference – https://docs.stripe.com/api
8. Stripe Webhooks Guide – https://docs.stripe.com/webhooks
9. MongoDB Documentation (alternative stack) – https://www.mongodb.com/docs
10. Nodemailer – https://nodemailer.com
11. JSON Web Tokens (RFC 7519) – https://datatracker.ietf.org/doc/html/rfc7519
12. OWASP Top Ten – https://owasp.org/www-project-top-ten
13. GDPR Official Text – https://gdpr-info.eu
14. Mermaid Diagram Syntax – https://mermaid.js.org

**Platforms studied**
15. Eventbrite – https://www.eventbrite.com
16. Meetup – https://www.meetup.com
17. LinkedIn Events – https://www.linkedin.com

**Books and articles**
18. Kleppmann, M., *Designing Data-Intensive Applications*, O'Reilly Media.
19. Sommerville, I., *Software Engineering*, Pearson.
20. Pressman, R. S., *Software Engineering: A Practitioner's Approach*, McGraw-Hill.
21. Elmasri, R. and Navathe, S. B., *Fundamentals of Database Systems*, Pearson.
22. Newman, S., *Building Microservices*, O'Reilly Media.

</details>
