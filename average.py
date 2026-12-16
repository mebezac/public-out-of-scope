"""Report average miles per entry in Trail Journal."""

from tally import SAMPLE, total


def average(counts):
    return total(counts) / len(counts) if counts else 0.0


if __name__ == "__main__":
    print(f"Average per entry - {average(SAMPLE):.2f} miles")
