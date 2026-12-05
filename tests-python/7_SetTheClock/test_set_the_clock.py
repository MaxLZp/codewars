def set_clock(time, buttons):
    hrs, mins = map(int, time.split(':'))
    hrs = (hrs + buttons.count('H')) % 24 or 24
    mins = (mins + buttons.count('M')) % 60

    return f'{hrs}:{mins:02}'


def test_set_the_clock():
    assert set_clock("9:21", ['M', 'M', 'M', 'M', 'H', 'H', 'M']) == "11:26"
    assert set_clock("16:54", ['M', 'M', 'H', 'M', 'M', 'H', 'H', 'H', 'M', 'H', 'H', 'M', 'H', 'H']) == "24:00"
