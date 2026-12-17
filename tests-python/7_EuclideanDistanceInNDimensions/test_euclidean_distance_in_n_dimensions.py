def euclidean_distance(point1: list[int], point2: list[int]) -> float:
    dist = 0
    for i in range(0, len(point1)):
        dist += (point1[i] - point2[i]) ** 2
        
    return dist ** 0.5

  
def test_euclidean_distance_in_n_dimensions():
    import pytest
    
    point1 = [-1]
    point2 = [2]
    assert pytest.approx(3.0, 1e-6) == euclidean_distance(point1, point2)

    point1 = [-1, 2]
    point2 = [2, 4]
    assert pytest.approx(3.605551275463989, 1e-6) == euclidean_distance(point1, point2)

    point1 = [-1, 2, 5]
    point2 = [2, 4, 9]
    assert pytest.approx(5.385164807134504, 1e-6) == euclidean_distance(point1, point2)
