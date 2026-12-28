from app import unlocks, find_by_name

def test_unlocks_several():
    assert set(unlocks("MAST10005")) == {"MAST10006", "MAST10007"}

def test_unlocks_none():
    assert unlocks("COMP30026") == []

def test_both_all_and_or():
    assert set(unlocks("COMP10002")) == {"COMP30027", "COMP20008", "SWEN20003", "INFO20003", "COMP20003"}

def test_several_name_matches():
    assert set(find_by_name("Calculus")) == {"MAST10005", "MAST10006"}

def test_no_name_matches():
    assert find_by_name("Computer")== "zzzz"

def test_odd_capitals():
    assert set(find_by_name("alGoriThms")) == {"COMP10002", "COMP20003"}