# cOMMAND TO RUN PS D:\Gauri\pyTest\PyTestSessions> python -m pytest test_example_fixture.py -v -s --html=sample_fixture.html
# 
import pytest

@pytest.fixture(scope='module')
def abc():
    print("Inside fixture")
    
    yield
    
    print("Post Fixture")
    
    
def test_before(abc):
    print("should be executed before")
    assert True
    
    '''Output:
test_example_fixture.py::test_before Inside fixture
should be executed before
PASSEDPost Fixture'''


def test_after():
    print("Inside after")
    assert True
    
'''Output:
test_example_fixture.py::test_after Inside fixture
Inside after
PASSEDPost Fixture
'''