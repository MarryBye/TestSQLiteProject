SELECT
    characters.* FROM users
JOIN
    characters ON characters.user_id = users.id
WHERE
    users.id = ?