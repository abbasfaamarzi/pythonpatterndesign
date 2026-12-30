@echo off
echo ================================================
echo    Running initialization commands
echo ================================================

echo [Running terminal commands]
python -m ruff check tests/test_patterns_creational.py --fix
python -m ruff check src tests

echo ================================================
echo    All commands executed successfully.
echo ================================================
pause
