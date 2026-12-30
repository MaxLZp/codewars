def random_case(x):
    import random
    # return ''.join(c if random.randint(1,2) % 2 == 0 else c.upper() for c in x.lower())
    
    """Other"""
    return ''.join(random.choice([c.upper(), c.lower()]) for c in x)


def test_random_case():
    v = [
        "Lorem ipsum dolor sit amet, consectetur adipiscing elit",
        "Donec eleifend cursus lobortis",
        "THIS IS AN ALL CAPS STRING",
        "this is an all lower string"
    ]

    for i in v:
        r = random_case(i)
        assert r.lower() == i.lower()
        assert r != i
        assert r != i.upper()
        assert r != i.lower()
