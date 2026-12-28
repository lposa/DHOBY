import httpx 

from app.config import settings

BASE_URL = "https://api.themoviedb.org/3"

async def discover_movies() -> dict:
    headers = {"Authorization": f"Bearer {settings.tmdb_token}"}
    async with httpx.AsyncClient(base_url=BASE_URL, headers=headers, timeout=10) as client:
        response = await client.get("/discover/movie")
        response.raise_for_status()
        return response.json()

async def discover_television() -> dict:
    headers = {"Authorization": f"Bearer {settings.tmdb_token}"}
    async with httpx.AsyncClient(base_url=BASE_URL, headers=headers, timeout=10) as client:
            response = await client.get("/discover/television")
            response.raise_for_status()
            return response.json()   