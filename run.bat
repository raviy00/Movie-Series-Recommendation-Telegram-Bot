@echo off
echo 🎬 Starting Movie Recommendation Bot...
echo.

REM Check if virtual environment exists
if not exist venv (
    echo ❌ Virtual environment not found!
    echo Please run setup.bat first
    pause
    exit /b 1
)

REM Check if .env exists
if not exist .env (
    echo ❌ .env file not found!
    echo Please run setup.bat first
    pause
    exit /b 1
)

REM Check if .env has actual keys
findstr /C:"your_telegram_bot_token_here" .env >nul
if not errorlevel 1 (
    echo ❌ .env file contains placeholder values!
    echo Please edit .env and add your real API keys
    echo.
    echo You need:
    echo 1. BOT_TOKEN from @BotFather on Telegram
    echo 2. TMDB_API_KEY from themoviedb.org
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Run the bot
echo ✅ Starting bot...
echo Press Ctrl+C to stop
echo.

python bot.py