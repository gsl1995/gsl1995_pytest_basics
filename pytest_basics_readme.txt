import pytest

# create number of testcases

# testname should mandatorily start with test_
# file name should  start or end with test so, tests under this file wont be executed

# to execute a single file go to PyTestSession folder and run > python -m pytest .\test_demo.py

# If you are in PyTest folder then all the test_ files will be execute and all the tests inside it will run

#  python -m pytest -k login -v: -k will pick all the testcases which have work login in it

# python -m pytest -m login : if you have to use marker and run those selected tests combined then use marker like @pytest.mark.login on top of any test
@pytest.mark.login
def test_m3():
    assert True
    
# Parallel Execution : -n 5 means 5 browser will be open
python -m pytest .\test_webpage_login.py -n 5
 
 
# Generate report -s --html=
python -m pytest .\test_google_test.py -v -s --html=google_test.report.html

# 2 ways of calling fixtures, init_driver is a fixture function
@pytest.mark.usefixtures("init_driver")  
def test_google_url():
    assert driver.current_url == "https://www.google.com/9999"
    
def test_google_title(init_driver):
    assert driver.title == "Google"
    
# call fixture function
@pytest.fixture(scope='module')
def init_driver():
    global driver.....
    
# Alternative to fixture is setup_module and teardown_module

# params are written like @pytest.fixture(params=["chrome","firefox"], scope='class')

# to run parallel use -n
 python -m pytest test_fixture_param.py -v -n 2 

# If parent class has its child class then child class does not have to call fixture everytime
If Parent class has called fixture then all the functions def from child class can be a part of that fixture

eg     
class Test_Google_Firefox(Base_Firefox_Test):-> Base_Firefox_Test is parent/base class 