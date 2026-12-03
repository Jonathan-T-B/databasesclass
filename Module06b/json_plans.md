# Task 2: JSON plans

## Plan 1: json_extract(meta, '$.vendor') = 'Fanuc'
(paste your real plan here; expected: SEARCH device USING INDEX ix_device_vendor)

## Plan 2: meta ->> 'vendor' = 'Fanuc'
(paste your real plan here; expected: SCAN device)

## Why does ->> lose the index? (one sentence)
An expression index only matches queries that use the exact same expression; ->> is a different expression, so the planner cannot use ix_device_vendor.

## Session-state shape
Key-value lookup by one key; see kv_compare results (homework).
