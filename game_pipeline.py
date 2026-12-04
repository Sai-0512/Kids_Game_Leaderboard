"""Kids Game Star Leaderboard - a tiny ETL pipeline."""


def extract():
    # Pretend these scores come from a kids' game
    return [("Mia", 120), ("Leo", 80), ("Zoe", 200)]


def transform(rows):
    # 1 star for every 50 points
    return [(name, score, "*" * (score // 50)) for name, score in rows]


def load(rows):
    # Print the leaderboard, highest score first
    for name, score, stars in sorted(rows, key=lambda r: -r[1]):
        print(f"{name}: {score} {stars}")


if __name__ == "__main__":
    load(transform(extract()))
