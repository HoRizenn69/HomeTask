@echo off
setlocal
cd /d "%~dp0"

where py >nul 2>&1 && (set PY=py) || (set PY=python)

if "%~1"=="" (
  %PY% -m pytest tests -q
  exit /b %ERRORLEVEL%
)

if "%~2"=="" (
  echo Usage: run.bat output.xml input.cfg
  exit /b 2
)

for %%F in ("%~1") do mkdir "%%~dpF" 2>nul
%PY% -m src.main -o "%~1" < "%~2"
exit /b %ERRORLEVEL%