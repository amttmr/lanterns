import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE tickets (proposal TEXT UNIQUE, id TEXT)")
for _ in range(2):
    with db:
        db.execute("INSERT OR IGNORE INTO tickets VALUES (?, ?)",
                   ("p1", "T-001"))
print(db.execute("SELECT * FROM tickets").fetchall())
db.close()
