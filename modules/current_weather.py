import os

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout

ICONS_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "images", "pac1")
)

CITY_NAMES = {"Dnipro": "Дніпро", "Kyiv": "Київ"}

WEATHER_ICONS = {
    "01d": "01d.png",
    "01n": "01n.png",
    "02d": "02d.png",
    "02n": "02n.png",
    "03d": "03d.png",
    "03n": "03n.png",
    "04d": "07Cloudy.png",
    "04n": "07Cloudy.png",
    "09d": "08Cloudy with rain.png",
    "09n": "08Cloudy with rain.png",
    "10d": "04d.png",
    "10n": "04n.png",
    "11d": "09Thunderstorm.png",
    "11n": "09Thunderstorm.png",
    "13d": "05d.png",
    "13n": "05n.png",
    "50d": "50n-1.png",
    "50n": "50n-1.png",
}

THUNDER_WITH_RAIN = "10Cloudy with rain and thunderstorm.png"
DEFAULT_ICON = "07Cloudy.png"


class CurrentWeatherWidget(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("current_block")
        self.setStyleSheet("""
            #current_block {
                background-color: rgba(0, 0, 0, 0.20);
                border-radius: 10px;
            }
            QLabel {
                color: white;
                background-color: transparent;
                border: none;
            }
        """)

        self.vertical_layout = QVBoxLayout(self)
        self.vertical_layout.setContentsMargins(18, 12, 18, 12)
        self.vertical_layout.setSpacing(5)

        self.title_label = QLabel("Поточна позиція")
        self.title_label.setStyleSheet("font-size: 18px;")
        self.vertical_layout.addWidget(self.title_label)

        self.city_label = QLabel()
        self.city_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.city_label.setStyleSheet("font-size: 30px;")
        self.vertical_layout.addWidget(self.city_label)

        self.weather_layout = QHBoxLayout()
        self.weather_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.icon_label = QLabel()
        self.temp_label = QLabel("--°")
        self.temp_label.setStyleSheet("font-size: 52px;")

        self.weather_layout.addWidget(self.icon_label)
        self.weather_layout.addWidget(self.temp_label)
        self.vertical_layout.addLayout(self.weather_layout)

        self.desc_label = QLabel()
        self.desc_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.desc_label.setStyleSheet("font-size: 20px;")
        self.vertical_layout.addWidget(self.desc_label)

        self.range_label = QLabel()
        self.range_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.vertical_layout.addWidget(self.range_label)

    def get_icon_name(self, weather):
        if weather["id"] in (200, 201, 202, 230, 231, 232):
            return THUNDER_WITH_RAIN

        return WEATHER_ICONS.get(weather["icon"], DEFAULT_ICON)

    def update_data(self, data):
        weather = data["weather"][0]
        city = data["name"]

        self.city_label.setText(CITY_NAMES.get(city, city))
        self.temp_label.setText(f"{round(data['main']['temp'])}°")
        self.desc_label.setText(weather["description"].capitalize())
        self.range_label.setText(
            f"Макс.: {round(data['main']['temp_max'])}°, "
            f"мін.: {round(data['main']['temp_min'])}°"
        )

        pixmap = QPixmap(os.path.join(ICONS_DIR, self.get_icon_name(weather)))

        if not pixmap.isNull():
            self.icon_label.setPixmap(pixmap.scaled(
                110, 110,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            ))

    def show_error(self, city):
        self.city_label.setText(CITY_NAMES.get(city, city))
        self.temp_label.setText("--°")
        self.desc_label.setText("Немає даних")
        self.range_label.setText("")
        self.icon_label.clear()