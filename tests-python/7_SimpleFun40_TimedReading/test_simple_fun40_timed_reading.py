def timed_reading(max_length, text):
    import re
    return len([ w for w in re.sub(fr'\W+', ' ', text).split() if len(w) <= max_length])


def test_simple_fun40_timed_reading():
    assert timed_reading(4, "The Fox asked the stork, 'How is the soup?'") == 7
    assert timed_reading(1, "...") == 0
    assert timed_reading(3, "This play was good for us.") == 3
    assert timed_reading(3, "Suddenly he stopped, and glanced up at the houses") == 5
    assert timed_reading(6, "Zebras evolved among the Old World horses within the last four million years.") == 11
    assert timed_reading(5, "Although zebra species may have overlapping ranges, they do not interbreed.") == 6
    assert timed_reading(1, "Oh!") == 0
    assert timed_reading(5, "Now and then, however, he is horribly thoughtless, and seems to take a real delight in giving me pain.") == 14
