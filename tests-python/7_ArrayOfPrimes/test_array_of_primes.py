
def primes(start: int, end: int) -> list[int] | None:
    """Version 2: Sieve of Eratosthenes"""
    if end < 2 or start > end:
        return None
    
    nums = [True] * (end+1)
    nums[0] = nums[1] = False
    for num in range(2, int(end ** 0.5) + 1):
        if nums[num]:
            for m in range(num * num, end+1, num):
                nums[m] = False
        
    return [num for num in range(max(2, start), end + 1) if nums[num]] or None


#     """Version 1"""
# def is_prime(num: int) -> bool:
#     if num <= 1 :
#         return False
#    
#     for i in range(2, int(num ** 0.5) + 1):
#         if num % i == 0:
#             return False
# 
#     return True
# 
# def primes(start: int, end: int) -> list[int] | None:
#     return [n for n in range(start, end+1) if is_prime(n)] or None
 

def test_array_of_primes():
    assert primes(   5,    7) == [5, 7]
    assert primes( 100,  110) == [101,103,107,109]
    assert primes(   1,  100) == [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
    assert primes(   1, 1000) == [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251,257,263,269,271,277,281,283,293,307,311,313,317,331,337,347,349,353,359,367,373,379,383,389,397,401,409,419,421,431,433,439,443,449,457,461,463,467,479,487,491,499,503,509,521,523,541,547,557,563,569,571,577,587,593,599,601,607,613,617,619,631,641,643,647,653,659,661,673,677,683,691,701,709,719,727,733,739,743,751,757,761,769,773,787,797,809,811,821,823,827,829,839,853,857,859,863,877,881,883,887,907,911,919,929,937,941,947,953,967,971,977,983,991,997]
    assert primes( 114,  126) == None
    assert primes(   1,   13) == [2,3,5,7,11,13]
    assert primes(   0,    1) == None
    assert primes(2450, 2500) == [2459, 2467, 2473, 2477]
    assert primes(-100,  -50) == None
    assert primes(3000, 3100) == [3001, 3011, 3019, 3023, 3037, 3041, 3049, 3061, 3067, 3079, 3083, 3089]
    assert primes(   5,    5) == [5]
    assert primes(   6,    6) == None
