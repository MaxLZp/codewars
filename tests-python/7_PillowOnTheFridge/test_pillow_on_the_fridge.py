def pillow(s):
    for i, c in enumerate(s[0]):
        if c == 'n' and s[1][i] == 'B':
            return True

    return False


def pillow(s):
    """Other"""
    return ('n','B') in zip(*s)

   
def test_pillow_on_the_fridge():
    assert pillow(['EvH/KNikBiyxfeyK/miCMj', 'I/HwjnHlFLlahMOKNadps']) == False
    assert pillow(['\\DjQ\\[zv]SpG]Z/[Qm\\eLL', 'amwZArsaGRmibriXBgTRZp']) == False
    assert pillow([ 'n', 'B' ]) == True
    assert pillow(['yF[CeAAiNihWEmKxJc/NRMVn', 'rMeIa\\KAfbjuLiTnAQxNw[XB']) == True
    assert pillow(['inECnBMAA/u', 'ABAaIUOUx/M']) == True
     