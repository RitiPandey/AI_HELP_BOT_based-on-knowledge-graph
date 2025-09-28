import requests, os

def get_weather(city="Mumbai"):
    api = os.getenv("WEATHER_API_KEY")
    if not api:
        return "28°C, partly cloudy"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api}&units=metric"
    r = requests.get(url).json()
    temp = r["main"]["temp"]; desc = r["weather"][0]["description"]
    return f"{temp}°C, {desc}"
