def bear_fur(bears):
    map = {
        'black': {
            'black': 'black',
            'brown': 'dark brown',
            'white': 'grey',
        },
        'brown': {
            'brown': 'brown', 
            'black': 'dark brown', 
            'white': 'light brown', 
        },
        'white': {
            'white': 'white',
            'black': 'grey',
            'brown': 'light brown',
        }
    }
    
    try:
        return map[bears[0]][bears[1]]
    except KeyError:
        return 'unknown'


def test_offpring_traits():
    assert bear_fur(['black', 'black']) == 'black'
    assert bear_fur(['white', 'white']) == 'white'
    assert bear_fur(['brown', 'brown']) == 'brown'
    assert bear_fur(['black', 'brown']) == 'dark brown'
    assert bear_fur(['black', 'white']) == 'grey'
    assert bear_fur(['white', 'brown']) == 'light brown'
    assert bear_fur(['pink', 'black']) == 'unknown'