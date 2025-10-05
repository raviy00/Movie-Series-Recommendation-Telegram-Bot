#!/bin/bash

echo "🎬 Movie Recommendation Bot - Setup Script"
echo "=========================================="
echo ""

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.10 or higher."
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d ' ' -f 2)
echo "✅ Python $PYTHON_VERSION detected"
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "❌ Failed to create virtual environment"
    exit 1
fi

echo "✅ Virtual environment created"
echo ""

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✅ Dependencies installed"
echo ""

# Setup .env file
if [ ! -f .env ]; then
    echo "⚙️  Setting up environment file..."
    cp .env.example .env
    echo "✅ .env file created from template"
    echo ""
    echo "⚠️  IMPORTANT: Edit .env file and add your API keys:"
    echo "   - BOT_TOKEN (from @BotFather on Telegram)"
    echo "   - TMDB_API_KEY (from themoviedb.org)"
    echo ""
else
    echo "ℹ️  .env file already exists"
    echo ""
fi

# Check if .env has actual keys
if grep -q "your_telegram_bot_token_here" .env; then
    echo "⚠️  WARNING: .env file still contains placeholder values!"
    echo "   Please edit .env and add your real API keys before running the bot."
    echo ""
fi

echo "=========================================="
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env file and add your API keys"
echo "2. Run: source venv/bin/activate  (if not already activated)"
echo "3. Run: python bot.py"
echo ""
echo "Get your API keys from:"
echo "• Telegram Bot Token: https://t.me/BotFather"
echo "• TMDB API Key: https://www.themoviedb.org/settings/api"
echo ""
echo "For help, check README.md"
echo "=========================================="