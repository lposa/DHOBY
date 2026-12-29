from typing import Literal

import httpx

from app.config import settings

BASE_URL = "https://api.themoviedb.org/3"


async def get(path: str) -> httpx.Response:
    headers = {"Authorization": f"Bearer {settings.tmdb_token}"}
    async with httpx.AsyncClient(base_url=BASE_URL, headers=headers, timeout=10) as client:
        return await client.get(path)


async def discover(media_type: Literal["movie", "tv"]) -> dict:
    response = await get(f"/discover/{media_type}")
    response.raise_for_status()
    return response.json()


async def get_details(media_type: Literal["movie", "tv"], media_id: int) -> dict | None:
    response = await get(f"/{media_type}/{media_id}")
    if response.status_code == 404:
        return None
    response.raise_for_status()
    return response.json()

async def get_watch_providers(media_type: Literal["movie", "tv"], media_id: int) -> dict:
    response = await get(f"/{media_type}/{media_id}/watch/providers")
    if response.status_code == 404:
        return {}
    response.raise_for_status()
    return response.json()["results"]