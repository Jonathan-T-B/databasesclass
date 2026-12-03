# Kortmann decision record

| Workload | Engine | Why | Evidence | Cost accepted | What breaks if stale/missing? |
|---|---|---|---|---|---|
| Month-end report over two years | Parquet + DuckDB | A 2M-row scan is ~100x faster than the operational SQLite; the writer stays free | 6a: ~600 ms -> ~6 ms; Parquet 2.3 MB | A nightly export; one day of staleness | Rebuild the Parquet; the report shows the last complete day |
| Sensor/job ingest, every 30 s, crash must not lose rows | SQLite | ACID on one machine, idempotent UPSERT | Module 4: UPSERT, double-run row count = ___, constraint = ___ | One writer at a time | (fill in) |
| Vendor metadata that gains fields | SQLite + JSON column | No migration per new field; join to machine stays cheap | json_bench: SEARCH with json_extract index vs SCAN with ->> | No column typing; index matches the exact expression only | (fill in) |
| Dashboard session state | (decide after kv_compare) | | reference | | |
| (optional) Concurrent users on the network | PostgreSQL | Server arbitrates concurrent writers | Task 1: ___ | A server to run; a new failure mode | (fill in) |

## If Kortmann could run only one engine, which would it be, and what would break first?
(your answer, defended with your numbers)

## Defence notes
- Questions the other pod asked:
- What changed and why (the one row I changed):
