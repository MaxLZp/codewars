def pattern(n):
    if n <= 0:
        return ''
    
    t, d = divmod(n, 10)
    
    r = [' '] * (n - 1)
    r += [str(i % 10) for i in range(1, 11)] * t
    r += map(str, list(range(1, d+1)))
    r = ''.join(r)
    
    res = r + "\n"
    for i in range(1, n):
        res += r[i:] + ' '*i +"\n"
    res = res.rstrip("\n")
    
    return res


def test_complete_the_pattern_10_parallelogram():
    assert pattern(3) == "  123\n 123 \n123  "
    assert pattern(5) == "    12345\n   12345 \n  12345  \n 12345   \n12345    "
    assert pattern(8) == "       12345678\n      12345678 \n     12345678  \n    12345678   \n   12345678    \n  12345678     \n 12345678      \n12345678       "
    assert pattern(-3) == ""
    assert pattern(-11) == ""
    assert pattern(-25) == ""
    assert pattern(0) == ""
    assert pattern(16) == "               1234567890123456\n              1234567890123456 \n             1234567890123456  \n            1234567890123456   \n           1234567890123456    \n          1234567890123456     \n         1234567890123456      \n        1234567890123456       \n       1234567890123456        \n      1234567890123456         \n     1234567890123456          \n    1234567890123456           \n   1234567890123456            \n  1234567890123456             \n 1234567890123456              \n1234567890123456               "