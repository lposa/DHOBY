from typing import Literal

import httpx

from app.config import settings

BASE_URL = "https://api.themoviedb.org/3"


async def discover(media_type: Literal["movie", "tv"]) -> dict:
    headers = {"Authorization": f"Bearer {settings.tmdb_token}"}
    async with httpx.AsyncClient(base_url=BASE_URL, headers=headers, timeout=10) as client:
        response = await client.get(f"/discover/{media_type}")
        response.raise_for_status()
        return response.json()