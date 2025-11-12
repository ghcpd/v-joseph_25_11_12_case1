# LogStream ETL Toolkit

**LogStream** is a lightweight Python ETL (Extract, Transform, Load) toolkit designed for processing log files asynchronously and storing results in an SQLite database.

## Features

- 📂 **Load** log files from a directory
- ⚡ **Transform** data asynchronously with custom processors
- 💾 **Store** results in an SQLite database
- 🔄 **Async/await** support for better performance

## Prerequisites

- Python 3.8 or higher (Python 3.12+ recommended)
- pip (Python package installer)

## Project Structure

```
logstream/
├── logstream/
│   ├── __init__.py         # Package exports
│   ├── config.py           # Configuration loader
│   ├── reader.py           # Log file reader
│   ├── sink.py             # Database sink
│   └── transformer.py      # Data transformer
├── test_files/
│   └── test_pipeline.py    # Test suite
├── configs/
│   └── logstream.yml       # Configuration file (you'll create this)
├── input_logs/             # Input directory (you'll create this)
├── main.py                 # Main entry point
├── requirements.txt        # Python dependencies
├── setup.sh                # Setup script (Linux/Mac)
└── run_tests.sh            # Test script (Linux/Mac)
```

## Installation & Setup

### Step 1: Create Virtual Environment

**On Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**On Linux/Mac (bash):**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note:** The `requirements.txt` includes:
- `pandas` - for data manipulation
- `pyyaml` - for YAML configuration parsing

For running tests, you'll also need:
```bash
pip install pytest
```

### Step 3: Create Required Directories

**On Windows (PowerShell):**
```powershell
mkdir configs
mkdir input_logs
```

**On Linux/Mac (bash):**
```bash
mkdir -p configs input_logs
```

### Step 4: Create Configuration File

Create `configs/logstream.yml` with the following content:

```yaml
input_dir: input_logs
database:
  path: logs.db
```

**Configuration Options:**
- `input_dir`: Directory containing JSON log files to process
- `database.path`: Path to the SQLite database file (will be created automatically)

### Step 5: Create Sample Log Files

Create a sample log file `input_logs/sample.json`:

```json
[
  {"level": "INFO", "message": "Application started"},
  {"level": "ERROR", "message": "Failed to connect to database"},
  {"level": "WARNING", "message": "High memory usage detected"},
  {"level": "INFO", "message": "Request processed successfully"}
]
```

You can create additional log files following the same JSON array format. All `.json` files in the `input_logs` directory will be processed.

## Usage

### Running the Pipeline

With your virtual environment activated, run:

```bash
python main.py
```

This will:
1. Load all `.json` files from the `input_logs` directory
2. Add timestamps to each log record
3. Save the enriched data to the SQLite database specified in your config

### Verifying the Results

You can verify the database was created and populated:

**On Windows (PowerShell):**
```powershell
dir logs.db
```

**On Linux/Mac:**
```bash
ls -lh logs.db
```

To query the database using SQLite:

```bash
sqlite3 logs.db "SELECT * FROM logs LIMIT 5;"
```

## Running Tests

### Install Test Dependencies

```bash
pip install pytest
```

### Run the Test Suite

**On Windows (PowerShell):**
```powershell
python -m pytest -v test_files/
```

**On Linux/Mac:**
```bash
pytest -v test_files/
```

You should see output indicating the tests passed:
```
test_files/test_pipeline.py::test_pipeline PASSED [100%]
```

## Code Examples

### Basic Pipeline Usage

```python
import asyncio
from logstream import LogReader, Transformer, DatabaseSink, Config

async def main():
    # Load configuration
    cfg = Config("configs/logstream.yml")
    
    # Read log files
    reader = LogReader(cfg.input_dir)
    logs = await reader.load_all()
    
    # Transform data
    transformer = Transformer()
    enriched = transformer.add_timestamp(logs)
    
    # Save to database
    sink = DatabaseSink(cfg.db_path)
    await sink.save_async(enriched)
    
    print(f"Processed {len(enriched)} log records")

if __name__ == "__main__":
    asyncio.run(main())
```

### Custom Transformation

You can extend the `Transformer` class to add custom transformations:

```python
from logstream import Transformer

class CustomTransformer(Transformer):
    def filter_errors(self, records):
        """Filter only ERROR level logs"""
        return [r for r in records if r.get("level") == "ERROR"]
    
    def add_severity_score(self, records):
        """Add numerical severity scores"""
        severity_map = {"INFO": 1, "WARNING": 2, "ERROR": 3, "CRITICAL": 4}
        for rec in records:
            rec["severity_score"] = severity_map.get(rec.get("level"), 0)
        return records
```

### Custom Configuration

You can load different configurations for different environments:

```python
# Development
cfg = Config("configs/dev.yml")

# Production
cfg = Config("configs/prod.yml")
```

## API Reference

### Config

```python
Config(path: str)
```

Loads YAML configuration file.

**Attributes:**
- `input_dir` (str): Input directory path
- `db_path` (str): Database file path

### LogReader

```python
LogReader(directory: str)
```

Asynchronously reads JSON log files.

**Methods:**
- `async load_all()`: Returns list of all log records from all `.json` files

### Transformer

```python
Transformer()
```

Transforms log records.

**Methods:**
- `add_timestamp(records: list)`: Adds ISO format timestamp to each record

### DatabaseSink

```python
DatabaseSink(db_path: str)
```

Saves data to SQLite database.

**Methods:**
- `async save_async(data: list)`: Saves records to database using pandas

## Troubleshooting

### Issue: FileNotFoundError for config file

**Error:**
```
FileNotFoundError: [Errno 2] No such file or directory: 'configs/logstream.yml'
```

**Solution:** Make sure you created the `configs` directory and the `logstream.yml` file following Step 3 and Step 4.

### Issue: Empty database or no records

**Problem:** Database is created but contains no records.

**Solution:** Ensure you have `.json` files in the `input_logs` directory with valid JSON array format.

### Issue: ModuleNotFoundError for pandas or yaml

**Error:**
```
ModuleNotFoundError: No module named 'pandas'
```

**Solution:** Make sure your virtual environment is activated and you've run `pip install -r requirements.txt`.

### Issue: Deprecation warning about datetime.utcnow()

**Warning:**
```
DeprecationWarning: datetime.datetime.utcnow() is deprecated
```

**Note:** This is a known issue in the current version. The warning is harmless but will be fixed in a future release. The code will continue to work.

### Issue: Tests fail with "No module named pytest"

**Error:**
```
ModuleNotFoundError: No module named 'pytest'
```

**Solution:** Install pytest: `pip install pytest`

## Development

### Setting Up Development Environment

1. Follow the installation steps above
2. Install additional development dependencies:
   ```bash
   pip install pytest black flake8 mypy
   ```

### Running in Development Mode

You can modify the configuration to use a different database:

```yaml
input_dir: input_logs
database:
  path: dev_logs.db
```

### Adding New Features

The modular design makes it easy to extend:

1. **New Readers:** Create a class similar to `LogReader` for other file formats
2. **New Transformers:** Extend the `Transformer` class with new methods
3. **New Sinks:** Create classes similar to `DatabaseSink` for other storage backends

## Platform Notes

### Windows Users

- Use PowerShell for running commands
- Virtual environment activation: `.venv\Scripts\Activate.ps1`
- Use `mkdir` to create directories
- Use backslashes in paths or forward slashes (both work)

### Linux/Mac Users

- Use bash/zsh for running commands
- Virtual environment activation: `source .venv/bin/activate`
- Use `mkdir -p` to create directories
- Use forward slashes in paths

## Requirements

**Core Dependencies (requirements.txt):**
- pandas >= 1.0.0
- pyyaml >= 5.1

**Test Dependencies (not in requirements.txt):**
- pytest >= 6.0.0

To install all dependencies including test dependencies:
```bash
pip install -r requirements.txt pytest
```

## License

This project is provided as-is for educational and evaluation purposes.

## Support

For issues or questions:
1. Check the Troubleshooting section above
2. Ensure all setup steps were followed correctly
3. Verify your Python version is 3.8 or higher
4. Make sure all required files and directories exist

## Changelog

### Version 1.0.0 (Initial)
- Basic ETL pipeline functionality
- Async log file reading
- Timestamp transformation
- SQLite database storage
- Configuration via YAML
- Basic test suite

