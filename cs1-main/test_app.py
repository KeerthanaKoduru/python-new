import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_index_page(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b"Weather" in response.data or b"Forecast" in response.data

def test_current_weather_valid_city(client):
    response = client.post('/current_weather', data={'city': 'London'})
    assert response.status_code == 200
    assert b"London" in response.data
    assert b"clear sky" in response.data

def test_current_weather_no_city(client):
    response = client.post('/current_weather', data={'city': ''})
    assert response.status_code == 200
    assert b"Please enter a city name." in response.data

def test_forecast_valid_city(client):
    response = client.get('/forecast?city=Paris')
    assert response.status_code == 200
    assert b"Paris" in response.data
    assert b"sunny" in response.data

def test_forecast_no_city(client):
    response = client.get('/forecast')
    assert response.status_code == 200
    assert b"Please enter a city name for the forecast." in response.data