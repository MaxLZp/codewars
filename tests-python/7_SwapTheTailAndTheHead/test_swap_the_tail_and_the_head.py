# def swap_head_tail(arr):
#     """Ver.1"""
#     import math
#     middle = math.ceil(len(arr) / 2)
#     result = arr[middle:]
#     if len(arr) % 2 != 0:
#         result.append(arr[middle - 1])
#         result += arr[:middle - 1]
#     else:
#         result += arr[:middle]

#     return result

def swap_head_tail(arr):
    """Ver.2"""
    p, m = divmod(len(arr), 2)
    return arr[p+m:] + [arr[p]] * m + arr[:p]


def test_swap_the_tail_and_the_head():
    assert swap_head_tail([ 1, 2, 3, 4, 5 ] ) == [ 4, 5, 3, 1, 2 ]
    assert swap_head_tail([ -1, 2 ]) == [ 2, -1 ]
    assert swap_head_tail([ 1, 2, -3, 4, 5, 6, -7, 8 ]) == [ 5, 6, -7, 8, 1, 2, -3, 4 ]
    assert swap_head_tail([ 1 ]) == [ 1 ]
