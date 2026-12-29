from typing import Literal

import httpx
from pydantic import BaseModel, ValidationError

from app.config import settings
from app.models.tmdb import TmdbDetails, TmdbTitleList, TmdbWatchProviders

BASE_URL = "https://api.themoviedb.org/3"


async def get(path: str) -> httpx.Response:
    headers = {"Authorization": f"Bearer {settings.tmdb_token}"}
    async with httpx.AsyncClient(base_url=BASE_URL, headers=headers, timeout=10) as client:
        return await client.get(path)


def parse[T: BaseModel](model: type[T], response: httpx.Response) -> T:
    response.raise_for_status()
    try:
        return model.model_validate_json(response.content)
    except ValidationError as error:
        raise httpx.DecodingError(str(error), request=response.request) from error


async def discover(media_type: Literal["movie", "tv"]) -> TmdbTitleList:
    response = await get(f"/discover/{media_type}")
    return parse(TmdbTitleList, response)


async def get_details(media_type: Literal["movie", "tv"], media_id: int) -> TmdbDetails | None:
    response = await get(f"/{media_type}/{media_id}")
    if response.status_code == 404:
        return None
    return parse(TmdbDetails, response)


async def get_watch_providers(
    media_type: Literal["movie", "tv"], media_id: int
) -> TmdbWatchProviders:
    response = await get(f"/{media_type}/{media_id}/watch/providers")
    if response.status_code == 404:
        return TmdbWatchProviders()
    return parse(TmdbWatchProviders, response)