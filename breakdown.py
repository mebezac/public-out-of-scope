"""List the Trail Journal counts alphabetically."""

from tally import SAMPLE


def breakdown(counts):
    return [f"{name} - {counts[name]} miles" for name in sorted(counts, key=str.casefold)]


if __name__ == "__main__":
    for line in breakdown(SAMPLE):
        print(line)
