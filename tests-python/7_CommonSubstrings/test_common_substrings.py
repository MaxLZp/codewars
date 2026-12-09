def substring_test(s1, s2):
    for i in range(0, len(s2)-1):
        if s2[i:i+2].lower() in s1.lower():
            return True

    return False


def test_common_substrings():
    assert substring_test("Something","Home") == True
    assert substring_test("Something","Fun") == False
    assert substring_test("Something","") == False
    assert substring_test("","Something") == False
    assert substring_test("BANANA","banana") == True
    assert substring_test("test","lllt") == False
    assert substring_test("","") == False
    assert substring_test("1234567","541265") == True
    assert substring_test("supercalifragilisticexpialidocious","SoundOfItIsAtrocious") == True
    assert substring_test("LoremipsumdolorsitametconsecteturadipiscingelitAeneannonal"
                            "iquetligulautplaceratorciSuspendissepotentiMorbivolutpatau"
                            "ctoripsumegetaliquamPhasellusidmagnaelitNullamerostelluste"
                            "mporquismolestieaornarevitaediamNullaaliquamrisusnonviverr"
                            "asagittisInlaoreetultricespretiumVestibulumegetnullatincid"
                            "untsempersemacrutrumfelisPraesentpurusarcutempusnecvariusi"
                            "dultricesaduiPellentesqueultriciesjustolobortisrhoncusdign"
                            "issimNuncviverraconsequatblanditUtbibendumatlacusactristiq"
                            "ueAliquamimperdietnuncsempertortorefficiturviverra","thisisalongstringtest") == True

    assert substring_test("TakeMeThere","Home") == True