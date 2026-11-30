def char_to_ascii(s):
    if not s:
        return None
    return {c:ord(c) for c in s if c.isalpha()}

  
def test_char_to_ascii():
    assert char_to_ascii("") == None
    assert char_to_ascii("a") == {"a" : 97}
    assert char_to_ascii("aaa") == {"a" : 97}
    assert char_to_ascii("hello world") == {"h" : 104, "e" : 101, "l" : 108, "o" : 111, "w" : 119, "r" : 114, "d" : 100}
    assert char_to_ascii("ABaa ^") == {"A" : 65, "B" : 66, "a" : 97}
    assert char_to_ascii("/") == {}
 
    