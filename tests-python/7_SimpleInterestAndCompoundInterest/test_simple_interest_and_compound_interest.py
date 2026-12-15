def interest(p, r, n):
    return [round(p + (p * r * n)), round(p * (1+r)**n)]


def test_simple_interest_and_compound_interest():
    assert interest(100, 0.1,  1) == [110, 110]
    assert interest(100, 0.1,  2) == [120, 121]
    assert interest(100, 0.1, 10) == [200, 259]
    
    assert interest(100, 0.1, 0) == [100, 100]
    assert interest(6754, 0.255, 29) == [56700, 4900373]
    
    assert interest(3382, 0.9, 46) == [143397, 22482222785097776]
