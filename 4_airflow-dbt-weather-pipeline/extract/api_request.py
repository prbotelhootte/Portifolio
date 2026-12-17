import requests
import os
import pprint
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('API_KEY')
params = {'query': 'Brazil',
         'units': 'm'}
api_url = f'http://api.weatherstack.com/current?access_key={api_key}'

def fetch_data():
    print('Fetching weather data from WeatherStack API...')
    try:
        response = requests.get(api_url, params=params)
        if not api_key:
            raise ValueError("Missing API_KEY environment variable")
        if response.status_code == 200:
            data = response.json()
            print('Data fetched successfully.')
            return data
        else:
            print('Error fetching data from WeatherStack API.')
            print(f'Error: {response.status_code}')
            return None
    except requests.exceptions.RequestException as e:
        print(f'Error {e}')
        raise

# def mock_fetch_data():
    return {'current': {'air_quality': {'co': '179.45',
                             'gb-defra-index': '1',
                             'no2': '2.22',
                             'o3': '82',
                             'pm10': '5.365',
                             'pm2_5': '4.255',
                             'so2': '1.11',
                             'us-epa-index': '1'},
             'astro': {'moon_illumination': 37,
                       'moon_phase': 'Waning Crescent',
                       'moonrise': '01:28 AM',
                       'moonset': '01:27 PM',
                       'sunrise': '06:37 AM',
                       'sunset': '05:49 PM'},
             'cloudcover': 9,
             'feelslike': 24,
             'humidity': 35,
             'is_day': 'yes',
             'observation_time': '01:39 PM',
             'precip': 0,
             'pressure': 1021,
             'temperature': 23,
             'uv_index': 5,
             'visibility': 10,
             'weather_code': 113,
             'weather_descriptions': ['Sunny'],
             'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0001_sunny.png'],
             'wind_degree': 72,
             'wind_dir': 'ENE',
             'wind_speed': 13},
 'location': {'country': 'Brazil',
              'lat': '-15.783',
              'localtime': '2025-06-20 10:39',
              'localtime_epoch': 1750415940,
              'lon': '-47.917',
              'name': 'Brasilia',
              'region': 'Distrito Federal',
              'timezone_id': 'America/Sao_Paulo',
              'utc_offset': '-3.0'},
 'request': {'language': 'en',
             'query': 'Brasilia, Brazil',
             'type': 'City',
             'unit': 'm'}}