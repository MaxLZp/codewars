def even_numbers_before_fixed(sequence, fixed_element):
    if fixed_element not in sequence:
        return -1
    
    count = 0
    for n in sequence:
        if n == fixed_element:
            return count
        if n % 2 == 0:
            count += 1
    return count


def test_simple_fun_263_even_numers_before_fixed():
    assert even_numbers_before_fixed([1, 4, 2, 6, 3, 1], 6) == 2
    assert even_numbers_before_fixed([2, 2, 2, 1], 3) == -1
    assert even_numbers_before_fixed([2, 3, 4, 3], 3) == 1
    assert even_numbers_before_fixed([1, 3, 4, 3], 3) == 0
