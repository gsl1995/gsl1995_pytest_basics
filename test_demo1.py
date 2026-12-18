import pytest

# test should start with test or end with test\

def test_m1():
    a = 3
    b = 4
    assert a+1 == b, "test passed"
    assert a == b, "test failed as a is not equal to b"
    
def test_m2():
    name = "Gauri"
    assert name.upper() == "GAURI"
    
def test_m3():
    assert True
    
def test_m4():
    assert False
    
@pytest.mark.home
def test_m5():
    100 == 100
    
def test_m6():
    assert "naveen" == "NaVEEN"

def test_login():
    assert "admin" == "admin"