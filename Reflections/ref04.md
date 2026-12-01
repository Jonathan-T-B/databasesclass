# Reflection 04 — Data Integrity, Constraints & Edge Triggers
## What I did
I built a STRICT SQLite schema for machine telemetry, tested
each constraint by trying to break it, made ingestion idempotent with UPSERT,
added alarm and audit triggers, and demonstrated server-less access control.

## Take-away
- the database must not trust its writers
- PRAGMA foreign_keys = ON is required for every connection

## What surprised me
- Foreign Keys being turned off be default

## What was good? 
- while Trying to break the table first iss showed why contraints do matter
- re-running the sql files per task 
-  
  

## What was difficult?
- The Handout doesn´t use PowerShell I needed to translate it 
- Not checking the output contained in commands before running them
-  


## Exploration and shows stoppers 
- I had an issue since I did not name the Folder for Module04 correctly resulting in some files not being found or misplaced. 

## Use of AI
- For Error Diagnostics and explaining questions about the content

## How did you verify AI suggestions?
- I ran everything the LLM gave me myself and compared the output with the claims


