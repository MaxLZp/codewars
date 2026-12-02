def list_lower_case(lst):
    return [i.lower() if isinstance(i, str) else i for i in lst]


def test_lowercase_strings_in_array():
    assert list_lower_case(['Red', 'Green']) == ['red', 'green']
    assert list_lower_case([1, 'Green']) == [1, 'green']
