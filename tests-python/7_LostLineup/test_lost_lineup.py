def find_lineup(distances):
    if sum(distances) != (0 + len(distances) - 1) * len(distances) / 2:
        return []
    
    t = list(zip(distances, range(1, 1+len(distances))))
    return [e[1] for e in sorted(t, key=lambda e: e[0])]

# def find_lineup(distances):
#     """Other"""
#     try:
#         return [distances.index(i) + 1 for i in range(len(distances))]
#     except ValueError:
#             return []

def test_lost_lineup():
    assert find_lineup([1, 2, 0]) == [3, 1, 2]
    assert find_lineup([1, 4, 2, 6, 8, 0, 5, 7, 3]) == [6, 1, 3, 9, 2, 7, 4, 8, 5]
    assert find_lineup([0]) == [1]
        
    assert find_lineup([1]) == []
    assert find_lineup([1, 0, 1]) == []
    assert find_lineup([1, 2, 0, 4]) == []
 
