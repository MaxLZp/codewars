def sort_by_binary_ones (numList):
    return sorted(numList, key = lambda n: (-f'{n:b}'.count('1'), len(f'{n:b}'), n))


def test_sort_by_binary_ones():
   assert sort_by_binary_ones([1, 3]) == [3, 1]
   assert sort_by_binary_ones([1, 2, 3, 4]) == [3, 1, 2, 4]
   assert sort_by_binary_ones([1, 2, 3, 4]) == [3, 1, 2, 4]
   assert sort_by_binary_ones([1, 3]) == [3, 1]
   assert sort_by_binary_ones([1, 15, 7, 3, 5]) == [15, 7, 3, 5, 1]
   assert sort_by_binary_ones([80, 21]) == [21, 80]
   assert sort_by_binary_ones([0, 1024, 33]) == [33, 1024, 0]
   assert sort_by_binary_ones([2, 2048, 3]) == [3, 2, 2048]
   assert sort_by_binary_ones([5, 2049, 3]) == [3, 5, 2049]
   assert sort_by_binary_ones([1,5,21,7,44,99,50,51,49,80,33,25]) == [ 51, 99, 7, 21, 25, 44, 49, 50, 5, 33, 80, 1 ]
  