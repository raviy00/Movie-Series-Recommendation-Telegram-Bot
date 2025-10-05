import requests
import random
import os
from dotenv import load_dotenv

load_dotenv()
TMDB_API_KEY = os.getenv("TMDB_API_KEY")
TMDB_BASE_URL = "https://api.themoviedb.org/3"
TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p/w500"


def get_movie_by_genre(genre_id):
    """Get a random movie by genre"""
    try:
        url = f"{TMDB_BASE_URL}/discover/movie"
        params = {
            "api_key": TMDB_API_KEY,
            "with_genres": genre_id,
            "sort_by": "popularity.desc",
            "page": random.randint(1, 5)
        }
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        
        if data.get("results"):
            movie = random.choice(data["results"])
            return format_movie(movie)
    except:
        pass
    return None


def get_series_by_genre(genre_id):
    """Get a random TV series by genre"""
    try:
        url = f"{TMDB_BASE_URL}/discover/tv"
        params = {
            "api_key": TMDB_API_KEY,
            "with_genres": genre_id,
            "sort_by": "popularity.desc",
            "page": random.randint(1, 5)
        }
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        
        if data.get("results"):
            series = random.choice(data["results"])
            return format_series(series)
    except:
        pass
    return None


def search_movie(query):
    """Search for a movie"""
    try:
        url = f"{TMDB_BASE_URL}/search/movie"
        params = {
            "api_key": TMDB_API_KEY,
            "query": query
        }
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        
        if data.get("results"):
            return format_movie(data["results"][0])
    except:
        pass
    return None


def search_series(query):
    """Search for a TV series"""
    try:
        url = f"{TMDB_BASE_URL}/search/tv"
        params = {
            "api_key": TMDB_API_KEY,
            "query": query
        }
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        
        if data.get("results"):
            return format_series(data["results"][0])
    except:
        pass
    return None


def get_trending_movies():
    """Get trending movies"""
    try:
        url = f"{TMDB_BASE_URL}/trending/movie/day"
        params = {"api_key": TMDB_API_KEY}
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        
        if data.get("results"):
            return [format_movie(m) for m in data["results"][:10]]
    except:
        pass
    return []


def get_trending_series():
    """Get trending TV series"""
    try:
        url = f"{TMDB_BASE_URL}/trending/tv/day"
        params = {"api_key": TMDB_API_KEY}
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        
        if data.get("results"):
            return [format_series(s) for s in data["results"][:10]]
    except:
        pass
    return []


def format_movie(movie):
    """Format movie data"""
    return {
        "id": movie["id"],
        "title": movie["title"],
        "rating": round(movie.get("vote_average", 0), 1),
        "release_date": movie.get("release_date", "N/A"),
        "overview": movie.get("overview", "No description available."),
        "poster": f"{TMDB_IMAGE_BASE}{movie['poster_path']}" if movie.get("poster_path") else None,
        "type": "movie"
    }


def format_series(series):
    """Format TV series data"""
    return {
        "id": series["id"],
        "title": series["name"],
        "rating": round(series.get("vote_average", 0), 1),
        "release_date": series.get("first_air_date", "N/A"),
        "overview": series.get("overview", "No description available."),
        "poster": f"{TMDB_IMAGE_BASE}{series['poster_path']}" if series.get("poster_path") else None,
        "type": "series"
    }