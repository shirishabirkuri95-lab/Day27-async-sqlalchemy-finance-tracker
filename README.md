# Day 27 - Asyncio + SQLAlchemy ORM Finance Tracker
Handles 75,000 records.

## Design
- Task 1: asyncio + aiohttp, gather(), semaphore, timeout
- Task 2: SQLAlchemy ORM, User/Category/Transaction, One-to-Many, ForeignKey, bulk insert

## Run (One Command)
python generate_data.py && python async_downloader.py && python main.py

## Test
pytest tests/ -v

## Trade-offs
Asyncio: high concurrency, low memory vs threads. ORM: safe, clean, no SQL injection vs raw SQL speed. Bulk insert for 75k performance.

## Security
No hardcoded secrets, config.json outside code, input validation, parameterized ORM queries prevent SQL injection.
