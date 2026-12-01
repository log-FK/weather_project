
import os
import requests

from dotenv import load_dotenv
from .city_card import CityCard

# Завантажує змінні з файлу .env
load_dotenv()


def add_city_cards(scroll_layout, cards, cities):
    # Отримує API-ключ
    API_KEY = os.getenv("API_KEY")

    if not API_KEY:
        print("Помилка: API-ключ не знайдено")
        return

    # Перебирає всі міста зі списку
    for city in cities:
        try:
            # Надсилає запит до OpenWeatherMap
            response = requests.get(
                f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=ua",
                timeout=10
            )

            # Перевіряє успішність запиту
            response.raise_for_status()

            # Отримує дані у форматі JSON
            data = response.json()

            # Отримує інформацію про погоду
            offset = data["timezone"]
            description = data["weather"][0]["description"]
            temp = data["main"]["temp"]
            min_temp = data["main"]["temp_min"]
            max_temp = data["main"]["temp_max"]

            # Створює картку міста з отриманими даними
            card = CityCard(
                city,
                offset,
                description,
                temp,
                max_temp,
                min_temp
            )

            # Підключає сигнал натискання до вибору картки
            card.clicked.connect(
                lambda selected_card, all_cards=cards:
                select_card(all_cards, selected_card)
            )

            # Додає картку до області прокручування
            scroll_layout.addWidget(card)
            cards.append(card)

        except requests.RequestException as error:
            # Виводить помилку, якщо запит не вдався
            print(f"Помилка отримання погоди для {city}: {error}")

        except (KeyError, IndexError):
            # Виводить помилку, якщо дані мають неправильний формат
            print(f"Помилка обробки даних для міста {city}")


def select_card(cards, selected_card):
    # Змінює стан усіх карток залежно від вибору
    for card in cards:
        card.set_selected(card is selected_card)
