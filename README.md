# 🎬 Movie & Series Recommendation Telegram Bot

A fully functional Telegram bot that recommends movies and TV series using the TMDB API. Features include genre-based recommendations, search functionality, trending content, and personal watchlist management.

## ✨ Features

- 🎭 **Smart Recommendations**: Get personalized movie/series suggestions by genre
- 🔍 **Search**: Find any movie or TV series by name
- 🔥 **Trending**: See what's hot today
- 📝 **Watchlist**: Save and manage your favorite content
- 🖼️ **Rich Media**: View posters and detailed information
- ⚡ **Fast & Responsive**: Inline keyboard navigation

## 📋 Prerequisites

- Python 3.10 or higher
- Telegram account
- TMDB API account (free)

## 🚀 Quick Start

### 1. Get Your API Keys

#### Telegram Bot Token:
1. Open Telegram and search for `@BotFather`
2. Send `/newbot` and follow the instructions
3. Copy the bot token (looks like `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

#### TMDB API Key:
1. Go to [TMDB](https://www.themoviedb.org/)
2. Create a free account
3. Go to Settings → API
4. Request an API key (choose "Developer" option)
5. Copy your API Key (v3 auth)

### 2. Installation

Clone or download all the bot files to a folder:

```bash
movie_bot/
├── bot.py
├── tmdb_helper.py
├── watchlist.py
├── requirements.txt
├── .env.example
└── README.md
```

### 3. Install Dependencies

```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your keys
BOT_TOKEN=your_telegram_bot_token_here
TMDB_API_KEY=your_tmdb_api_key_here
```

### 5. Run the Bot

```bash
python bot.py
```

You should see: `Bot started successfully!`

### 6. Test Your Bot

1. Open Telegram
2. Search for your bot by username
3. Send `/start`
4. Try commands like `/recommend`, `/search Inception`, or `/trending`

## 🎮 Bot Commands

| Command | Description |
|---------|-------------|
| `/start` | Welcome message and feature overview |
| `/recommend` | Get personalized recommendations by genre |
| `/search <title>` | Search for a specific movie or series |
| `/trending` | View trending movies and series |
| `/watchlist` | View your saved watchlist |
| `/help` | Show help message |

## 🎯 How to Use

### Getting Recommendations:
1. Send `/recommend`
2. Choose Movie or Series
3. Select a genre
4. Get instant recommendations with ratings and details
5. Add to watchlist or get another recommendation

### Searching Content:
```
/search The Matrix
/search Breaking Bad
/search Inception
```

### Viewing Trending:
1. Send `/trending`
2. Choose Movies or Series
3. See top 5 trending content today

### Managing Watchlist:
- Click "➕ Add to Watchlist" button on any recommendation
- View all saved items with `/watchlist`
- Remove items by clicking "❌ Remove from Watchlist"
- Clear entire watchlist from the watchlist view

## 📦 Project Structure

```
movie_bot/
├── bot.py              # Main bot logic and command handlers
├── tmdb_helper.py      # TMDB API integration functions
├── watchlist.py        # SQLite database management
├── watchlist.db        # Database file (auto-created)
├── requirements.txt    # Python dependencies
├── .env               # Your API keys (not in repo)
└── README.md          # This file
```

## 🎨 Available Genres

The bot supports 16 different genres:
- Action
- Adventure
- Animation
- Comedy
- Crime
- Documentary
- Drama
- Family
- Fantasy
- Horror
- Mystery
- Romance
- Sci-Fi
- Thriller
- War
- Western

## 🔧 Customization

### Adding More Genres:
Edit the `GENRES` dictionary in `bot.py`:
```python
GENRES = {
    "Your Genre": genre_id_from_tmdb,
    # ...
}
```

### Changing Number of Trending Items:
In `tmdb_helper.py`, modify the slice in `get_trending_movies()` and `get_trending_series()`:
```python
return [format_movie_data(movie) for movie in data['results'][:10]]  # Change 5 to 10
```

### Modifying Overview Length:
In `bot.py`, edit `format_content_message()`:
```python
if len(overview) > 500:  # Change from 300
    overview = overview[:497] + "..."
```

## 🚀 Deployment Options

### Option 1: PythonAnywhere (Free)

1. Sign up at [PythonAnywhere](https://www.pythonanywhere.com)
2. Upload your files
3. Create a virtual environment
4. Install dependencies
5. Keep bot running with `tmux` or `screen`

**Note**: Free tier sleeps after inactivity

### Option 2: Fly.io (Recommended)

1. Install Fly CLI
2. Create `Dockerfile`:
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "bot.py"]
```

3. Create `fly.toml`:
```toml
app = "your-movie-bot"

[env]
  PORT = "8080"

[[services]]
  internal_port = 8080
```

4. Deploy:
```bash
fly launch
fly secrets set BOT_TOKEN=your_token TMDB_API_KEY=your_key
fly deploy
```

### Option 3: Heroku

1. Create `Procfile`:
```
worker: python bot.py
```

2. Create `runtime.txt`:
```
python-3.10.12
```

3. Deploy:
```bash
heroku create your-movie-bot
heroku config:set BOT_TOKEN=your_token
heroku config:set TMDB_API_KEY=your_key
git push heroku main
heroku ps:scale worker=1
```

### Option 4: VPS (24/7 Hosting)

Use any VPS provider (DigitalOcean, Linode, AWS EC2):

1. SSH into your server
2. Install Python and dependencies
3. Upload bot files
4. Create systemd service:

```bash
sudo nano /etc/systemd/system/movie-bot.service
```

```ini
[Unit]
Description=Movie Recommendation Bot
After=network.target

[Service]
Type=simple
User=your_username
WorkingDirectory=/path/to/movie_bot
ExecStart=/path/to/venv/bin/python bot.py
Restart=always

[Install]
WantedBy=multi-user.target
```

5. Start service:
```bash
sudo systemctl enable movie-bot
sudo systemctl start movie-bot
sudo systemctl status movie-bot
```

## 🐛 Troubleshooting

### Bot doesn't respond:
- Check if bot token is correct in `.env`
- Verify bot is running (`python bot.py` shows no errors)
- Check Telegram bot settings with @BotFather

### "No results found":
- Verify TMDB API key is correct
- Check internet connection
- TMDB might be temporarily down

### Database errors:
- Delete `watchlist.db` and restart bot
- Check file permissions
- Ensure SQLite is installed

### Import errors:
- Activate virtual environment
- Run `pip install -r requirements.txt` again
- Check Python version (3.10+)

## 📊 Database Schema

The bot uses SQLite with the following schema:

```sql
CREATE TABLE watchlist (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    movie_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    type TEXT NOT NULL,
    added_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(user_id, movie_id, type)
)
```

## 🔐 Security Notes

- Never commit `.env` file to Git
- Keep your bot token private
- TMDB API key should not be shared
- Consider rate limiting for production use

## 📝 License

This project is provided as-is for educational purposes. TMDB API usage must comply with their [terms of service](https://www.themoviedb.org/terms-of-use).

## 🤝 Contributing

Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## 📚 Resources

- [Telegram Bot API](https://core.telegram.org/bots/api)
- [python-telegram-bot Documentation](https://docs.python-telegram-bot.org/)
- [TMDB API Documentation](https://developers.themoviedb.org/3)
- [Python SQLite Tutorial](https://docs.python.org/3/library/sqlite3.html)

## ⚡ Future Enhancements

Potential features to add:
- IMDb ratings integration
- Streaming platform availability
- Movie trailers (YouTube API)
- User preferences memory
- Multi-language support
- Rating/review system
- Share recommendations with friends
- Schedule notifications for new releases

## 📞 Support

If you encounter issues:
1. Check the Troubleshooting section
2. Review bot logs for errors
3. Verify all API keys are correct
4. Ensure all dependencies are installed

---

**Happy movie watching! 🍿**