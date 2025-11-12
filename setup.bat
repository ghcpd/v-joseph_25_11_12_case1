@echo off
REM Setup script for LogStream on Windows
REM Creates virtual environment and installs dependencies

echo Creating virtual environment...
python -m venv .venv

echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Setup complete! To activate the virtual environment, run:
echo   .venv\Scripts\activate.bat
echo.
echo Then run the main script with:
echo   python main.py
echo.
echo Or run tests with:
echo   pytest -v test_files/
