LogStream — Corrected Tutorial and Onboarding

Overview
--------
LogStream is a small Python ETL toolkit that:
- Reads JSON log files from a configured directory.
- Adds timestamps to log entries.
- Stores results in a SQLite database.

This corrected README clarifies setup for both Windows and Unix, fixes missing files, and lists recommended code corrections.

Requirements
------------
- Python 3.10+ (the project is tested with 3.11+)
- git (optional)

Recommended packages (ensure you are in `.venv`):
- pandas
- pyyaml
- pytest
- pytest-asyncio
- aiofiles (optional; recommended)

Setup (cross-platform)
----------------------
1) Create the virtual environment and activate it (Windows PowerShell):

   & "<project-root>\.venv\Scripts\Activate.ps1"

   For Unix/macOS (bash/zsh):

   python -m venv .venv
   source .venv/bin/activate

2) Install dependencies:

   pip install -r requirements.txt
   pip install pytest pytest-asyncio aiofiles

3) Create the config file at `configs/logstream.yml` (example):

   input_dir: input_logs
   database:
     path: test_logs.db

   Important notes: Save the file as UTF-8 without BOM to avoid "UnicodeDecodeError" on Windows.

4) Prepare an example input log file

   mkdir input_logs
   echo '[{"level":"INFO","message":"test"}]' > input_logs/log1.json  (Windows: use single quotes or Powershell Escape)

Running the example
-------------------
- Start a simple run (POSIX / Windows PowerShell):
  & "<project-root>\.venv\Scripts\Activate.ps1"
  python main.py

- After running, you should see `test_logs.db` with a `logs` table containing one record.

Running tests
-------------
- Run with Pytest:
  pytest -v

- Recommended fixes for test isolation: `test_pipeline.py` should use `tmp_path` for both `input_dir` and a temporary DB file to avoid side effects.

Defect summary & fixes applied in code
-------------------------------------
- Add an example config file `configs/logstream.yml` to repository if missing.
- In `logstream/config.py`:
  - Open the YAML file explicitly with UTF-8 encoding, like `open(path, 'r', encoding='utf-8')`.
  - Validate required keys and provide helpful error messages if missing.

- In `logstream/transformer.py`:
  - Use timezone-aware datetime: `from datetime import datetime, timezone` and `datetime.now(timezone.utc).isoformat()`.
  - This addresses the DeprecationWarning for `datetime.utcnow()`.

- In `logstream/sink.py`:
  - The `save_async` method uses pandas `to_sql` (which may block). To keep it asynchronous, use `asyncio.to_thread(lambda: df.to_sql(...))` or `asyncio.get_running_loop().run_in_executor(None, ...)`.

- In `logstream/reader.py`:
  - Use `aiofiles` to read files asynchronously to avoid blocking the event loop.
  - Example: open files via `aiofiles.open(...)` and use `await` when reading.

- Update shell scripts:
  - `setup.sh` and `run_tests.sh` are Linux/bsash style; either provide a PowerShell script or instructions for Windows.

- Fix `requirements.txt` (include pytest and pytest-asyncio) for test runs.

Example Config (Reference)
--------------------------
- Put this content in `configs/logstream.yml` (UTF-8 without BOM):

  input_dir: input_logs
  database:
    path: test_logs.db

Code Snippets for common fixes
-----------------------------
- Suggested `logstream/config.py` changes:

  import yaml
  class Config:
      def __init__(self, path):
          try:
              with open(path, 'r', encoding='utf-8') as f:
                  data = yaml.safe_load(f)
          except FileNotFoundError as e:
              raise FileNotFoundError(f"Config file {path} not found. Please create one with 'input_dir' and 'database.path' keys.") from e
          if not data or 'input_dir' not in data or 'database' not in data or 'path' not in data['database']:
              raise ValueError('Invalid config: expected keys input_dir and database.path')
          self.input_dir = data['input_dir']
          self.db_path = data['database']['path']

- Suggested `logstream/transformer.py` change:

  from datetime import datetime, timezone
  class Transformer:
      """Add UTC timestamps to log records."""
      def add_timestamp(self, records):
          for rec in records:
              rec['timestamp'] = datetime.now(timezone.utc).isoformat()
          return records

- Suggested `logstream/sink.py` change:

  import sqlite3
  import asyncio
  import pandas as pd

  class DatabaseSink:
      def __init__(self, db_path):
          self.db_path = db_path
      async def save_async(self, data):
          df = pd.DataFrame(data)
          # run blocking DB write in a thread so the event loop remains responsive
          loop = asyncio.get_running_loop()
          await loop.run_in_executor(None, lambda: df.to_sql("logs", sqlite3.connect(self.db_path), if_exists='replace', index=False))

Wrap-up
-------
✅ The repo can be run on Windows if the instructions are followed and the example config `configs/logstream.yml` is created.

💡 Tip: Add automated CI tests and include a `README.md` to explain the tutorial steps, example files, and cross-platform setup so users can quickly run and contribute.
