import requests
from config import BASE_URL, API_KEY


def get_location_by_ip():
    try:
        response = requests.get('http://ip-api.com/json').json()

        if response.get('status') == 'success':
            return response.get("city")
        else:
            return "The city couldn't be recognized"

    except Exception as e:
        return f"An error occurred: {e}"


def get_weather(city):
    try:
        weather_response = requests.get(
            f"{BASE_URL}?appid={API_KEY}&q={city}&units=metric"
        )

        if weather_response.status_code == 200:
            data = weather_response.json()

            return {
                "temperature": f'{data["main"]["temp"]}°C',
                "perceived temperature": f"{data['main']['feels_like']}°C",
                "pressure": f"{data['main']['pressure']} hPa",
                "country": data["sys"]["country"],
                "sky": data["weather"][0]["description"],
                "icon": data["weather"][0]["icon"]
            }

        elif weather_response.status_code == 404:
            return {"error": "City not found"}

        elif weather_response.status_code == 401:
            return {"error": "Wrong API key"}

        else:
            return {"error": f"Unexpected error: {weather_response.status_code}"}

    except Exception as e:
        return {"error": f"An error occurred: {e}"}