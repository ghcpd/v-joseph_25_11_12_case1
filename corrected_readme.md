# LogStream - Tutorial (Corrected)

This README provides cross-platform setup steps, configuration, and instructions to run the LogStream example and unit tests.

## Overview
LogStream is a small ETL toolkit that:
- loads log files from a directory (JSON files),
- transforms them (async),
- stores results in an SQLite database using `pandas.DataFrame.to_sql`.

This guide assumes you are using the repository root where `main.py` and `test_files/` are located.

---

## Requirements
- Python 3.8+ (3.13 tested)
- Git (if cloning repository)

The project's runtime dependencies are captured in `requirements.txt`. Tests depend on `pytest` and `pytest-asyncio`.

Suggested to install dependencies into a dedicated virtual environment (`.venv`).

---

## 1) Setup the virtual environment (cross-platform)

Bash / Linux / macOS
  - python3 -m venv .venv
  - source .venv/bin/activate
  - python -m pip install --upgrade pip
  - pip install -r requirements.txt
  - pip install pytest pytest-asyncio  # test dependencies

Windows (PowerShell)
  - python -m venv .venv
  - & ".\.venv\Scripts\Activate.ps1"
  - python -m pip install --upgrade pip
  - pip install -r requirements.txt
  - pip install pytest pytest-asyncio  # test dependencies

Windows (cmd)
  - python -m venv .venv
  - .venv\Scripts\activate.bat
  - python -m pip install --upgrade pip
  - pip install -r requirements.txt
  - pip install pytest pytest-asyncio  # test dependencies

---

## 2) Configuration
The project expects a YAML config file at `configs/logstream.yml` by default (both `main.py` and tests reference it). If it does not exist, create it with the following content:

```yaml
input_dir: input_logs
database:
  path: logs.db
```

- `input_dir` - directory where JSON log files are located (expected file format: JSON arrays containing records).
- `database.path` - SQLite database path to write to.

Create the `configs/` directory if it doesn't exist:

  - mkdir configs
  - create `configs/logstream.yml` (see above sample)

---

## 3) Create sample log files

Example:

  - mkdir input_logs
  - echo "[{\"level\": \"INFO\", \"message\": \"Hello\"}]" > input_logs/log1.json

Alternatively, create these files with any text editor.

---

## 4) Run the example

With the venv active, run:

  - python main.py

After running, `database.path` (defaults to `logs.db`) should exist and contain a `logs` table.

---

## 5) Run tests

With venv active:

  - pytest -v test_files/

or
  - python -m pytest -v test_files/

---

## 6) Issues / Fixes made during walkthrough

- `configs/logstream.yml` was missing; create using the sample YAML above.
- `requirements.txt` should include additional test packages (`pytest`, `pytest-asyncio`) or a `requirements-dev.txt`; tests will fail otherwise.
- `setup.sh` and `run_tests.sh` were POSIX/Bash only; on Windows use the PowerShell commands above or create a `setup.ps1`/`run_tests.ps1` equivalent.
- `Transformer.add_timestamp` uses `datetime.utcnow()` which now shows a deprecation warning; prefer using timezone-aware datetimes in the code:

  ```python
  from datetime import datetime, timezone
  rec["timestamp"] = datetime.now(timezone.utc).isoformat()
  ```

---

## 7) Optional: Make setup and run scripts cross-platform

- Convert `setup.sh` to a cross-platform script using Python commands only, or add a `setup.ps1` for Windows.
- Convert `run_tests.sh` to invoke `python -m pytest` instead of relying on activating a virtual environment within a shell script.

---

## 8) Notes
- The `LogReader` reads JSON files and expects them to be arrays of objects. If your logs are newline-delimited JSON or single JSON objects per file, update `LogReader.load_all` to parse accordingly.
- The code uses `pandas.DataFrame.to_sql(...)` with `if_exists="replace"` - the database file will be overwritten every run; adjust as needed.

---

If you want, I can also patch the repository with the small code fixes (e.g., timezone-aware timestamp) and provide Windows-friendly setup/run scripts.
