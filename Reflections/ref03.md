# Reflection 03 — LLM-assisted SQL & query profiling

## What I did
Built a strict SQLite schema with CHECK, UNIQUE, and FOREIGN KEY constraints. Additionally i generated a query with a LLM and checked its outputs to see if they were correct.  

## What surprised me
I was suprised that text was accepted in a REAL column and also CHECK with NULL passing (this is becaus NULL just means "unknown" and not "false" here) 

## How I verified AI output
I did not just accept the LLMs outouts as true and ran each one myself.
- CLAIM: foreign keys are always enforced in SQLite
  - TEST: I turned PRAGMA foreign_keys off and inserted sensor 99 
    - Conclusion: incorrect, it is per connection and not turned on by default
- 
## What I would do differently
- Run the foreign key check after every ingest to avoid any possibility of any tool writing orphan rows due to forgetting the PRAGMA.
-  
## Open questions
- 