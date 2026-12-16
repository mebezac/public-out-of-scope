from breakdown import breakdown
from tally import SAMPLE


def test_breakdown():
    assert len(breakdown(SAMPLE)) == 3
    assert "Ridgeline - 8 miles" in breakdown(SAMPLE)
    assert breakdown({"Z": 2, "a": 1}) == ["a - 1 miles", "Z - 2 miles"]
    assert breakdown({}) == []


if __name__ == "__main__":
    test_breakdown()
