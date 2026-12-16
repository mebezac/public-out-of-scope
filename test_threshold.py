from tally import SAMPLE
from threshold import at_least


def test_threshold():
    assert at_least(SAMPLE, 12) == ["Creekside", "Willow"]
    assert at_least(SAMPLE, 15) == []
    assert at_least({}, 0) == []


if __name__ == "__main__":
    test_threshold()
