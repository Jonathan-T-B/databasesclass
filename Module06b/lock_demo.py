"""Two writers, one SQLite file: the local version of the lock lesson."""
import sqlite3
from pathlib import Path

db = Path(__file__).parent / "lock_demo.db"
a = sqlite3.connect(db, timeout=0, isolation_level=None)
b = sqlite3.connect(db, timeout=0, isolation_level=None)

a.execute("DROP TABLE IF EXISTS machine")
a.execute("""CREATE TABLE machine(
    machine_id INTEGER PRIMARY KEY,
    site TEXT NOT NULL,
    parts_produced INTEGER NOT NULL DEFAULT 0) STRICT""")
a.execute("INSERT INTO machine VALUES (1, 'guetersloh', 0)")

a.execute("BEGIN IMMEDIATE")
a.execute("UPDATE machine SET parts_produced = parts_produced + 1 WHERE machine_id = 1")
print("Writer A holds the write lock...")
try:
    b.execute("BEGIN IMMEDIATE")
    b.execute("UPDATE machine SET parts_produced = parts_produced + 1 WHERE machine_id = 1")
    print("Writer B succeeded (unexpected)")
except sqlite3.OperationalError as e:
    print("Writer B failed:", e)
a.execute("COMMIT")
print("After A commits:", a.execute("SELECT * FROM machine").fetchall())
