from app.models.media import MediaItem, MediaList
from app.services import tmdb

IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w500"


def to_media_item(movie: dict) -> MediaItem:
    release_date = movie.get("release_date")
    poster_path = movie.get("poster_path")

    return MediaItem(
        id=movie["id"],
        media_type="movie",
        title=movie["title"],
        release_year=int(release_date[:4]) if release_date else None,
        description=movie["overview"],
        image_url=f"{IMAGE_BASE_URL}{poster_path}" if poster_path else None,
    )


async def get_movies() -> MediaList:
    data = await tmdb.discover_movies()
    return MediaList(results=[to_media_item(movie) for movie in data["results"]])