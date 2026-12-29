from typing import Literal

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel

from typing import Literal

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class CamelModel(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        validate_by_name=True,
        validate_by_alias=True,
    )


class Review(CamelModel):
    name: str
    review_description: str
    recommendation: bool


class MediaItem(CamelModel):
    id: int
    media_type: Literal["movie", "tv"]
    title: str
    release_year: int | None = None
    description: str
    image_url: str | None = None
    backdrop_url: str | None = None
    streaming_service: str | None = None
    streaming_url: str | None = None
    reviews: list[Review] = []


class MediaList(CamelModel):
    results: list[MediaItem]  


class MediaDetails(CamelModel):
    id: int
    media_type: Literal["movie", "tv"]
    adult: bool
    title: str
    description: str
    release_date: str | None = None
    genre_name: list[str] = []
    image_url: str | None = None
    backdrop_url: str | None = None
    streaming_service: str | None = None
    streaming_url: str | None = None
    reviews: list[Review] = []