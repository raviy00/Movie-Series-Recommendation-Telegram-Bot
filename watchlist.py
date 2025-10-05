import sqlite3
import logging

logger = logging.getLogger(__name__)


def init_db():
    """Initialize the database"""
    try:
        conn = sqlite3.connect('watchlist.db')
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS watchlist (
                user_id INTEGER,
                movie_id INTEGER,
                title TEXT,
                type TEXT,
                PRIMARY KEY (user_id, movie_id, type)
            )
        ''')
        conn.commit()
        conn.close()
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Error initializing database: {e}")


def add_to_watchlist(user_id, movie_id, title, content_type):
    """Add item to watchlist"""
    try:
        conn = sqlite3.connect('watchlist.db')
        cursor = conn.cursor()
        
        logger.info(f"Attempting to add: user_id={user_id}, movie_id={movie_id}, title={title}, type={content_type}")
        
        cursor.execute(
            'INSERT OR IGNORE INTO watchlist VALUES (?, ?, ?, ?)',
            (user_id, movie_id, title, content_type)
        )
        conn.commit()
        changed = cursor.rowcount > 0
        
        # Verify it was added
        cursor.execute(
            'SELECT * FROM watchlist WHERE user_id = ? AND movie_id = ? AND type = ?',
            (user_id, movie_id, content_type)
        )
        result = cursor.fetchone()
        logger.info(f"Add result: changed={changed}, verified={result is not None}")
        
        conn.close()
        return changed
    except Exception as e:
        logger.error(f"Error adding to watchlist: {e}", exc_info=True)
        return False


def remove_from_watchlist(user_id, movie_id, content_type):
    """Remove item from watchlist"""
    try:
        conn = sqlite3.connect('watchlist.db')
        cursor = conn.cursor()
        cursor.execute(
            'DELETE FROM watchlist WHERE user_id = ? AND movie_id = ? AND type = ?',
            (user_id, movie_id, content_type)
        )
        conn.commit()
        changed = cursor.rowcount > 0
        conn.close()
        logger.info(f"Removed from watchlist: success={changed}")
        return changed
    except Exception as e:
        logger.error(f"Error removing from watchlist: {e}")
        return False


def get_watchlist(user_id):
    """Get user's watchlist"""
    try:
        conn = sqlite3.connect('watchlist.db')
        cursor = conn.cursor()
        cursor.execute(
            'SELECT movie_id, title, type FROM watchlist WHERE user_id = ?',
            (user_id,)
        )
        results = cursor.fetchall()
        conn.close()
        
        watchlist = [{"id": r[0], "title": r[1], "type": r[2]} for r in results]
        logger.info(f"Retrieved watchlist for user {user_id}: {len(watchlist)} items")
        return watchlist
    except Exception as e:
        logger.error(f"Error getting watchlist: {e}")
        return []


def is_in_watchlist(user_id, movie_id, content_type):
    """Check if item is in watchlist"""
    try:
        conn = sqlite3.connect('watchlist.db')
        cursor = conn.cursor()
        cursor.execute(
            'SELECT 1 FROM watchlist WHERE user_id = ? AND movie_id = ? AND type = ?',
            (user_id, movie_id, content_type)
        )
        exists = cursor.fetchone() is not None
        conn.close()
        return exists
    except Exception as e:
        logger.error(f"Error checking watchlist: {e}")
        return False


def get_watchlist_count(user_id):
    """Get watchlist count"""
    try:
        conn = sqlite3.connect('watchlist.db')
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM watchlist WHERE user_id = ?', (user_id,))
        count = cursor.fetchone()[0]
        conn.close()
        return count
    except Exception as e:
        logger.error(f"Error getting watchlist count: {e}")
        return 0


def clear_watchlist(user_id):
    """Clear entire watchlist"""
    try:
        conn = sqlite3.connect('watchlist.db')
        cursor = conn.cursor()
        cursor.execute('DELETE FROM watchlist WHERE user_id = ?', (user_id,))
        conn.commit()
        conn.close()
        logger.info(f"Cleared watchlist for user {user_id}")
        return True
    except Exception as e:
        logger.error(f"Error clearing watchlist: {e}")
        return False