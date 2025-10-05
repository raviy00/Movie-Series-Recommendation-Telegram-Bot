# 📁 Project Structure

## Complete File List

Your `movie_bot` folder should contain these files:

```
movie_bot/
│
├── 🤖 Core Bot Files
│   ├── bot.py                    # Main bot application (commands & handlers)
│   ├── tmdb_helper.py           # TMDB API integration functions
│   └── watchlist.py             # Database management for watchlist
│
├── ⚙️ Configuration Files
│   ├── .env                      # Your API keys (CREATE THIS - not in repo!)
│   ├── .env.example             # Template for .env file
│   └── requirements.txt         # Python package dependencies
│
├── 🚀 Setup & Run Scripts
│   ├── setup.sh                 # Mac/Linux automatic setup
│   ├── setup.bat                # Windows automatic setup
│   ├── run.sh                   # Mac/Linux bot launcher
│   └── run.bat                  # Windows bot launcher
│
├── 📚 Documentation
│   ├── README.md                # Full comprehensive documentation
│   ├── QUICKSTART.md           # 5-minute quick setup guide
│   └── PROJECT_STRUCTURE.md    # This file
│
└── 📊 Runtime Files (Auto-generated)
    ├── watchlist.db            # SQLite database (created automatically)
    └── venv/                   # Virtual environment (created by setup)
```

## 📄 File Descriptions

### Core Bot Files

#### `bot.py` (Main Application)
- **Purpose**: Heart of the bot
- **Contains**: 
  - All command handlers (`/start`, `/recommend`, `/search`, etc.)
  - Inline button callbacks
  - Message formatting
  - User interaction logic
- **Size**: ~400 lines
- **Dependencies**: tmdb_helper.py, watchlist.py

#### `tmdb_helper.py` (API Integration)
- **Purpose**: Communicate with TMDB API
- **Contains**:
  - Functions to fetch movies by genre
  - Functions to fetch TV series
  - Search functionality
  - Trending content retrieval
  - Data formatting helpers
- **Size**: ~150 lines
- **External Dependency**: requests library

#### `watchlist.py` (Database Manager)
- **Purpose**: Manage user watchlists
- **Contains**:
  - SQLite database operations
  - Add/remove/view watchlist items
  - Database initialization
- **Size**: ~100 lines
- **External Dependency**: sqlite3 (built-in)

### Configuration Files

#### `.env` (Private - YOU CREATE THIS)
- **Purpose**: Store sensitive API keys
- **Format**:
  ```
  BOT_TOKEN=your_telegram_bot_token
  TMDB_API_KEY=your_tmdb_api_key
  ```
- **⚠️ IMPORTANT**: 
  - Never commit to Git!
  - Add to `.gitignore`
  - Each user needs their own

#### `.env.example` (Template)
- **Purpose**: Template showing required variables
- **Usage**: Copy to `.env` and fill in your keys
- **Safe to share**: Contains no real keys

#### `requirements.txt` (Dependencies)
- **Purpose**: List of Python packages needed
- **Contents**:
  ```
  python-telegram-bot==20.7
  requests==2.31.0
  python-dotenv==1.0.0
  ```
- **Usage**: `pip install -r requirements.txt`

### Setup & Run Scripts

#### `setup.sh` / `setup.bat`
- **Purpose**: One-click setup automation
- **Actions**:
  - Checks Python installation
  - Creates virtual environment
  - Installs dependencies
  - Creates .env from template
  - Validates configuration
- **Usage**: Run once before first use

#### `run.sh` / `run.bat`
- **Purpose**: Quick bot launcher
- **Actions**:
  - Validates setup
  - Activates virtual environment
  - Starts the bot
  - Shows helpful errors if misconfigured
- **Usage**: Run every time you want to start the bot

### Documentation

#### `README.md` (Full Guide)
- **Purpose**: Complete documentation
- **Contains**:
  - Detailed setup instructions
  - All features explained
  - Deployment guides
  - Troubleshooting
  - Customization tips
  - ~400 lines

#### `QUICKSTART.md` (Fast Start)
- **Purpose**: Get running in 5 minutes
- **Contains**:
  - Minimal steps to get started
  - Common issues only
  - Links to full docs
  - ~150 lines

#### `PROJECT_STRUCTURE.md` (This File)
- **Purpose**: Understand the project layout
- **Contains**:
  - File organization
  - Each file's purpose
  - How files interact

### Runtime Files

#### `watchlist.db` (Auto-created)
- **Purpose**: Store user watchlists
- **Type**: SQLite database
- **Created**: Automatically on first run
- **Schema**:
  ```sql
  watchlist (
      id, user_id, movie_id, 
      title, type, added_date
  )
  ```

#### `venv/` (Auto-created)
- **Purpose**: Isolated Python environment
- **Created**: By setup.sh/setup.bat
- **Contains**: All installed packages
- **Size**: ~50-100 MB

## 🔄 File Relationships

```
        ┌──────────────┐
        │   .env       │ (API Keys)
        └──────┬───────┘
               │
        ┌──────▼──────────┐
        │    bot.py       │ (Main Controller)
        └──────┬──────────┘
               │
       ┌───────┴───────┐
       │               │
┌──────▼──────┐ ┌──────▼──────┐
│tmdb_helper  │ │  watchlist  │
│    .py      │ │    .py      │
└──────