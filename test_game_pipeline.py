from game_pipeline import extract, transform


def test_extract_returns_players():
    assert len(extract()) == 3


def test_transform_gives_stars():
    assert transform([("Zoe", 200)]) == [("Zoe", 200, "****")]
