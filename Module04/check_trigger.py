import os, sqlite3, tempfile, time
from datetime import datetime, timedelta
from pathlib import Path

SQL = Path(__file__).parent / "sql"
N = 10_000
BASE = datetime(2026, 3, 2)

def rows(v):
    return [(2, (BASE + timedelta(seconds=i)).strftime("%Y-%m-%d %H:%M:%S"), v, 1) for i in range(N)]

def run(path, with_trigger, value):
    if path != ":memory:" and os.path.exists(path):
        os.remove(path)
    conn = sqlite3.connect(path)
    conn.executescript((SQL / "01_setup.sql").read_text(encoding="utf-8"))
    conn.executescript((SQL / "04_task3_triggers.sql").read_text(encoding="utf-8"))
    conn.execute("INSERT INTO sensor VALUES (2,'cnc-01','vib_rms','mm/s')")
    if not with_trigger:
        conn.execute("DROP TRIGGER trg_vib_alarm")
    conn.commit()
    data = rows(value)
    t0 = time.perf_counter()
    with conn:
        conn.executemany("INSERT INTO reading(sensor_id, ts, value, interval_s) VALUES (?,?,?,?)", data)
    dt = (time.perf_counter() - t0) * 1000
    alarms = conn.execute("SELECT COUNT(*) FROM alarm").fetchone()[0]
    conn.close()
    return dt, alarms

disk = os.path.join(tempfile.mkdtemp(), "bench.db")
print(f"{'where':8} {'trigger':8} {'value':6} {'ms (best of 3)':>14} {'alarms':>7}")
for where, path in (("memory", ":memory:"), ("disk", disk)):
    for trig in (False, True):
        for val in (2.5, 1.0):   # 2.5 = every row alarms, 1.0 = normal readings
            results = [run(path, trig, val) for _ in range(3)]
            best = min(r[0] for r in results)
            print(f"{where:8} {str(trig):8} {val:<6} {best:14.1f} {results[0][1]:7}")