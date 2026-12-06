def to24hourtime(hour, minute, period):
    # hour will always range from 1 to 12 (inclusive)
    # minute will always range from 0 to 59 (inclusive)
    # period will always be either "am" or "pm"
    hours = hour
    if (hours == 12):
        hours = 0 if period == 'am' else 12
    else:
        hours = (hours + (12 if period == 'pm' else 0)) % 24

    return f'{hours:02}{minute:02}'


def test_converting_12hour_time_to_24hour_time():
    assert to24hourtime( 1,  0, 'am') == '0100'
    assert to24hourtime( 1,  0, 'pm') == '1300'
    assert to24hourtime(12,  0, 'am') == '0000'
    assert to24hourtime(12,  0, 'pm') == '1200'
    assert to24hourtime( 6, 30, 'am') == '0630'
    assert to24hourtime( 9, 45, 'pm') == '2145'
