# to run: python -m pytest -q '.\sample_fixtures.py' -s
# 
import pytest

@pytest.fixture
def initial():
    print("Lauch Browser")
    print("Login")
    
    yield

    print("Logout")
    print("Close Browser")
    
def test_addProdcct(initial):
    print("Add item to cart")
    
def test_removeProdcct():
    print("Remove item from cart")
    
def test_windowShpop(initial):
    print("Just scroll")
    
'''Output 
Lauch Browser
Login
Add item to cart
.Logout
Close Browser
Remove item from cart
.Just scroll
.
3 passed in 0.01s'''