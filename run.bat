@echo off
setlocal
cd /d "%~dp0"

if "%~1"=="" (
  python -m pytest tests -q
  exit /b %ERRORLEVEL%
)

python -m src.main -o "%~1" < "%~2"
exit /b %ERRORLEVEL%