# Personal Expense Tracker: Build Log

Entries 1 to 8 were reconstructed on 14 December 2026 from the commit history, the project handoff notes and the documentation chats, so they are shorter than a log written in the moment. New entries go at the bottom.

## Entry 1: Started with a bare FastAPI app and a health check (24 May 2026)

**The first commit was a virtual environment, a .gitignore and a root endpoint that returns a message, nothing more.** The point of the project was to understand every line rather than generate a working app in one go, so the first milestone was just proving that FastAPI and Uvicorn ran on Windows and answered a request. The .gitignore went in before any code so that venv/ and, later, .env could never be committed by accident.

## Entry 2: Used Supabase's Session Pooler instead of the direct connection (24 May 2026)

**Connected through Supabase's Session Pooler rather than the direct connection string, for IPv4 compatibility.** Supabase's direct connection is IPv6 only on the free tier, while the Session Pooler is reachable over IPv4, so the pooler string is the one that works from a typical home connection. The switch needed no code change, only a different DATABASE_URL, and the README says to use the pooler string so the next setup does not trip on it. The connection string lives in .env and is loaded with python-dotenv, which kept credentials out of the code from the first commit that touched the database.

## Entry 3: Split the code into database, models, schemas and main (24 May 2026)

**Kept the database engine, the table definitions, the request and response shapes, and the routes in four separate files.** It would have been faster to put everything in main.py, but separating them made each concept easier to learn on its own: the SQLAlchemy model describes the table, the Pydantic schema describes what a client may send and what it gets back, and the route only connects the two. Tables are created at startup with Base.metadata.create_all, which is fine for a single-user project and avoids learning a migration tool before it is needed.

## Entry 4: Made the server own the id and the timestamp (24 May 2026)

**The create endpoint accepts what was spent, on what and how, and nothing else; the database assigns the id and the server stamps the time.** Letting a client send its own datetime would mean the record reflects whatever the client claims rather than when the entry was made, and letting it send an id invites collisions. TransactionCreate therefore has no id or datetime field, while TransactionResponse returns both. POST returns 201 so the status code says a resource was created rather than just that the request worked.

## Entry 5: Finished read, update and delete with filters and 404s (28 May 2026)

**GET /transactions takes optional category and payment_medium filters, and PUT and DELETE return 404 when the id does not exist.** Filters are applied by building the query step by step, adding a where clause only when a parameter is present, which keeps one endpoint instead of one per filter. The update and delete routes look the record up first and raise an HTTPException with a 404 when it is missing, so a caller gets a clear answer instead of a server error. Filtering is case sensitive for now, which is why the handoff notes call for storing categories in lowercase and later moving to case-insensitive matching.

## Entry 6: Left payment_source as free text for now, with a table planned (June 2026)

**payment_source stayed an optional string to keep moving, knowing it will drift.** "HDFC CC", "HDFC Credit Card" and "hdfc cc" would become three different things in any report. The planned fix is a payment sources table with its own CRUD endpoints and a foreign key from transactions, which is the next build step. Doing it later was a deliberate trade: the first goal was a complete CRUD loop on one table, and the relationship between two tables is a separate concept worth learning on its own.

## Entry 7: Wrote README and PRODUCT docs to match the Vaani convention (27 June 2026)

**Added a README for what the project is and how to run it, and a PRODUCT doc for why each schema decision was made.** Writing PRODUCT.md surfaced an open question worth recording: amount is stored as a float, and money should really be stored as an integer number of paise to avoid floating-point rounding. That is left open in PRODUCT.md rather than decided silently. The same pass noticed that the uvicorn runner block sat in the middle of main.py rather than at the bottom; it works, but reads oddly.

## Entry 8: Became the backend that Vaani writes to by voice (June to July 2026)

**Vaani Mk1 now records expenses by voice by posting to this API, which made the schema a real contract with a second client.** The most useful lesson came from the Vaani side: Vaani was collecting a payment_mode field that this API does not have, and because Pydantic ignores unknown fields by default, the POST succeeded while silently dropping the value. The fix was made in Vaani (it now fills payment_source, the field that exists), but it is a reminder that a lenient schema can hide a client's mistake. Rejecting unknown fields here is worth considering once there are more callers. The project was renamed from Personal Finance Tracker to Personal Expense Tracker in the same period, since it only tracks spending.
