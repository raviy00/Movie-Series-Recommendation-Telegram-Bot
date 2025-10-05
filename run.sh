#!/bin/bash

echo "🎬 Starting Movie Recommendation Bot..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run ./setup.sh first"
    exit 1
fi

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "❌ .env file not found!"
    echo "Please run ./setup.sh first"
    exit 1
fi

# Check if .env has actual keys
if grep -q "your_telegram_bot_token_here" .env || grep -q "your_tmdb_api_key_here" .env; then
    echo "❌ .env file contains placeholder values!"
    echo "Please edit .env and add your real API keys"
    echo ""
    echo "You need:"
    echo "1. BOT_TOKEN from @BotFather on Telegram"
    echo "2. TMDB_API_KEY from themoviedb.org"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Run the bot
echo "✅ Starting bot..."
echo "Press Ctrl+C to stop"
echo ""

python bot.py