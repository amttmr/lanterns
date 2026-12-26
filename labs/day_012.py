import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE examples (id TEXT PRIMARY KEY, label TEXT)")
db.execute("INSERT INTO examples VALUES (?, ?)", ("q1", "loans"))
sql = "SELECT count(*) FROM examples WHERE label = ?"
print(db.execute(sql, ("loans",)).fetchone()[0])
db.close()
