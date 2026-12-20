def are_equally_strong(your_left, your_right, friends_left, friends_right):
    return max(your_left, your_right) == max(friends_left, friends_right) and min(your_left, your_right) == min(friends_left, friends_right)


def test_simple_fun69_are_equally_strong():
    assert are_equally_strong(10, 15, 15, 10) == True
    assert are_equally_strong(15, 10, 15, 10) == True
    assert are_equally_strong(10, 10, 10, 10) == True
    assert are_equally_strong(15, 10, 15, 9) == False
    assert are_equally_strong(10, 5, 5, 10) == True
    assert are_equally_strong(1, 10, 10, 0) == False
    assert are_equally_strong(10, 5, 11, 4) == False
    