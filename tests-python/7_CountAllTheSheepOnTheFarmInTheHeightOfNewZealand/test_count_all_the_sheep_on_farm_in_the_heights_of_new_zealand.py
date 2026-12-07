def lost_sheep(friday,saturday,total):
    return total - sum(friday) - sum(saturday)


def test_count_all_the_sheep_on_farm_in_the_heights_of_new_zealand():
    assert lost_sheep([1,2],[3,4],15) == 5
    assert lost_sheep([3,1,2],[4,5],21) == 6
    assert lost_sheep([5,1,4],[5,4],29) == 10
