# def ldta(n):
#     if n in (1, 10, 100, 1000, 10000):
#         return None

#     num = n
#     nums = [0] * 10
#     while True:
#         for c in f'{num}':
#             nums[int(c)] = 1
#             if nums.count(0) == 0:
#                 return int(c)
#         num *= n

def ldta(n):
    """ Ver.2 """
    
    def is_power_of_10(n):
        while n > 1:
            if n % 10 != 0:
                return False
            n //= 10

        return True

    
    if is_power_of_10(n):
        return None

    num = n
    nums = set()
    while True:
        for c in f'{num}':
            nums.add(c)
            if len(nums) == 10:
                return int(c)
        num *= n


def test_last_digit_to_appear_in_sequence_of_powers():
    assert ldta(100) == None
    assert ldta(2) == 7
    assert ldta(3) == 0
    assert ldta(8) == 7
    assert ldta(1111) == 9
    assert ldta(3000) == 5
    