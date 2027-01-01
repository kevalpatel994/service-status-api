CREATE TABLE line_status (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    line_id TEXT NOT NULL,
    checked_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP NOT NULL,
    line_name TEXT NOT NULL,
    severity SMALLINT NOT NULL,
    description TEXT NOT NULL,
    category TEXT,
    reason TEXT
);
