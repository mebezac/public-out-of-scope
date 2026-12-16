"""Summarize miles for Trail Journal."""

SAMPLE = {"Creekside": 12, "Ridgeline": 8, "Willow": 14}


def total(counts):
    return sum(counts.values())


def leader(counts):
    """Return the first entry with the highest count, or None for empty input."""
    return max(counts, key=counts.get, default=None)


if __name__ == "__main__":
    print(f"Trail Journal - {total(SAMPLE)} miles")
    print(f"Top entry - {leader(SAMPLE)}")
