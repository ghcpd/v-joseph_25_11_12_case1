# LogStream ETL Toolkit

A modern toolkit to extract, transform, and load structured logs asynchronously.

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Configuration

```bash
mkdir -p configs
cat <<EOF > configs/logstream.yml
input_dir: input_logs
database:
  path: data/logs.sqlite
EOF
```

## Prepare Input

```bash
mkdir -p input_logs data
echo '[{"level": "INFO", "message": "Server started"}]' > input_logs/log1.json
echo '[{"level": "ERROR", "message": "Connection failed"}]' > input_logs/log2.json
```

## Run Example

```bash
python main.py
```

## Notes
- Requires Python 3.9+
- Dependencies: pandas, pyyaml
- Output stored in data/logs.sqlite
