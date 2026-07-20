import sqlite3

connection = sqlite3.connect("hello.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY,
    text TEXT
)
""")

cursor.execute("""
INSERT INTO messages (text)
VALUES (?)
""", ("Hello, world!!",))

connection.commit()

cursor.execute("""
SELECT id, text
FROM messages
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

connection.close()
