# Reflection 05 — Normalization vs Denormalization Benchmarking Studio 

## Take-away 
- Normaization keeps facts correct, while denormalization presents a trade of redeundancy for improved read speed.
-  

## What was good?
- The Counting rows touched (1 vs 4,000) which made the update anomaly concrete, and it holds regardless of how fast the machine is. The integrity check (200000 flat rows = 200000 'job_part' rows) showed that the decomposition lost nothing.

## What was difficult?
- The module's 'SQL' heredocs don't work in PowerShell. I moved all the SQL into a folder for my '.sql' files and ran them with '.read', which also made the benchmark reproducible. The harder part was interpreting the result: A took 62.4 ms and B took 77.3 ms, so B was not faster than A (Interpreted using the median values). The root cause is that 200,000 rows fit in cache, so the joins over 50 machines and 10 parts are cheap, while B pays for wider rows and an index walk. The denormalized table only wins when the join is the expensive part.


## Exploration and show stoppers
-  


## Interaction with peers and instructors
-  


## How did you verify AI suggestions?
-  I always made sure to run any given output on my own device before trusting it and potentially causing errors to occur. 


## Help and extra work
-  