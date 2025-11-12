# LogStream — Tutorial (Windows)

This file corrects missing/incorrect steps from the repository and explains how to run the tutorial and tests on Windows using the repository's `.venv` environment.

## Prerequisites
- Python 3.10+ installed
- PowerShell (Windows) or Git Bash for POSIX equivalents

## 1) Create and activate `.venv` (Windows PowerShell)
1. Create venv:
   python -m venv .venv
2. Activate venv in PowerShell:
   .\.venv\Scripts\Activate.ps1

(For cmd.exe, use: `.\.venv\Scripts\activate`)

## 2) Install dependencies
pip install -r requirements.txt

> Tip: add `pytest` to `requirements.txt` for CI / test runs.

## 3) Create configs and input files
1. Create configuration directory and the `configs/logstream.yml` file with the following content (if missing):

```
input_dir: input_logs
database:
  path: data/logs.db
```

2. Create sample input directory and file:
   mkdir input_logs
   echo "[{\"level\": \"INFO\", \"message\": \"hello from tutorial\"}]" > input_logs/log1.json

3. Create `data` directory to allow sqlite file creation:
   mkdir data

## 4) Run the tutorial
Run the pipeline using the provided `main.py`:
   python main.py

When it runs successfully, `data/logs.db` will be created with a `logs` table.

## 5) Run unit tests
Pytest can fail to import local packages if the repository root is not on PYTHONPATH, so choose one of the following:

Option A — set `PYTHONPATH` and run pytest (PowerShell):
   $env:PYTHONPATH = (Get-Location)
   pytest -q test_files

Option B — install the package in editable mode then run tests:
   python -m pip install -e .
   pytest -q test_files

> Recommended for CI: Option B (instead of relying on PYTHONPATH).

## 6) Suggested changes to the repo (optional, recommended)
- Add `configs/logstream.yml` example or add a setup step to create default configs.
- Update `setup.sh` & `run_tests.sh` to include Windows alternatives or create a cross-platform Makefile.
- Update `test_files/test_pipeline.py` to use `tmp_path` for isolated tests (see below):

Example test patch (suggestion):
```
# use tmp_path for temp input dir and SQLite DB
input_dir = tmp_path / "input_logs"
input_dir.mkdir()
input_file = input_dir / "log1.json"
input_file.write_text('[{"level":"INFO","message":"test"}]')

cfg_file = tmp_path / "logstream.yml"
cfg_file.write_text(
    "input_dir: {0}\ndatabase:\n  path: {1}\n".format(input_dir.as_posix(), (tmp_path / 'db.sqlite').as_posix())
)

config = Config(str(cfg_file))
reader = LogReader(config.input_dir)
...
```

---

If you want I can also create the cross-platform `setup.sh`/`run_tests.sh` or patch `test_pipeline.py`.
