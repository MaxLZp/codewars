def build_or_buy(hand):
    if not hand:
        return []
    
    objects = {
        'bw': 'road',
        'bwsg': 'settlement',
        'ooogg': 'city',
        'osg': 'development'
    }
    
    result = []
    for key in objects.keys():
        h = key
        for c in hand:
            if c not in key:
                continue
            h = h.replace(c, '', 1)

        if len(h) == 0:
            result.append(objects.get(key))
        
    return result
    

def test_letterss_of_natac_build_or_buy():
    assert build_or_buy("bwoo") == ["road"]
    assert set(build_or_buy("bwsg")) == set(["road", "settlement"])
    assert build_or_buy("") == []
    assert build_or_buy("ogogoogogo") == ["city"]
    assert build_or_buy("bwbwwwbb") == ["road"]
    assert set(build_or_buy("wgbooboosbssgbswos")) == set(["road", "development", "settlement", "city"])
