from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, 
    CommandHandler, 
    CallbackQueryHandler, 
    ContextTypes,
    MessageHandler,
    filters
)
from dotenv import load_dotenv
import os
import logging

# Import our helper modules
from tmdb_helper import (
    get_movie_by_genre,
    get_series_by_genre,
    search_movie,
    search_series,
    get_trending_movies,
    get_trending_series
)
from watchlist import (
    init_db,
    add_to_watchlist,
    remove_from_watchlist,
    get_watchlist,
    is_in_watchlist,
    get_watchlist_count
)

# Setup logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Genre mapping (TMDB genre IDs)
GENRES = {
    "Action": 28,
    "Adventure": 12,
    "Animation": 16,
    "Comedy": 35,
    "Crime": 80,
    "Documentary": 99,
    "Drama": 18,
    "Family": 10751,
    "Fantasy": 14,
    "Horror": 27,
    "Mystery": 9648,
    "Romance": 10749,
    "Sci-Fi": 878,
    "Thriller": 53,
    "War": 10752,
    "Western": 37
}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send welcome message with bot features"""
    welcome_text = (
        "🎬 **Welcome to Movie & Series Recommendation Bot!**\n\n"
        "I can help you discover amazing movies and TV series!\n\n"
        "**Available Commands:**\n"
        "🎭 /recommend - Get personalized recommendations\n"
        "🔍 /search <title> - Search for a movie or series\n"
        "🔥 /trending - See what's trending today\n"
        "📝 /watchlist - View your saved watchlist\n"
        "❓ /help - Show this help message\n\n"
        "Let's find your next favorite show! 🍿"
    )
    await update.message.reply_text(welcome_text, parse_mode='Markdown')


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show help message"""
    await start(update, context)


async def recommend(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show recommendation type selection"""
    keyboard = [
        [
            InlineKeyboardButton("🎬 Movie", callback_data="rec_type_movie"),
            InlineKeyboardButton("📺 Series", callback_data="rec_type_series")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "What would you like to watch?",
        reply_markup=reply_markup
    )


async def show_genre_selection(query, content_type):
    """Show genre selection keyboard"""
    # Create keyboard with 2 genres per row
    keyboard = []
    genre_items = list(GENRES.items())
    for i in range(0, len(genre_items), 2):
        row = []
        for j in range(2):
            if i + j < len(genre_items):
                genre_name, genre_id = genre_items[i + j]
                row.append(
                    InlineKeyboardButton(
                        genre_name,
                        callback_data=f"genre_{content_type}_{genre_id}"
                    )
                )
        keyboard.append(row)
    
    # Add back button
    keyboard.append([InlineKeyboardButton("⬅️ Back", callback_data="back_to_type")])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    # Try to edit, otherwise send new message
    try:
        await query.edit_message_text(
            f"Choose a genre for {content_type}s:",
            reply_markup=reply_markup
        )
    except:
        await query.message.reply_text(
            f"Choose a genre for {content_type}s:",
            reply_markup=reply_markup
        )


async def show_recommendation(query, content_type, genre_id):
    """Fetch and display recommendation"""
    # Try to edit if possible, otherwise send new message
    try:
        await query.edit_message_text("🔍 Finding something great for you...")
    except:
        # Message was already deleted or has no text (has photo)
        await query.message.reply_text("🔍 Finding something great for you...")
    
    # Fetch recommendation based on type
    if content_type == "movie":
        content = get_movie_by_genre(genre_id)
    else:
        content = get_series_by_genre(genre_id)
    
    if not content:
        try:
            await query.edit_message_text(
                "😔 Couldn't find anything right now. Try another genre!",
                reply_markup=InlineKeyboardMarkup([[
                    InlineKeyboardButton("🔄 Try Again", callback_data=f"rec_type_{content_type}")
                ]])
            )
        except:
            await query.message.reply_text(
                "😔 Couldn't find anything right now. Try another genre!",
                reply_markup=InlineKeyboardMarkup([[
                    InlineKeyboardButton("🔄 Try Again", callback_data=f"rec_type_{content_type}")
                ]])
            )
        return
    
    # Format message
    text = format_content_message(content)
    
    # Create action buttons
    user_id = query.from_user.id
    in_watchlist = is_in_watchlist(user_id, content['id'], content['type'])
    
    keyboard = [
        [
            InlineKeyboardButton(
                "❌ Remove from Watchlist" if in_watchlist else "➕ Add to Watchlist",
                callback_data=f"watchlist_{'remove' if in_watchlist else 'add'}_{content['id']}_{content['type']}"
            )
        ],
        [
            InlineKeyboardButton("🔄 Another One", callback_data=f"genre_{content_type}_{genre_id}"),
            InlineKeyboardButton("🎭 Change Genre", callback_data=f"rec_type_{content_type}")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    # Send poster if available
    if content.get('poster'):
        try:
            await query.message.reply_photo(
                photo=content['poster'],
                caption=text,
                parse_mode='Markdown',
                reply_markup=reply_markup
            )
            # Try to delete the "Finding..." message
            try:
                await query.message.delete()
            except:
                pass
        except:
            try:
                await query.edit_message_text(text, parse_mode='Markdown', reply_markup=reply_markup)
            except:
                await query.message.reply_text(text, parse_mode='Markdown', reply_markup=reply_markup)
    else:
        try:
            await query.edit_message_text(text, parse_mode='Markdown', reply_markup=reply_markup)
        except:
            await query.message.reply_text(text, parse_mode='Markdown', reply_markup=reply_markup)


def format_content_message(content):
    """Format content information as message text"""
    content_type = "🎬 Movie" if content['type'] == 'movie' else "📺 Series"
    
    text = f"{content_type}\n\n"
    text += f"**{content['title']}**\n"
    text += f"⭐ Rating: {content['rating']}/10\n"
    text += f"📅 Release: {content['release_date']}\n\n"
    
    # Truncate overview if too long
    overview = content['overview']
    if len(overview) > 300:
        overview = overview[:297] + "..."
    text += f"📝 {overview}"
    
    return text


async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Search for movies or series"""
    if not context.args:
        await update.message.reply_text(
            "🔍 **Search Usage:**\n\n"
            "Type: `/search <movie or series name>`\n\n"
            "**Example:** `/search Inception`",
            parse_mode='Markdown'
        )
        return
    
    query_text = " ".join(context.args)
    await update.message.reply_text(f"🔍 Searching for '{query_text}'...")
    
    # Search both movies and series
    movie = search_movie(query_text)
    series = search_series(query_text)
    
    if not movie and not series:
        await update.message.reply_text(
            f"😔 No results found for '{query_text}'\n\n"
            "Try:\n"
            "• Checking the spelling\n"
            "• Using fewer keywords\n"
            "• Using the original title"
        )
        return
    
    # Show results
    results = []
    if movie:
        results.append(("movie", movie))
    if series:
        results.append(("series", series))
    
    for content_type, content in results:
        text = format_content_message(content)
        
        # Create buttons
        user_id = update.effective_user.id
        in_watchlist = is_in_watchlist(user_id, content['id'], content['type'])
        
        keyboard = [[
            InlineKeyboardButton(
                "❌ Remove from Watchlist" if in_watchlist else "➕ Add to Watchlist",
                callback_data=f"watchlist_{'remove' if in_watchlist else 'add'}_{content['id']}_{content['type']}"
            )
        ]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        # Send with poster
        if content.get('poster'):
            try:
                await update.message.reply_photo(
                    photo=content['poster'],
                    caption=text,
                    parse_mode='Markdown',
                    reply_markup=reply_markup
                )
                continue
            except:
                pass
        
        await update.message.reply_text(
            text,
            parse_mode='Markdown',
            reply_markup=reply_markup
        )


async def trending(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show trending content selection"""
    keyboard = [
        [
            InlineKeyboardButton("🎬 Movies", callback_data="trending_movie"),
            InlineKeyboardButton("📺 Series", callback_data="trending_series")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "🔥 What's trending would you like to see?",
        reply_markup=reply_markup
    )


async def show_trending(query, content_type):
    """Display trending content"""
    await query.edit_message_text(f"🔥 Fetching trending {content_type}s...")
    
    # Fetch trending content
    if content_type == "movie":
        trending_list = get_trending_movies()
    else:
        trending_list = get_trending_series()
    
    if not trending_list:
        await query.edit_message_text("😔 Couldn't fetch trending content. Try again later!")
        return
    
    # Format trending list
    text = f"🔥 **Trending {content_type.title()}s Today:**\n\n"
    for i, content in enumerate(trending_list, 1):
        text += f"{i}. **{content['title']}** ⭐ {content['rating']}/10\n"
    
    text += f"\nShowing top {len(trending_list)} trending {content_type}s!"
    
    keyboard = [[
        InlineKeyboardButton("🔄 Refresh", callback_data=f"trending_{content_type}"),
        InlineKeyboardButton("⬅️ Back", callback_data="back_to_trending")
    ]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(text, parse_mode='Markdown', reply_markup=reply_markup)


async def watchlist_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show user's watchlist"""
    user_id = update.effective_user.id
    watchlist = get_watchlist(user_id)
    
    if not watchlist:
        await update.message.reply_text(
            "📝 **Your watchlist is empty!**\n\n"
            "Use /recommend or /search to find content and add it to your watchlist.",
            parse_mode='Markdown'
        )
        return
    
    # Format watchlist
    text = f"📝 **Your Watchlist** ({len(watchlist)} items):\n\n"
    for i, item in enumerate(watchlist, 1):
        icon = "🎬" if item['type'] == 'movie' else "📺"
        text += f"{i}. {icon} {item['title']}\n"
    
    keyboard = [[
        InlineKeyboardButton("🗑️ Clear Watchlist", callback_data="watchlist_clear")
    ]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(text, parse_mode='Markdown', reply_markup=reply_markup)


async def handle_watchlist_action(query, action, movie_id, content_type):
    """Handle watchlist add/remove actions"""
    user_id = query.from_user.id
    
    if action == "add":
        # Extract title from message
        try:
            message_text = query.message.caption if query.message.photo else query.message.text
            # Split by double newline and get the second part (title line)
            lines = message_text.split('\n\n')
            if len(lines) > 1:
                # Get the title line and extract text between ** markers
                title_line = lines[1].split('\n')[0]
                title = title_line.replace('**', '').strip()
            else:
                # Fallback: try to extract from first line
                title = message_text.split('\n')[0].replace('**', '').strip()
                # Remove emoji prefixes
                if title.startswith('🎬') or title.startswith('📺'):
                    title = title[2:].strip()
        except Exception as e:
            logger.error(f"Error extracting title: {e}")
            title = f"Content {movie_id}"
        
        success = add_to_watchlist(user_id, int(movie_id), title, content_type)
        if success:
            await query.answer("✅ Added to watchlist!")
        else:
            await query.answer("ℹ️ Already in watchlist!")
    
    elif action == "remove":
        success = remove_from_watchlist(user_id, int(movie_id), content_type)
        if success:
            await query.answer("❌ Removed from watchlist!")
        else:
            await query.answer("ℹ️ Not in watchlist!")
    
    elif action == "clear":
        from watchlist import clear_watchlist
        clear_watchlist(user_id)
        await query.edit_message_text("🗑️ Watchlist cleared!")
        return
    
    # Update button text
    in_watchlist = is_in_watchlist(user_id, int(movie_id), content_type)
    
    # Rebuild keyboard with updated watchlist status
    keyboard = query.message.reply_markup.inline_keyboard
    keyboard[0][0] = InlineKeyboardButton(
        "❌ Remove from Watchlist" if in_watchlist else "➕ Add to Watchlist",
        callback_data=f"watchlist_{'remove' if in_watchlist else 'add'}_{movie_id}_{content_type}"
    )
    
    await query.edit_message_reply_markup(reply_markup=InlineKeyboardMarkup(keyboard))


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle all inline button callbacks"""
    query = update.callback_query
    await query.answer()
    
    data = query.data
    
    # Recommendation type selection
    if data.startswith("rec_type_"):
        content_type = data.split("_")[2]
        await show_genre_selection(query, content_type)
    
    # Genre selection
    elif data.startswith("genre_"):
        parts = data.split("_")
        content_type = parts[1]
        genre_id = int(parts[2])
        await show_recommendation(query, content_type, genre_id)
    
    # Trending content
    elif data.startswith("trending_"):
        content_type = data.split("_")[1]
        await show_trending(query, content_type)
    
    # Watchlist actions
    elif data.startswith("watchlist_"):
        parts = data.split("_")
        action = parts[1]
        if action == "clear":
            await handle_watchlist_action(query, action, None, None)
        else:
            movie_id = parts[2]
            content_type = parts[3]
            await handle_watchlist_action(query, action, movie_id, content_type)
    
    # Back buttons
    elif data == "back_to_type":
        keyboard = [
            [
                InlineKeyboardButton("🎬 Movie", callback_data="rec_type_movie"),
                InlineKeyboardButton("📺 Series", callback_data="rec_type_series")
            ]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text("What would you like to watch?", reply_markup=reply_markup)
    
    elif data == "back_to_trending":
        keyboard = [
            [
                InlineKeyboardButton("🎬 Movies", callback_data="trending_movie"),
                InlineKeyboardButton("📺 Series", callback_data="trending_series")
            ]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "🔥 What's trending would you like to see?",
            reply_markup=reply_markup
        )


def main():
    """Start the bot"""
    # Initialize database
    init_db()
    
    # Create application
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Add command handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("recommend", recommend))
    application.add_handler(CommandHandler("search", search))
    application.add_handler(CommandHandler("trending", trending))
    application.add_handler(CommandHandler("watchlist", watchlist_command))
    
    # Add callback query handler
    application.add_handler(CallbackQueryHandler(button_callback))
    
    # Start the bot
    logger.info("Bot started successfully!")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()