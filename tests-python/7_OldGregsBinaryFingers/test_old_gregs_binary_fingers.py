def binary_fingers(bin_string):
    fingers = ['Pinkie','Ring','Middle','Index','Thumb']
    return [fingers[len(fingers) - 1 - i] for i, c in enumerate(bin_string[::-1]) if c != '0'][::-1]


def test_old_gregs_binary_fingers():
    sample_test_cases = [
        (     '', []),
        (  '101', ['Middle','Thumb']),
        ('11111', ['Pinkie','Ring','Middle','Index','Thumb']),
    ]
    for bin_string, expected in sample_test_cases:
        assert binary_fingers(bin_string) == expected