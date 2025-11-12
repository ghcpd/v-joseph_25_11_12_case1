# LogStream ETL Toolkit

A Python-based asynchronous ETL (Extract, Transform, Load) toolkit for processing log files and storing them in SQLite databases.

## Features

- **Asynchronous Log Loading**: Load multiple JSON log files concurrently
- **Data Transformation**: Add timestamps and enrich log data
- **Database Storage**: Persist processed logs to SQLite with pandas integration
- **Configuration Management**: YAML-based configuration for flexible deployments
- **Cross-Platform Support**: Works on Windows, macOS, and Linux

## Requirements

- Python 3.10 or higher
- pandas
- pyyaml
- pytest (for running tests)

## Installation

### Step 1: Clone or Set Up the Project

```bash
# Navigate to the project directory
cd logstream-project
```

### Step 2: Create and Activate Virtual Environment

#### On Windows (PowerShell):
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

#### On Windows (Command Prompt):
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

#### On macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `pandas` - Data manipulation and DataFrame operations
- `pyyaml` - YAML configuration file parsing
- `pytest` - Testing framework for running the test suite

## Project Structure

```
logstream/
├── __init__.py           # Package exports
├── config.py             # Configuration loader
├── reader.py             # Log file reader
├── transformer.py        # Data transformation
└── sink.py               # Database output
configs/
└── logstream.yml         # Configuration file (see Configuration section)
input_logs/              # Directory for input log files (create this)
├── log1.json
├── log2.json
└── ...
test_files/
└── test_pipeline.py      # Integration tests
main.py                   # Main application entry point
requirements.txt          # Python dependencies
```

## Configuration

Create a configuration file at `configs/logstream.yml`:

```yaml
input_dir: input_logs
database:
  path: logs.db
```

**Configuration Parameters:**
- `input_dir`: Directory containing JSON log files to process
- `database.path`: Path where SQLite database will be created

### Sample Log Files

Create sample log files in `input_logs/` directory. Each file should contain a JSON array of log records.

**Example: input_logs/log1.json**
```json
[
  {"level": "INFO", "message": "Application started"},
  {"level": "DEBUG", "message": "Configuration loaded"}
]
```

**Example: input_logs/log2.json**
```json
[
  {"level": "WARNING", "message": "Slow query detected"},
  {"level": "ERROR", "message": "Connection timeout"}
]
```

## Quick Start

### 1. Prepare Sample Data

Create the required directories and files:

```bash
# Create directories
mkdir configs
mkdir input_logs

# Create configuration file (configs/logstream.yml)
# See Configuration section above

# Create sample log files (input_logs/log1.json, etc.)
# See Sample Log Files section above
```

### 2. Run the Main ETL Pipeline

```bash
python main.py
```

**What this does:**
1. Reads all JSON files from `input_logs/` directory
2. Adds timestamps to each record
3. Stores processed logs in SQLite database (`logs.db`)

### 3. Verify Results

Check that `logs.db` file was created:

```bash
# On Windows
dir logs.db

# On macOS/Linux
ls -la logs.db
```

### 4. Run Tests

```bash
pytest -v test_files/
```

Expected output:
```
test_files/test_pipeline.py::test_pipeline PASSED [100%]
```

## API Reference

### LogReader

Loads JSON log files from a directory.

```python
from logstream import LogReader

reader = LogReader("input_logs")
logs = await reader.load_all()  # Returns list of log records
```

**Parameters:**
- `directory` (str): Path to directory containing JSON log files

### Transformer

Adds timestamps to log records.

```python
from logstream import Transformer

transformer = Transformer()
enriched_logs = transformer.add_timestamp(logs)
```

**Methods:**
- `add_timestamp(records)`: Adds ISO 8601 timestamp to each record

### DatabaseSink

Stores processed logs in SQLite database.

```python
from logstream import DatabaseSink

sink = DatabaseSink("logs.db")
await sink.save_async(enriched_logs)
```

**Parameters:**
- `db_path` (str): Path to SQLite database file

**Methods:**
- `save_async(data)`: Asynchronously saves records to database

### Config

Loads configuration from YAML file.

```python
from logstream import Config

config = Config("configs/logstream.yml")
print(config.input_dir)   # Returns: "input_logs"
print(config.db_path)      # Returns: "logs.db"
```

## Complete Example

```python
import asyncio
from logstream import LogReader, Transformer, DatabaseSink, Config

async def main():
    # Load configuration
    cfg = Config("configs/logstream.yml")
    
    # Read logs from directory
    reader = LogReader(cfg.input_dir)
    logs = await reader.load_all()
    print(f"Loaded {len(logs)} records")
    
    # Transform logs (add timestamps)
    transformer = Transformer()
    enriched = transformer.add_timestamp(logs)
    
    # Save to database
    sink = DatabaseSink(cfg.db_path)
    await sink.save_async(enriched)
    print(f"Saved to {cfg.db_path}")

if __name__ == "__main__":
    asyncio.run(main())
```

## Troubleshooting

### Issue: "FileNotFoundError: configs/logstream.yml"
**Solution:** Create the `configs` directory and `logstream.yml` file as described in Configuration section.

### Issue: "FileNotFoundError: input_logs"
**Solution:** Create the `input_logs` directory and add sample JSON files as described in Sample Log Files section.

### Issue: "ModuleNotFoundError: No module named 'pytest'"
**Solution:** Install dependencies with `pip install -r requirements.txt` (ensure you've activated the virtual environment)

### Issue: DeprecationWarning about datetime.utcnow()
**Solution:** This is a warning from Python 3.12+. The code still works correctly. This will be fixed in future versions to use timezone-aware datetime objects.

### Issue: On Windows, ".venv\Scripts\Activate.ps1 is not digitally signed"
**Solution:** Run PowerShell in unrestricted mode or use the batch file:
```powershell
# Option 1: Use batch file
.venv\Scripts\activate.bat

# Option 2: Temporarily bypass execution policy
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
.venv\Scripts\Activate.ps1
```

## Development

### Running Tests

```bash
# Activate virtual environment first
pytest -v test_files/
```

### Adding Dependencies

1. Add package name to `requirements.txt`
2. Run: `pip install -r requirements.txt`
3. Update this README if it's a user-facing dependency

## Known Issues & Planned Improvements

1. **Deprecated datetime.utcnow()** - Will be updated to use timezone-aware datetime objects in Python 3.12+
2. **pytest-asyncio warnings** - Configuration will be added to suppress deprecation warnings
3. **Error handling** - Enhanced error messages and retry logic coming in v2.0

## License

[Add license information here]

## Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review the API Reference
3. Examine test_files/test_pipeline.py for usage examples

## Version History

- **v1.0.0** - Initial release
  - Basic ETL pipeline functionality
  - Configuration management
  - SQLite persistence
  - Async operations

## Notes for Setup Completion

After following this README, your project should be fully functional:

✓ Virtual environment created and activated
✓ All dependencies installed (pandas, pyyaml, pytest)
✓ Configuration file exists at configs/logstream.yml
✓ Sample log files available in input_logs/
✓ main.py runs successfully
✓ Tests pass with pytest
✓ Database created and populated

If any step fails, refer to the Troubleshooting section.
