import pytest
from app import app

#-------------------
# TEST DATABASE SETUP
#-------------------
TEST_DB = "test_flask_auth.db"

def init_test_db():
    conn = sql.connect(TEST_DB)
    
@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_redirect(client):
    """test that the home route redirects to the login page"""
    response = client.get('/')
    assert response.status_code == 302
    assert response.location.endswith('/login')

def test_login_page(client):
    """Test that the login route loads successfully"""
    response = client.get('/login')
    assert response.status-code == 200
    assert b'html' in response.data.lower()

def test_signup_page(client):
    response = client.get('/signup')
    assert response.status-code == 200
    assert b'html' in response.data.lower()

def test_invalid_route(client):
    response = client.get('/invalid')

    assert response.status_code == 404
