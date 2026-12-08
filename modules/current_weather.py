
import os

from PyQt6.QtWidgets import QFrame, QLabel, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap


class CurrentWeatherWidget(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setStyleSheet("""
            QFrame {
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

        self.title_label = QLabel("Поточна погода")
        self.vertical_layout.addWidget(self.title_label)

        self.city_label = QLabel("Dnipro")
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

    def get_icon_path(self, icon_name):
        return os.path.abspath(
            os.path.join(
                os.path.dirname(__file__),
                "..",
                "images",
                "images",
                icon_name
            )
        )

    def update_data(self, data):
        self.temp = data["main"]["temp"]
        self.description = data["weather"][0]["description"]
        self.city = data["name"]

        self.city_label.setText(self.city)
        self.temp_label.setText(f"{round(self.temp)}°")
        self.desc_label.setText(self.description.capitalize())

        self.range_label.setText(
            f"Макс.: {round(data['main']['temp_max'])}°, "
            f"мін.: {round(data['main']['temp_min'])}°"
        )

        weather_icons = {
    "Clear": "Frame 51.png"
        }

        weather_type = data["weather"][0]["main"]
        icon_name = weather_icons.get(weather_type, "default.png")

        icon_path = self.get_icon_path(icon_name)

        if os.path.exists(icon_path):
            self.icon_label.setPixmap(QPixmap(icon_path))
