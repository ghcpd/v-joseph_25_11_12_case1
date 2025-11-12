@echo off
REM Run tests for LogStream on Windows

echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo Running pytest...
pytest -v test_files/

pause
