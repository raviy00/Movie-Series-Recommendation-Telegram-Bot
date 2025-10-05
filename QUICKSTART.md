# 🚀 Quick Start Guide

Get your Movie Recommendation Bot running in **5 minutes**!

## ⚡ Super Quick Setup

### Step 1: Get Your API Keys (2 minutes)

#### Telegram Bot Token:
1. Open Telegram
2. Search for `@BotFather`
3. Send `/newbot`
4. Choose a name: `My Movie Bot`
5. Choose a username: `my_movie_recommender_bot`
6. **Copy the token** (looks like: `123456789:ABCdef...`)

#### TMDB API Key:
1. Go to https://www.themoviedb.org/signup
2. Sign up (free!)
3. Go to https://www.themoviedb.org/settings/api
4. Click "Request an API Key" → Choose "Developer"
5. Fill the form (use any website URL)
6. **Copy your API Key (v3 auth)**

### Step 2: Download All Files

Save these files in a folder called `movie_bot`:
- `bot.py`
- `tmdb_helper.py`
- `watchlist.py`
- `requirements.txt`
- `.env.example`
- `setup.sh` (Mac/Linux) or `setup.bat` (Windows)
- `run.sh` (Mac/Linux) or `run.bat` (Windows)

### Step 3: Run Setup

**On Mac/Linux:**
```bash
cd movie_bot
chmod +x setup.sh run.sh
./setup.sh
```

**On Windows:**
```batch
cd movie_bot
setup.bat
```

### Step 4: Add Your Keys

Open the `.env` file and replace the placeholders:

```env
BOT_TOKEN=123456789:ABCdef_YOUR_ACTUAL_TOKEN_HERE
TMDB_API_KEY=abc123_YOUR_ACTUAL_TMDB_KEY_HERE
```

### Step 5: Start the Bot

**On Mac/Linux:**
```bash
./run.sh
```

**On Windows:**
```batch
run.bat
```

You should see: `Bot started successfully!`

### Step 6: Test It!

1. Open Telegram
2. Search for your bot username
3. Send `/start`
4. Try `/recommend` and pick a genre!

## 🎉 That's It!

Your bot is now running! Keep the terminal window open.

## 📱 Try These Commands

```
/start          - Welcome message
/recommend      - Get a movie/series recommendation
/search Inception - Search for a movie
/trending       - See trending content
/watchlist      - View your saved list
```

## 🛑 To Stop the Bot

Press `Ctrl+C` in the terminal

## 🔄 To Restart

Just run `./run.sh` (or `run.bat` on Windows) again

## ❓ Common Issues

### "Module not found" error:
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate.bat  # Windows

# Then reinstall
pip install -r requirements.txt
```

### Bot doesn't respond:
- Check your BOT_TOKEN in `.env`
- Make sure the bot is running (no errors in terminal)
- Try `/start` command first

### "Invalid token" error:
- Double-check your BOT_TOKEN in `.env`
- Make sure there are no extra spaces
- Get a new token from @BotFather if needed

### Search doesn't work:
- Verify your TMDB_API_KEY in `.env`
- Make sure you copied the v3 auth key (not v4)

## 🚀 Next Steps

Once your bot is working:

1. **Deploy 24/7**: Check README.md for deployment options (Heroku, Fly.io, VPS)
2. **Customize**: Edit genres, add features
3. **Share**: Give bot username to friends!

## 📚 Full Documentation

For deployment, customization, and advanced features, check `README.md`

---

**Need help?** Check the Troubleshooting section in README.md