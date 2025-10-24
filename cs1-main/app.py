from flask import Flask, render_template, request

app = Flask(__name__)

# Home route for weather search page
@app.route('/')
def index():
    return render_template('index.html')

# Route for fetching current weather data (dummy values)
@app.route('/current_weather', methods=['POST'])
def current_weather():
    city = request.form['city']

    if not city:
        return render_template('index.html', error="Please enter a city name.")

    # Dummy data instead of API response
    weather = {
        'city': city,
        'temp': 25,
        'humidity': 60,
        'description': "clear sky",
        'icon': "01d"
    }

    return render_template('index.html', weather=weather)

# Route for the 5-day forecast page (dummy values)
@app.route('/forecast', methods=['GET'])
def forecast():
    city = request.args.get('city')

    if not city:
        return render_template('forecast.html', error="Please enter a city name for the forecast.")

    # Dummy forecast data
    forecast_data = [
        {'date': '2025-09-20 12:00:00', 'min_temp': 20, 'max_temp': 28, 'description': 'sunny', 'icon': '01d'},
        {'date': '2025-09-21 12:00:00', 'min_temp': 19, 'max_temp': 27, 'description': 'partly cloudy', 'icon': '02d'},
        {'date': '2025-09-22 12:00:00', 'min_temp': 18, 'max_temp': 26, 'description': 'light rain', 'icon': '10d'},
        {'date': '2025-09-23 12:00:00', 'min_temp': 21, 'max_temp': 29, 'description': 'clear sky', 'icon': '01d'},
        {'date': '2025-09-24 12:00:00', 'min_temp': 22, 'max_temp': 30, 'description': 'thunderstorm', 'icon': '11d'},
    ]

    return render_template('forecast.html', forecast_data=forecast_data, city=city)

if __name__ == '__main__':
    app.run(debug=True)
