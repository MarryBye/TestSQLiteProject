from database.database import Database

db = Database()
# db.execute("create_users_table")
# db.execute("create_characters_table")
# db.execute("add_user", params=("admin", "SomeAdmin", "3211234545", "admin"))
# db.execute("add_character", params=("Vasya1", "Some Vasya...", 1))
# db.execute("add_character", params=("Vasya2", "Some Vasya...", 1))
# db.execute("add_character", params=("Vasya4", "Some Vasya...", 2))
print(db.execute("get_users"))
print(db.execute("get_characters"))
print(db.execute("get_user_characters", params=(1,)))
print(db.execute("get_user_characters", params=(2,)))