from app.models.media import MediaItem, MediaList
from app.services import tmdb

IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w500"


def to_media_item(tv: dict) -> MediaItem:
    release_date = tv.get("release_date")
    poster_path = tv.get("poster_path")

    return MediaItem(
        id=tv["id"],
        media_type="tv",
        title=tv["title"],
        release_year=int(release_date[:4]) if release_date else None,
        description=tv["overview"],
        image_url=f"{IMAGE_BASE_URL}{poster_path}" if poster_path else None,
    )


async def get_television() -> MediaList:
    data = await tmdb.discover_television()
    return MediaList(results=[to_media_item(tv) for tv in data["results"]])