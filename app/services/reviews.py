from typing import Literal

from app.models.media import Review

# Mock data until reviews come from Supabase.
MOCK_REVIEWS = {
    "Mara": [
        (True, "I went in with low expectations and it won me over. The two leads carry every scene they share."),
        (False, "It looks great, but I never cared who came out on top. The story keeps explaining itself."),
        (True, "Warm, funny and a little sad. I thought about the ending for days."),
    ],
    "Theo": [
        (True, "Lean and well shot. The middle drags a bit, but I never wanted to look away."),
        (True, "Exactly what it promises. Watch it with friends and don't overthink it."),
        (False, "One good idea, stretched well past its limit. I checked the time more than once."),
        (True, "The quiet scenes are the best part. It trusts you to keep up."),
    ],
    "Ines": [
        (False, "Too many characters and not enough time with any of them. I wanted to like it more."),
        (True, "I would watch it again tomorrow. The music alone is worth it."),
    ],
}


async def get_reviews(
    media_type: Literal["movie", "tv"], media_ids: list[int]
) -> dict[int, list[Review]]:
    return {media_id: get_mock_reviews(media_id) for media_id in media_ids}


def get_mock_reviews(media_id: int) -> list[Review]:
    if media_id % 5 == 0:
        return []

    reviews = []
    for name, options in MOCK_REVIEWS.items():
        recommendation, text = options[media_id % len(options)]
        reviews.append(Review(name=name, review_description=text, recommendation=recommendation))
    return reviews