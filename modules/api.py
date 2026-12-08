import os
import json
import requests
import dotenv

dotenv.load_dotenv()


class WeatherApi:
    def __init__(self):
        self.api_key = os.getenv("API_KEY")

    def request_current_weather(self, city):
        response = requests.get(
            f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=metric&lang=ua",
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        path = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "static", "data.json")
        )

        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)


def read_data():
    path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "static", "data.json")
    )

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)