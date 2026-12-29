from pydantic import AliasChoices, BaseModel, Field


class TmdbTitle(BaseModel):
    id: int
    title: str = Field(validation_alias=AliasChoices("title", "name"))
    overview: str
    release_date: str | None = Field(
        default=None, validation_alias=AliasChoices("release_date", "first_air_date")
    )
    poster_path: str | None = None
    backdrop_path: str | None = None


class TmdbTitleList(BaseModel):
    results: list[TmdbTitle]


class TmdbGenre(BaseModel):
    name: str


class TmdbDetails(TmdbTitle):
    adult: bool
    genres: list[TmdbGenre]


class TmdbProvider(BaseModel):
    provider_name: str


class TmdbRegion(BaseModel):
    link: str
    flatrate: list[TmdbProvider] = []


class TmdbWatchProviders(BaseModel):
    results: dict[str, TmdbRegion] = {}