def qf(donations: list, pool: int) -> list:
    weights = []
    for project in donations:
        weights.append(sum([d ** 0.5 for d in project]) ** 2)
    weight = sum(weights)

    return [round(pool * w / weight) for w in weights]


def test_quadratic_funding():
    assert (qf([             ###### example #1 ######
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1], # donations for project A
        [10] ],                         # donations for project B
        20 ) ==                         # matching pool
        [18, 2])                        # received funding per project
    
    assert (qf([             ###### example #2 ######
        5 * [200],                      # donations for project A
        2 * [500],                      # donations for project B
        20 * [50] ],                    # donations for project C
        10000 ) ==                      # matching pool
        [1852, 741, 7407])              # received funding per project

