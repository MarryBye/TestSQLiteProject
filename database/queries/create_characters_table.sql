CREATE TABLE IF NOT EXISTS characters (
    id INTEGER,
    name VARCHAR(32),
    description VARCHAR(256),
    user_id INTEGER,

    FOREIGN KEY (user_id) REFERENCES users(user_id)
)