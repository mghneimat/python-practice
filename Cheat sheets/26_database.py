"""
TOPIC: Databases with SQL (sqlite3)
WHAT:  Run SQL queries from Python
USE:   Check that the data behind the UI or API is correct

sqlite3 is built in. Other databases need their own package,
but connect, execute and fetch work in a similar way.
"""
import sqlite3

# === 1. CONNECT ===
# ":memory:" is a temporary database, good for practice.
con = sqlite3.connect(":memory:")
# Row lets you read columns by name
con.row_factory = sqlite3.Row
cur = con.cursor()

# === 2. CREATE TABLE ===
cur.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, status TEXT, total REAL)")

# === 3. INSERT ===
# Use ? placeholders: this prevents SQL injection.
cur.execute("INSERT INTO orders (status, total) VALUES (?, ?)", ("new", 10.0))
# executemany(): many rows at once
cur.executemany("INSERT INTO orders (status, total) VALUES (?, ?)",
                [("paid", 20.0), ("paid", 5.0)])
# commit(): save the changes
con.commit()

# === 4. READ ===
# fetchone(): first row, or None
row = cur.execute("SELECT * FROM orders WHERE id = ?", (1,)).fetchone()
print(row["status"], row["total"])    # new 10.0

# fetchall(): all rows as a list
rows = cur.execute("SELECT id FROM orders ORDER BY id").fetchall()
print([r["id"] for r in rows])        # [1, 2, 3]

# fetchmany(n): the next n rows
print(len(cur.execute("SELECT * FROM orders").fetchmany(2)))  # 2

# === 5. SUMMARIZE ===
# Compare totals in the database with what the app shows.
sql = "SELECT status, COUNT(*), SUM(total) FROM orders GROUP BY status ORDER BY status"
print([tuple(r) for r in cur.execute(sql)])  # [('new', 1, 10.0), ('paid', 2, 25.0)]

# === 6. UPDATE AND DELETE ===
# rowcount: number of rows changed
cur.execute("UPDATE orders SET status = ? WHERE id = ?", ("paid", 1))
print(cur.rowcount)                   # 1
cur.execute("DELETE FROM orders WHERE id = ?", (3,))
con.commit()

# === 7. TRANSACTIONS ===
# "with con" commits on success and rolls back on error.
try:
    with con:
        con.execute("DELETE FROM orders")
        raise ValueError("stop")
except ValueError:
    pass
print(con.execute("SELECT COUNT(*) FROM orders").fetchone()[0])  # 2

# close(): "with con" does not close the connection
con.close()

# === 8. GOTCHAS ===
# Never build SQL with f-strings and user input.
# UPDATE or DELETE without WHERE affects every row.
