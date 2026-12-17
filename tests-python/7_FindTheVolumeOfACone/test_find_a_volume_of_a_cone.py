def volume(r, h):
    import math
    return math.floor((math.pi * r * r * h) / 3)


def test_find_a_volume_of_a_cone():
    import pytest
    pytest.approx(153, rel=1e-2) == volume(7, 3)
    pytest.approx(98520, rel=1e-2) == volume(56, 30)
    pytest.approx(0, rel=1e-2) == volume(0, 10)
    pytest.approx(0, rel=1e-2) == volume(10, 0)
    pytest.approx(0, rel=1e-2) == volume(0, 0)

