from app import unlocks

def test_unlocks_several():
    assert set(unlocks("MAST10005")) == {"MAST10006", "MAST10007"}

def test_unlocks_none():
    assert unlocks("COMP30026") == []

def test_both_all_and_or():
    assert set(unlocks("COMP10002")) == {"COMP30027", "COMP20008", "SWEN20003", "INFO20003", "COMP20003"}