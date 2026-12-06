-- Event Sphere: Supabase PostgreSQL Schema & Row-Level Security Policies

CREATE TABLE users (
    user_id UUID PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    full_name TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'student' CHECK (role IN ('student', 'organizer', 'admin')),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE user_profiles (
    profile_id SERIAL PRIMARY KEY,
    user_id UUID UNIQUE NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    department TEXT NOT NULL,
    semester INT CHECK (semester BETWEEN 1 AND 8),
    skills TEXT[] DEFAULT '{}',
    interests TEXT[] DEFAULT '{}',
    team_size INT DEFAULT 1,
    has_pitch_deck BOOLEAN,
    has_campus_id BOOLEAN DEFAULT TRUE,
    busy_dates DATE[] DEFAULT '{}',
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE events (
    event_id SERIAL PRIMARY KEY,
    code TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    mode TEXT NOT NULL CHECK (mode IN ('Online', 'Offline', 'Hybrid')),
    venue TEXT,
    event_date DATE NOT NULL,
    registration_deadline DATE,
    capacity INT NOT NULL DEFAULT 100,
    seats_left INT NOT NULL DEFAULT 100,
    status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'draft', 'cancelled', 'completed')),
    last_verified DATE NOT NULL DEFAULT CURRENT_DATE
);

CREATE TABLE event_rules (
    rule_id SERIAL PRIMARY KEY,
    event_id INT NOT NULL REFERENCES events(event_id) ON DELETE CASCADE,
    field TEXT NOT NULL,
    operator TEXT NOT NULL CHECK (operator IN ('LTE', 'GTE', 'EQ', 'IN')),
    value TEXT NOT NULL,
    label TEXT NOT NULL
);

CREATE TABLE event_perks (
    perk_id SERIAL PRIMARY KEY,
    event_id INT NOT NULL REFERENCES events(event_id) ON DELETE CASCADE,
    perk_type TEXT NOT NULL,
    description TEXT NOT NULL
);

CREATE TABLE event_documents (
    doc_id SERIAL PRIMARY KEY,
    event_id INT NOT NULL REFERENCES events(event_id) ON DELETE CASCADE,
    document_name TEXT NOT NULL,
    mandatory BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE event_sources (
    source_id SERIAL PRIMARY KEY,
    event_id INT NOT NULL REFERENCES events(event_id) ON DELETE CASCADE,
    url TEXT NOT NULL,
    authority_rank INT NOT NULL CHECK (authority_rank BETWEEN 1 AND 5),
    published_on DATE NOT NULL
);

CREATE TABLE event_updates (
    update_id SERIAL PRIMARY KEY,
    event_id INT NOT NULL REFERENCES events(event_id) ON DELETE CASCADE,
    field_changed TEXT NOT NULL,
    old_value TEXT,
    new_value TEXT NOT NULL,
    source_url TEXT,
    review_status TEXT NOT NULL DEFAULT 'pending' CHECK (review_status IN ('pending', 'approved', 'rejected')),
    detected_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE user_matches (
    match_id SERIAL PRIMARY KEY,
    user_id UUID NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    event_id INT NOT NULL REFERENCES events(event_id) ON DELETE CASCADE,
    status TEXT NOT NULL CHECK (status IN ('ELIGIBLE', 'POTENTIAL', 'NOT_ELIGIBLE')),
    reasons JSONB NOT NULL,
    computed_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (user_id, event_id)
);

CREATE TABLE registrations (
    registration_id SERIAL PRIMARY KEY,
    user_id UUID NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    event_id INT NOT NULL REFERENCES events(event_id) ON DELETE CASCADE,
    qr_token TEXT UNIQUE NOT NULL,
    checked_in BOOLEAN NOT NULL DEFAULT FALSE,
    registered_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (user_id, event_id)
);

CREATE TABLE saved_events (
    user_id UUID NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    event_id INT NOT NULL REFERENCES events(event_id) ON DELETE CASCADE,
    saved_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (user_id, event_id)
);

-- Enable Row-Level Security on user-owned tables
ALTER TABLE user_profiles ENABLE ROW LEVEL SECURITY;
ALTER TABLE user_matches ENABLE ROW LEVEL SECURITY;
ALTER TABLE registrations ENABLE ROW LEVEL SECURITY;
ALTER TABLE saved_events ENABLE ROW LEVEL SECURITY;

CREATE POLICY profile_owner ON user_profiles
    USING (user_id = auth.uid());

CREATE POLICY matches_owner ON user_matches
    USING (user_id = auth.uid());

CREATE POLICY registrations_owner ON registrations
    USING (user_id = auth.uid());

CREATE POLICY saved_events_owner ON saved_events
    USING (user_id = auth.uid());
