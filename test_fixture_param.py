#To tun:  python -m pytest test_fixture_param.py -v -n 2

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.firefox.service import Service as FirefoxService

from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

@pytest.fixture(params=["chrome","firefox"], scope='class')
def init_driver(request):
    if request.param == "chrome":
        web_driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    elif request.param == "firefox":
        web_driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
    else:
        raise ValueError(f"Unsupported browser: {request.param}")
    request.cls.driver = web_driver
    
    
@pytest.mark.usefixtures("init_driver")
class BaseTest:
    driver: webdriver.Remote
   
    
class Test_google(BaseTest):
    def test_google_title(self):
        self.driver.get("http://google.com")
        assert self.driver.title =="Google"
    
    def test_ggogle_url(self):
        self.driver.get("http://google.com")
        assert self.driver.current_url =="https://www.google.com/"