def shared_bits(a, b):
    return bin(a & b).count('1') > 1
     

def test_shared_bit_counter():
    def do_test(a, b, expected):
        assert shared_bits(a, b) == expected
    
    do_test(1, 2, False)
    do_test(16, 8, False)
    do_test(1, 1, False)
    do_test(2, 3, False)
    do_test(7, 10, False)
    do_test(43, 77, True)
    do_test(7, 15, True)
    do_test(23, 7, True)
