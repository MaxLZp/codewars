def arr_adder(arr):
    """Other"""
    return ' '.join([''.join(list(col)) for col in zip(*arr)])


# def arr_adder(arr):
#     """My"""
#     res = ''
#     for i in range(len(arr[0])):
#         r = ''
#         for j in range(len(arr)):
#             r += arr[j][i]
#         res += f' {r.strip(' ')}'
#     return res.strip(' ')


def test_adding_arrays():
    assert arr_adder([
        ['J','L','L','M'],
        ['u','i','i','a'],
        ['s','v','f','n'],
        ['t','e','e','' ]
    ]) == "Just Live Life Man"

    assert arr_adder([
        ['T','M','i','t','p','o','t','c'],
        ['h','i','s','h','o','f','h','e'],
        ['e','t','', 'e','w','', 'e','l'],
        ['', 'o','', '', 'e','', '', 'l'],
        ['', 'c','', '', 'r','', '', '' ],
        ['', 'h','', '', 'h','', '', '' ],
        ['', 'o','', '', 'o','', '', '' ],
        ['', 'n','', '', 'u','', '', '' ],
        ['', 'd','', '', 's','', '', '' ],
        ['', 'r','', '', 'e','', '', '' ],
        ['', 'i','', '', '', '', '', '' ],
        ['', 'a','', '', '', '', '', '' ]
    ]) == "The Mitochondria is the powerhouse of the cell"
