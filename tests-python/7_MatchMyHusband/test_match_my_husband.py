def match(usefulness, months):
    return "Match!" if sum(usefulness) >= 100 * (0.85 ** months) else "No match!"


def test_match_my_husband():
    assert match([15,24,12], 4) == "No match!"
    assert match([26,23,19], 3) == "Match!"
    assert match([11,25,36], 1) == "No match!"
    assert match([22,9,24], 5) == "Match!"
    assert match([8,11,4], 10) == "Match!"
    assert match([17,31,21], 2) == "No match!"
    assert match([34,25,36], 1) == "Match!"
    assert match([35,35,29], 0) == "No match!"
    assert match([35,35,30], 0) == "Match!"
    assert match([35,35,31], 0) == "Match!"
