import requests
import json

API_KEY = 'c8a264c8e0a6dd8eff88a52ba6611d26'

def get_weather_data(city, units='metric'):
    url = f"https://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': API_KEY,
        'units': units
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            return None
        else:
            print(f"API Error: {response.status_code}")
            return None
            
    except requests.RequestException as e:
        print(f"Connection error: {e}")
        return None

def display_weather(data, units):
    if not data:
        print("City not found")
        return
    
    temp_symbol = '°C' if units == 'metric' else '°F'
    wind_unit = 'm/s' if units == 'metric' else 'mph'
    
    print(f"\nWeather in {data['name']}, {data['sys']['country']}")
    print(f"Temperature: {round(data['main']['temp'])}{temp_symbol}")
    print(f"Humidity: {data['main']['humidity']}%")
    print(f"Wind Speed: {data['wind']['speed']} {wind_unit}")
    print(f"Description: {data['weather'][0]['description'].title()}")

def main():
    while True:
        print("\n" + "="*40)
        print("Weather App")
        print("="*40)
        
        city = input("Enter city name: ").strip()
        
        if not city:
            print("Please enter a city name")
            continue
        
        print("\nSelect units:")
        print("1. Celsius (metric)")
        print("2. Fahrenheit (imperial)")
        
        choice = input("Choose (1 or 2): ").strip()
        units = 'imperial' if choice == '2' else 'metric'
        
        print("Loading...")
        
        weather_data = get_weather_data(city, units)
        display_weather(weather_data, units)
        
        again = input("\nCheck another city? (y/n): ").strip().lower()
        if again not in ['y', 'yes']:
            break
    
    print("Goodbye!")

if __name__ == "__main__":
    main()