def check_sequence(sequence, l, n):
    import re
    s = re.sub(rf'(?<!H)H{{{l}}}(?!H)|(?<!T)T{{{l}}}(?!T)', '_', sequence)
    return s.count('_') == n
    
    
def test_srtreaky_patterns_in_coin_flips():
    assert check_sequence('HTHHHHTHTT', 4, 1) == True
    assert check_sequence('HTHTTTHTTT', 3, 2) == True
    assert check_sequence('TTHHHHH', 6, 1) == False
    assert check_sequence('HTHHTT', 2, 1) == False
    assert check_sequence('HTHTT', 2, 1) == True
    assert check_sequence('TTHHTTTT', 2, 1) == False
    assert check_sequence('HTHHHHHHHTTHHTHHTHTTHH', 2, 5) == True
    assert check_sequence('TTTT', 2, 2) == False
