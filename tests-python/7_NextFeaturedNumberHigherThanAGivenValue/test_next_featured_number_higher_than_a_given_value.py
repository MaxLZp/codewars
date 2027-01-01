def next_numb(val):
    next = val // 3 * 3
    while next < 9999999999:
        next += 3
        if (
            next % 2 != 0 
            and 
            len(f'{next}') == len(set(list(f'{next}')))
        ):
            return next

    return "There is no possible number that fulfills those requirements"


def test_next_featured_number_higher_than_a_given_value():
    assert next_numb(12) == 15
    assert next_numb(13) == 15
    assert next_numb(99) == 105
    assert next_numb(999999) == 1023459
    assert next_numb(9999999999) == "There is no possible number that fulfills those requirements"
