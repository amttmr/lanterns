import sqlite3
db = sqlite3.connect(":memory:")
sql = '''WITH labels(k) AS (VALUES ('hours'), ('loans')),
items(k) AS (VALUES ('loans'), ('loans'))
SELECT labels.k, count(items.k) FROM labels
LEFT JOIN items ON labels.k=items.k
GROUP BY labels.k ORDER BY labels.k'''
print(db.execute(sql).fetchall())
db.close()
