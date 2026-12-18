import pytest

@pytest.mark.login
def test_m3():
    assert True
    
def test_m4():
    assert False
    
def test_m5():
    100 == 100
    
def test_m6():
    assert "naveen" == "NaVEEN"
    
@pytest.mark.login
def test_login():
    assert "admin" == "1admin"
    
    
    '''
    Response of python -m pytest
    PyTestSessions\test_demo.py .F.F                                          [ 30%]
PyTestSessions\test_demo1.py F..F.F                                       [ 76%]
PyTestSessions\test_demo3.py F..                                          [100%]

'''
    