from app import unlocks, find_by_name, codes_in

def test_unlocks_several():
    assert set(unlocks("MAST10005")) == {"MAST10006", "MAST10007"}

def test_unlocks_none():
    assert unlocks("COMP30026") == []

def test_both_all_and_or():
    assert set(unlocks("COMP10002")) == {"COMP30027", "COMP20008", "SWEN20003", "INFO20003", "COMP20003"}

def test_several_name_matches():
    assert set(find_by_name("Calculus")) == {"MAST10005", "MAST10006"}

def test_no_name_matches():
    assert find_by_name("zzzzz")== []

def test_odd_capitals():
    assert set(find_by_name("alGoriThms")) == {"COMP10002", "COMP20003"}

def test_nested_group():
   assert codes_in({"all": ["INFO20003", "COMP20008", {"any": ["INFO30005", "SWEN30006"]}]}) == ["INFO20003", "COMP20008", "INFO30005", "SWEN30006"] 

def test_no_prereq():
    assert codes_in({"all": []}) == []