@echo off
echo ========================================
echo 🎬 Movie Recommendation Bot - Setup
echo ========================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.10 or higher from python.org
    pause
    exit /b 1
)

for /f "tokens=2" %%I in ('python --version 2^>^&1') do set PYTHON_VERSION=%%I
echo ✅ Python %PYTHON_VERSION% detected
echo.

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv venv

if errorlevel 1 (
    echo ❌ Failed to create virtual environment
    pause
    exit /b 1
)

echo ✅ Virtual environment created
echo.

REM Activate virtual environment
echo 🔄 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing dependencies...
python -m pip install --upgrade pip -q
pip install -r requirements.txt -q

if errorlevel 1 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)

echo ✅ Dependencies installed
echo.

REM Setup .env file
if not exist .env (
    echo ⚙️  Setting up environment file...
    copy .env.example .env >nul
    echo ✅ .env file created from template
    echo.
    echo ⚠️  IMPORTANT: Edit .env file and add your API keys:
    echo    - BOT_TOKEN (from @BotFather on Telegram^)
    echo    - TMDB_API_KEY (from themoviedb.org^)
    echo.
) else (
    echo ℹ️  .env file already exists
    echo.
)

REM Check if .env has actual keys
findstr /C:"your_telegram_bot_token_here" .env >nul
if not errorlevel 1 (
    echo ⚠️  WARNING: .env file still contains placeholder values!
    echo    Please edit .env and add your real API keys before running the bot.
    echo.
)

echo ========================================
echo ✅ Setup complete!
echo.
echo Next steps:
echo 1. Edit .env file and add your API keys
echo 2. Run: venv\Scripts\activate.bat  (if not already activated^)
echo 3. Run: python bot.py
echo.
echo Get your API keys from:
echo • Telegram Bot Token: https://t.me/BotFather
echo • TMDB API Key: https://www.themoviedb.org/settings/api
echo.
echo For help, check README.md
echo ========================================
echo.
pause