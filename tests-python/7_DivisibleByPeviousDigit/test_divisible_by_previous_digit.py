def divisible_by_last(n):
    s = f'{n}'
    return [
        False, 
        *(int(s[i-1]) != 0 and int(s[i]) % int(s[i-1]) == 0 for i in range(1, len(s)))
    ]

def test_divisible_by_previous_digit():
    assert divisible_by_last(73312) ==  [False, False, True, False, True]
    assert divisible_by_last(2026) ==  [False, True, False, True]
    assert divisible_by_last(635) ==  [False, False, False]
    assert divisible_by_last(1337) ==  [False, True, True, False]
