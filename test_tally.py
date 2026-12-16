from tally import SAMPLE, leader, total


def test_total():
    assert total(SAMPLE) == 34
    assert total({}) == 0
    assert total({"Creekside": 0}) == 0


def test_leader():
    assert leader(SAMPLE) == "Willow"
    assert leader({}) is None
    assert leader({"Ridgeline": 5, "Creekside": 5}) == "Ridgeline"


if __name__ == "__main__":
    test_total()
    test_leader()
