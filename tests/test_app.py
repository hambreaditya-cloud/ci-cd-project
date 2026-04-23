"""
Unit tests for the Flask application
"""
import pytest
from app import app


@pytest.fixture
def client():
    """Create a test client for the Flask app"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestApp:
    """Test cases for the Flask application"""
    
    def test_home_route_exists(self, client):
        """Test that the home route returns a 200 status code"""
        response = client.get('/')
        assert response.status_code == 200
    
    def test_home_route_content(self, client):
        """Test that the home route returns the expected content"""
        response = client.get('/')
        assert response.data.decode() == "CI/CD Working Successfully"
    
    def test_home_route_content_type(self, client):
        """Test that the home route returns text/html content"""
        response = client.get('/')
        assert response.content_type == 'text/html; charset=utf-8'
    
    def test_invalid_route(self, client):
        """Test that invalid routes return 404"""
        response = client.get('/invalid')
        assert response.status_code == 404
    
    def test_app_instance_exists(self):
        """Test that the Flask app instance is created"""
        assert app is not None
    
    def test_app_is_in_testing_mode(self):
        """Test that app can be set to testing mode"""
        app.config['TESTING'] = True
        assert app.config['TESTING'] is True


class TestAppMethods:
    """Test individual application methods"""
    
    def test_home_function_callable(self):
        """Test that the home function is callable"""
        from app import home
        assert callable(home)
