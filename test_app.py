import pytest
from app import app
import json
from unittest.mock import patch

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_route(client):
    """Test the health check endpoint."""
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}

@patch('app.get_gemini_response')
def test_recommend_route(mock_gemini, client):
    """Test the recommendation endpoint with mocked Gemini response."""
    mock_gemini.return_value = json.dumps([
        {"name": "Lipstick A", "shade": "Red", "reason": "Goes well with skin tone"},
        {"name": "Lipstick B", "shade": "Pink", "reason": "Alternative choice"},
        {"name": "Lipstick C", "shade": "Nude", "reason": "Subtle option"}
    ])
    
    response = client.post('/api/recommend', json={
        "product_code": "Lipstick X",
        "liked": True,
        "skin_tone": "warm",
        "associate_notes": "None"
    })
    
    assert response.status_code == 200
    data = response.get_json()
    assert "recommendations" in data
    assert len(data["recommendations"]) == 3

def test_missing_payload(client):
    """Test error handling for missing image data in skin-tone route."""
    response = client.post('/api/skin-tone', json={})
    assert response.status_code == 400
    assert "error" in response.get_json()
