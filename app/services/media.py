import asyncio
from typing import Literal

from app.models.media import MediaDetails, MediaItem, MediaList, Review
from app.models.tmdb import TmdbDetails, TmdbTitle
from app.services import reviews as reviews_service
from app.services import tmdb

POSTER_BASE_URL = "https://image.tmdb.org/t/p/w500"
BACKDROP_BASE_URL = "https://image.tmdb.org/t/p/w1280"


def get_image_url(base_url: str, path: str | None) -> str | None:
    return f"{base_url}{path}" if path else None


def to_media_item(
    item: TmdbTitle, media_type: Literal["movie", "tv"], streaming: dict, reviews: list[Review]
) -> MediaItem:
    return MediaItem(
        id=item.id,
        media_type=media_type,
        title=item.title,
        release_year=int(item.release_date[:4]) if item.release_date else None,
        description=item.overview,
        image_url=get_image_url(POSTER_BASE_URL, item.poster_path),
        backdrop_url=get_image_url(BACKDROP_BASE_URL, item.backdrop_path),
        **streaming,
        reviews=reviews
    )


def to_media_details(
    item: TmdbDetails, media_type: Literal["movie", "tv"], streaming: dict, reviews: list[Review]
) -> MediaDetails:
    return MediaDetails(
        id=item.id,
        media_type=media_type,
        adult=item.adult,
        title=item.title,
        description=item.overview,
        release_date=item.release_date or None,
        genre_name=[genre.name for genre in item.genres],
        image_url=get_image_url(POSTER_BASE_URL, item.poster_path),
        backdrop_url=get_image_url(BACKDROP_BASE_URL, item.backdrop_path),
        **streaming,
        reviews=reviews,
    )


async def get_streaming(media_type: Literal["movie", "tv"], media_id: int, region: str) -> dict:
    providers = await tmdb.get_watch_providers(media_type, media_id)
    options = providers.results.get(region)
    if options is None or not options.flatrate:
        return {}
    return {
        "streaming_service": options.flatrate[0].provider_name,
        "streaming_url": options.link,
    }


async def get_media_list(media_type: Literal["movie", "tv"], region: str) -> MediaList:
    data = await tmdb.discover(media_type)
    streaming = await asyncio.gather(
        *[get_streaming(media_type, item.id, region) for item in data.results]
    )
    reviews = await reviews_service.get_reviews(media_type, [item.id for item in data.results])
    return MediaList(
        results=[
            to_media_item(item, media_type, options, reviews[item.id])
            for item, options in zip(data.results, streaming)
        ]
    )


async def get_media_details(
    media_type: Literal["movie", "tv"], media_id: int, region: str
) -> MediaDetails | None:
    item = await tmdb.get_details(media_type, media_id)
    if item is None:
        return None
    streaming = await get_streaming(media_type, media_id, region)
    reviews = await reviews_service.get_reviews(media_type, [media_id])
    return to_media_details(item, media_type, streaming, reviews[media_id])