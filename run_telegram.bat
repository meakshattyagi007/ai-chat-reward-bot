@echo off
setlocal

cd /d "%~dp0"

if not exist ".env" (
  echo [ERROR] .env file not found.
  echo Copy .env.example to .env and add OPENROUTER_API_KEY + TELEGRAM_BOT_TOKEN first.
  pause
  exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
  echo Creating virtual environment...
  python -m venv .venv
  if errorlevel 1 (
    echo [ERROR] Failed to create virtual environment.
    pause
    exit /b 1
  )
)

echo Installing/updating requirements...
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
  echo [ERROR] Failed to install requirements.
  pause
  exit /b 1
)

echo Starting Telegram bot...
".venv\Scripts\python.exe" telegram_bot.py

pause
