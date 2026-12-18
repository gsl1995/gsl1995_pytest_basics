import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.firefox.service import Service as FirefoxService

from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

@pytest.fixture(scope='class')
def init_chrome_driver(request):
    chrome_driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    request.cls.driver = chrome_driver
    yield
    chrome_driver.close()
    
@pytest.fixture(scope='class') 
def init_firefox_driver(request):
    ff_driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
    request.cls.driver = ff_driver
    yield 
    ff_driver.close()
    

@pytest.mark.usefixtures("init_chrome_driver")
class Base_Chrome_Test:
    driver: webdriver.Chrome
        
        
class Test_Google_Chrome(Base_Chrome_Test):
    def test_google_title(self):
        self.driver.get("https://google.com")
        assert self.driver.title == "Google" 
        

@pytest.mark.usefixtures("init_firefox_driver")
class Base_Firefox_Test:
    driver: webdriver.Firefox
    
    
class Test_Google_Firefox(Base_Firefox_Test):
    
    def test_google_title(self):
        self.driver.get("https://google.com")
        assert self.driver.title == "Google"

    