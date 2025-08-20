CREATE TABLE IF NOT EXISTS users (
    id INTEGER,
    login VARCHAR(32) UNIQUE,
    username VARCHAR(32),
    password VARCHAR(256),
    status VARCHAR(16),

    PRIMARY KEY (id),
    CHECK (status IN ("user", "admin"))
)