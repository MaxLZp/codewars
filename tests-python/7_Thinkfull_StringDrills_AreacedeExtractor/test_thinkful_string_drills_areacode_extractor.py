def area_code(text):
    import re
    
    return re.findall(r'\((\d{3})\)', text)[0] or ''


def test_thinkful_string_drills_areacode_extractor():
    assert area_code("The supplier's phone number is (555) 867-5309") == '555'
    assert area_code("Grae's cell number used to be (123) 456-7890") == '123'
    assert area_code("The 102nd district court's fax line is (124) 816-3264") == '124'
