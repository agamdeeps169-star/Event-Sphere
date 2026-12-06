# EventSphere Project Documentation

> **Project:** EventSphere – A Unified Event Discovery, Ticketing and Networking Platform
> **Tech Stack:** React (Next.js) · Node.js + Express · PostgreSQL · Stripe · JWT

---

## 1. Problem Domain

The events ecosystem, covering conferences, workshops, concerts, college fests and community meetups, is large but poorly connected. Three core problems motivate EventSphere.

### 1.1 Fragmentation
Users struggle to find events because listings are spread across many platforms, social media pages, college notice boards and messaging groups. There is no single place to search by interest, location and date, so attendees miss relevant events and organizers miss relevant audiences.

### 1.2 Operational Inefficiency
Organizers typically stitch together disjointed tools: one for ticketing, another for guest lists, a spreadsheet for check-in, social media for promotion and a separate service for emails. This leads to duplicate data entry, reconciliation errors, overbooking, and little insight into how an event is actually performing.

### 1.3 Networking Gaps
Attendees mostly meet people by chance. There is no centralized hub for connecting **before** an event (who else is attending?), **during** it (who shares my interests?) and **after** it (how do I stay in touch?). The value of an event is therefore only partly realized.

**EventSphere** addresses these gaps with one platform that unifies discovery, secure booking, organizer operations, real-time analytics and attendee community features.

---

## 2. Literature Survey

### 2.1 Comparison of Existing Platforms

| Aspect | **Eventbrite** | **Meetup** | **LinkedIn Events** | **EventSphere (proposed)** |
|---|---|---|---|---|
| Primary focus | Ticketing and event discovery | Recurring interest-based groups | Professional networking events | Discovery + ticketing + networking in one hub |
| Ticketing and payments | Strong, built in | Limited; mainly RSVP | Mostly free RSVP | Built-in secure booking with Stripe |
| Organizer tools | Good dashboards, check-in apps | Group management, basic RSVP tracking | Minimal | Unified dashboard with real-time analytics |
| Networking features | Weak (mostly post-registration emails) | Group-based discussion and chat | Strong via professional graph | Pre-, during- and post-event attendee connections |
| Analytics | Sales and attendance reports | Basic attendance counts | Limited | Live registration, revenue and engagement analytics |
| Feedback loop | Basic surveys | Ratings and comments | Limited | Structured post-event reviews feeding organizer insights |
| Typical drawbacks | Service fees per ticket; networking is an afterthought | Organizer subscription; weak ticketing | Not designed for paid events or detailed operations | Scope limited to a first release (see Section 8) |

*Feature descriptions reflect the platforms' general positioning; verify specific details against current official documentation before final submission.*

### 2.2 Gap Analysis

1. **No real-time, AI-powered networking recommendations.** Existing platforms recommend events, but rarely recommend *people* to meet based on shared interests, sessions and goals.
2. **Integration complexity for small organizers.** Small clubs and independent organizers must combine ticketing, email, analytics and check-in tools themselves, which is costly and technically demanding.
3. **Weak feedback loops.** Post-event feedback is usually a disconnected survey rather than data that feeds directly into the organizer's dashboard and future recommendations.
4. **Networking disconnected from ticketing.** Networking tools and ticketing tools live in separate products, so attendee context (what they booked, what they attended) is not used to enable connections.

EventSphere is designed to close these gaps with a single, simple, API-driven platform.

---

## 3. Major Objective and Scope of the Project

### Objectives

1. **Create a unified dashboard** where attendees see discovered events, bookings and connections, and organizers manage events, guests and promotion in one place.
2. **Implement a secure booking system** with seat-safe transactions, payment gateway integration and tamper-resistant digital tickets.
3. **Enable real-time event analytics** for organizers: registrations, revenue, check-ins and audience insights.
4. **Foster community engagement** through attendee profiles, pre- and post-event networking and reviews.

### Scope

**In scope**
- User registration and authentication (attendees and organizers) with attendee profiles.
- Event creation, editing and publishing with categories, venues and ticket tiers.
- Event discovery with search and filters by location, category, date and price.
- Ticket purchasing through a payment gateway, booking confirmation and QR tickets.
- Organizer dashboard: sales, attendance and audience analytics.
- Email notifications (confirmation, reminders, updates).
- Post-event feedback and review system.

**Out of scope (first release)**
- Native mobile apps, VR or virtual-event hosting.
- Multi-currency international payments.
- On-site physical security or access-control hardware integration.

---

## 4. Problem Analysis and Requirement Specification

### Functional Requirements

| ID | Requirement |
|---|---|
| FR1 | **Authentication:** Users register, log in and reset passwords; roles are Attendee, Organizer and Admin. |
| FR2 | **Search and filter:** Events can be searched by keyword and filtered by location, category, date and price. |
| FR3 | **Event management:** Organizers create, edit, publish and cancel events with multiple ticket tiers and capacities. |
| FR4 | **Booking:** Attendees select tickets and quantity; the system reserves seats and prevents overselling. |
| FR5 | **Secure payment:** Payment is processed through a payment gateway (Stripe); booking is confirmed only after verified payment. |
| FR6 | **Ticket issuance:** A unique QR-coded ticket is issued per booked seat and available in the attendee's account. |
| FR7 | **Email notifications:** Booking confirmation, event reminders, and change or cancellation notices. |
| FR8 | **Organizer analytics:** Real-time dashboard with ticket sales, revenue, check-in rate and trends. |
| FR9 | **Attendee profiles:** Users maintain profiles (bio, interests) and can see who is attending (with privacy controls). |
| FR10 | **Check-in:** Organizers validate tickets by QR scan or code entry. |
| FR11 | **Feedback:** After the event, attendees rate and review it; organizers view aggregated feedback. |
| FR12 | **Admin moderation:** Admins manage users, approve or remove events and handle reported content. |

### Non-Functional Requirements

| Category | Requirement |
|---|---|
| **Scalability** | Stateless API servers behind a load balancer; database indexing and caching so the system can scale horizontally. |
| **Data security and privacy** | Passwords hashed with bcrypt; HTTPS everywhere; no card data stored (handled by Stripe); GDPR-aligned practices including consent, data export, account deletion and data minimization. |
| **Responsiveness** | Mobile-first responsive UI that works on phones, tablets and desktops. |
| **Low latency** | Booking and ticket transactions complete in under 2 seconds under normal load; common read APIs respond in under 500 ms. |
| **Reliability** | ACID transactions for booking; idempotent payment webhooks; regular automated backups. |
| **Usability** | Clear flows: discovery to confirmed ticket in a few steps; accessible design. |
| **Maintainability** | Modular code (Auth, Booking, Analytics), documented API, automated tests. |
| **Availability** | Target 99% uptime with health checks and monitoring. |

---

## 5. Detailed Design (Modeling and ERD/DFD)

### 5.1 System Architecture (Client–Server)

A three-tier client-server architecture is used: **Next.js/React** front end, **Node.js (Express)** REST API, and **PostgreSQL** database. PostgreSQL is chosen over a document database because bookings, tickets and payments need strict relational integrity and ACID transactions. Redis (optional) caches popular event lists.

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

### 5.2 Database Design (ERD)

Entities: **User, Organizer, Category, Event, Ticket, Booking, Review.** An Organizer is a profile extension of a User who hosts events. A *Ticket* here is a ticket **type/tier** for an event (for example "Early Bird"). A *Booking* is a purchase by a user, and each booked seat generates a unique QR code stored in the booking's items.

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

**Key constraints and rules**
- `quantity_sold <= quantity_total` enforced in a transaction with row locking, plus a `CHECK` constraint.
- `payment_intent_id` is unique to make payment webhooks idempotent.
- `UNIQUE (user_id, event_id)` on `REVIEW` allows one review per attendee per event, and reviews are allowed only if the user has a confirmed, checked-in booking.
- Indexes on `event(city, start_time)`, `event(category_id)` and `booking(event_id)` support search and analytics.

**Core schema (PostgreSQL)**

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
    API->>DB: BEGIN; lock ticket row; check availability
    API->>DB: Create PENDING booking; reserve seats
    API->>S: Create PaymentIntent
    S-->>API: client_secret
    API-->>UI: client_secret and booking id
    UI->>S: Confirm card payment
    S-->>API: Webhook payment_intent.succeeded
    API->>DB: Mark CONFIRMED; generate QR code
    API->>M: Send confirmation and ticket
    API-->>UI: Booking confirmed
```

Pending bookings that are not paid within a timeout (for example 10 minutes) are automatically cancelled and their seats released.

---

## 6. Coding

### 6.1 Tech Stack Selection

| Layer | Technology | Reason |
|---|---|---|
| Frontend | React with Next.js, Tailwind CSS | Server-side rendering for SEO of event pages, responsive UI |
| Backend | Node.js with Express.js | Fast, widely used, same language as frontend |
| Database | PostgreSQL | ACID transactions and relational integrity for bookings and payments |
| Payments | Stripe API | Secure, PCI-compliant; card data never touches our server |
| Auth | JWT, bcrypt | Stateless, scalable authentication |
| Email | Nodemailer (SMTP) | Simple transactional email |
| Caching (optional) | Redis | Faster event listing queries |
| Tooling | Git, Postman, Jest, Docker | Version control, API testing, unit tests, deployment |

*If you prefer the MERN variant, replace PostgreSQL with MongoDB and use multi-document transactions for booking.*

### 6.2 API Design

| Method | Endpoint | Access | Description |
|---|---|---|---|
| POST | `/api/auth/register` | Public | Register a user |
| POST | `/api/auth/login` | Public | Login and receive JWT |
| GET | `/api/auth/me` | Authenticated | Current user profile |
| PUT | `/api/users/me` | Authenticated | Update attendee profile |
| GET | `/api/events` | Public | Search and filter (`?q=&city=&category=&date=&price=`) |
| GET | `/api/events/:id` | Public | Event details and ticket tiers |
| POST | `/api/organizer/events` | Organizer | Create event |
| PUT | `/api/organizer/event/:id` | Organizer (owner) | Update or publish event |
| DELETE | `/api/organizer/event/:id` | Organizer, Admin | Cancel event |
| POST | `/api/booking` | Attendee | Create booking and payment intent |
| POST | `/api/payments/webhook` | Stripe only | Payment status webhook |
| GET | `/api/booking/me` | Attendee | My bookings and tickets |
| PATCH | `/api/booking/:id/cancel` | Attendee | Cancel booking |
| POST | `/api/checkin` | Organizer | Validate QR and check in |
| GET | `/api/organizer/analytics/:eventId` | Organizer | Sales, revenue, check-in stats |
| POST | `/api/events/:id/reviews` | Attendee | Submit post-event review |
| GET | `/api/events/:id/reviews` | Public | List reviews |
| GET | `/api/admin/users` | Admin | Manage users |

### 6.3 Modules

| Module | Responsibilities |
|---|---|
| **AuthModule** | Registration, login, password hashing, JWT issuance and verification, role-based access control, profile management |
| **EventModule** | Event CRUD, ticket tiers, categories, search and filtering, publishing workflow |
| **BookingModule** | Seat reservation with row locking, Stripe payment intent creation, webhook handling, QR ticket generation, cancellation and refunds, check-in |
| **AnalyticsModule** | Aggregated sales, revenue, check-in and audience metrics for the organizer dashboard; review summaries |
| **NotificationModule** | Booking confirmations, reminders, cancellations via email |
| **CommunityModule** | Attendee profiles, attendee lists with privacy controls, reviews and feedback |

### 6.4 Project Structure

```
eventsphere/
├── client/                         # Next.js front end
│   ├── app/ (or pages/)            # Home, events/[id], dashboard, login
│   ├── components/                 # EventCard, SearchBar, TicketView, Charts
│   ├── lib/                        # API client, auth helpers
│   └── package.json
├── server/
│   ├── src/
│   │   ├── config/                 # db.js, stripe.js, env
│   │   ├── modules/
│   │   │   ├── auth/               # routes, controller, service
│   │   │   ├── events/
│   │   │   ├── booking/
│   │   │   ├── analytics/
│   │   │   └── community/
│   │   ├── middleware/             # authenticate, authorize, validate, errors
│   │   ├── utils/                  # qr.js, mailer.js
│   │   └── app.js
│   ├── tests/
│   └── server.js
├── database/                       # schema.sql, seed.sql
├── .env.example
└── README.md
```

### 6.5 Key Code Samples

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
      amount: Math.round(total * 100),   // smallest currency unit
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

**Stripe webhook – confirm booking and issue QR (`modules/booking/webhook.controller.js`)**

```javascript
const crypto = require('crypto');
const stripe = require('../../config/stripe');
const pool = require('../../config/db');

exports.handleWebhook = async (req, res) => {
  let event;
  try {
    event = stripe.webhooks.constructEvent(
      req.body,                                  // raw body
      req.headers['stripe-signature'],
      process.env.STRIPE_WEBHOOK_SECRET
    );
  } catch (err) {
    return res.status(400).send('Invalid signature');
  }

  if (event.type === 'payment_intent.succeeded') {
    const qr = crypto.randomUUID();
    // Idempotent: only updates a booking still pending
    await pool.query(
      `UPDATE bookings SET status = 'confirmed', qr_code = $1
        WHERE payment_intent_id = $2 AND status = 'pending'`,
      [qr, event.data.object.id]
    );
    // enqueue confirmation email here
  }
  res.json({ received: true });
};
```

**Search and filter (`modules/events/events.service.js`)**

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

### 6.6 Setup Instructions

```bash
git clone <repository-url> && cd eventsphere

# Database
createdb eventsphere
psql eventsphere < database/schema.sql
psql eventsphere < database/seed.sql

# Environment (.env in /server)
#   DATABASE_URL=postgres://user:pass@localhost:5432/eventsphere
#   JWT_SECRET=<long-random-string>
#   STRIPE_SECRET_KEY=sk_test_...
#   STRIPE_WEBHOOK_SECRET=whsec_...
#   SMTP_HOST / SMTP_USER / SMTP_PASS

# Run
cd server && npm install && npm run dev      # API on :5000
cd client && npm install && npm run dev      # UI on :3000

# Forward Stripe webhooks locally
stripe listen --forward-to localhost:5000/api/payments/webhook
```

---

## 7. Snapshots Output

### 7.1 UI/UX Wireframes

*Low-fidelity wireframes. Replace or supplement with final screenshots or Figma exports from the running application.*

**Home Page**

```
+--------------------------------------------------------------+
|  EventSphere     [ Search events... ] [City v] [Search]  Login|
+--------------------------------------------------------------+
|  Categories:  [Music] [Tech] [Workshops] [Sports] [Community] |
|                                                              |
|  Featured Events                                             |
|  +-------------+  +-------------+  +-------------+           |
|  |  [banner]   |  |  [banner]   |  |  [banner]   |           |
|  |  Event name |  |  Event name |  |  Event name |           |
|  |  Date, City |  |  Date, City |  |  Date, City |           |
|  |  From Rs.499|  |  Free       |  |  From Rs.999|           |
|  +-------------+  +-------------+  +-------------+           |
|                                                              |
|  Filters: Date [__] Price [____] Category [____]             |
|  Upcoming near you  ...  (event cards grid)                  |
+--------------------------------------------------------------+
```

**Event Detail View**

```
+--------------------------------------------------------------+
|  [ Large banner image ]                                      |
|  Event Title                         * 4.6 (128 reviews)     |
|  Date | Time | Venue, City | Organizer: Org Name             |
+------------------------------------------+-------------------+
|  About this event                        |  Tickets          |
|  Description text ...                    |  Early Bird Rs.499|
|                                          |  [ - 1 + ]        |
|  Agenda / Speakers                       |  General  Rs.799  |
|                                          |  [ - 0 + ]        |
|  Who's attending (public profiles)       |  Total: Rs.499    |
|  (o)(o)(o)(o) +120 others                |  [ Book Now ]     |
|                                          |  12 seats left    |
|  Reviews                                 |                   |
+------------------------------------------+-------------------+
```

**Organizer Dashboard**

```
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
|  Recent Bookings                                             |
|  Name        Tier        Qty   Amount    Status              |
|  A. Sharma   Early Bird   2    Rs.998    Confirmed           |
+--------------------------------------------------------------+
```

**Additional screens to capture:** Login/Sign-up, Checkout with Stripe payment form, Booking confirmation with QR ticket, My Bookings, Attendee Profile, Review form, Check-in screen, Admin panel.

### 7.2 Terminal / Logs

*Sample output showing what a healthy run looks like. Replace with your own captured logs.*

**Server start and database connection**

```
$ npm run dev
[nodemon] starting `node server.js`
[INFO] Environment: development
[INFO] PostgreSQL connected: eventsphere@localhost:5432
[INFO] Stripe client initialised (test mode)
[INFO] SMTP transporter verified
[INFO] EventSphere API listening on http://localhost:5000
```

**Booking and payment flow**

```
[INFO]  POST /api/booking 201  user=7c1e...  event=a93f...  qty=2  (184 ms)
[INFO]  Seats reserved: tier "Early Bird" sold 118/150
[INFO]  Stripe PaymentIntent created: pi_3Nx...  amount=99800 currency=inr
[INFO]  Webhook received: payment_intent.succeeded  pi_3Nx...
[INFO]  Booking 5d2b... status pending -> confirmed
[INFO]  QR ticket issued: 3f6a1b9e-...-c20d
[INFO]  Confirmation email sent to a.sharma@example.com
```

**Sample payment API response (test mode, abbreviated)**

```json
{
  "id": "pi_3NxExample",
  "object": "payment_intent",
  "amount": 99800,
  "currency": "inr",
  "status": "succeeded",
  "metadata": { "eventId": "a93f...", "quantity": "2" }
}
```

**Check-in and error handling**

```
[INFO]  POST /api/checkin 200  ticket=3f6a1b9e-...  Check-in successful
[WARN]  POST /api/checkin 409  ticket=3f6a1b9e-...  Ticket already used
[WARN]  POST /api/booking 409  Sold out: tier "Early Bird"
```

---

## 8. Project Limitation and Future Scope

### Limitations

- **Massive concurrent traffic:** Flash-sale scenarios (for example a popular concert opening) would require advanced load balancing, queueing and autoscaling, beyond the current deployment.
- **Multi-currency international payments:** Only a single currency per event is supported; currency conversion, regional tax rules and cross-border payouts are not handled.
- **Physical security management:** The system validates digital tickets only. It does not integrate with turnstiles, crowd control, ID verification or on-site safety management.
- **Networking depth:** Networking is based on profiles and interests with no intelligent matching in this version.
- **Platform reach:** Web only, with no native mobile apps or offline check-in.
- **Notifications:** Email only, with no SMS or push support.

### Future Scope

- **AI-driven suggestions:** Personalized event recommendations and real-time "people you should meet" matching based on interests, bookings and attendance history.
- **Virtual Reality (VR) and hybrid event support:** Immersive virtual venues and live-stream integration for remote attendees.
- **Blockchain-based verifiable ticketing:** Tamper-proof, transferable tickets that reduce fraud and enable controlled resale.
- **Native mobile apps** with camera QR scanning and offline mode.
- **Multi-currency and global payments,** including localized payment methods and automated tax handling.
- **Scalability upgrades:** Microservices, message queues, CDN, read replicas and Kubernetes autoscaling.
- **Reserved seating** with interactive seat maps.
- **Calendar and social integrations** (Google Calendar, LinkedIn sharing).

---

## 9. References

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
