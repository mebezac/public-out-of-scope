"""Summarize miles for Trail Journal."""

SAMPLE = {"Creekside": 12, "Ridgeline": 8, "Willow": 14}


def total(counts):
    return sum(counts.values())


if __name__ == "__main__":
    print(f"Trail Journal - {total(SAMPLE)} miles")
