import json
import os

import requests
from dotenv import load_dotenv

load_dotenv()

PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "static", "data.json")
)


class WeatherApi:
    def request_current_weather(self, city_name):
        response = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={
                "q": city_name,
                "appid": os.getenv("API_KEY"),
                "units": "metric",
                "lang": "ua",
            },
            timeout=10,
        )
        response.raise_for_status()

        with open(PATH, "w", encoding="utf-8") as file:
            json.dump(response.json(), file, indent=4, ensure_ascii=False)


def read_data():
    with open(PATH, "r", encoding="utf-8") as file:
        return json.load(file)