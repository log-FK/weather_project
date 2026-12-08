
import os

from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import (
    QFrame,
    QMainWindow,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QLineEdit
)

from .api import WeatherApi, read_data
from .app import app
from .current_weather import CurrentWeatherWidget
from .main import add_city_cards, select_card
from .today_weather import TodayWidget


SIDEBAR_WIDTH = 245
CONTENT_COLOR = "#E5D34F"
BLOCK_COLOR = "#B8A83F"

CITIES = ["Dnipro", "Kyiv"]


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Weather app")

        self.WIDTH_WINDOW = 1200
        self.HEIGHT_WINDOW = 800

        screen_size = app.primaryScreen().size()

        self.setGeometry(
            (screen_size.width() - self.WIDTH_WINDOW) // 2,
            (screen_size.height() - self.HEIGHT_WINDOW) // 2,
            self.WIDTH_WINDOW,
            self.HEIGHT_WINDOW
        )

        self.setFixedSize(self.WIDTH_WINDOW, self.HEIGHT_WINDOW)

        self.is_dark_theme = True
        self.cards = []
        self.selected_card = None

        self.api = WeatherApi()

        self.create_theme_button()
        self.create_cities_scroll()
        self.create_content()

        if self.cards:
            self.select_card(self.cards[0])

        # Оновлення погоди кожні 3 хвилини
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_weather)
        self.timer.start(180000)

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

    def create_theme_button(self):
        self.theme_button = QPushButton("Налаштування", parent=self)

        self.theme_button.setGeometry(
            SIDEBAR_WIDTH - 145,
            8,
            135,
            30
        )

        self.theme_button.clicked.connect(self.change_theme)

    def change_theme(self):
        self.is_dark_theme = not self.is_dark_theme

        self.theme_button.setText(
            "Темна" if self.is_dark_theme else "Світла"
        )

    def create_cities_scroll(self):
        self.scroll_area = QScrollArea(parent=self)

        self.scroll_area.setGeometry(
            0,
            40,
            SIDEBAR_WIDTH,
            self.HEIGHT_WINDOW - 40
        )

        self.scroll_area.setWidgetResizable(True)

        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        self.scroll_area.setStyleSheet(
            "background-color: grey;"
        )

        self.scroll_content = QFrame()

        scroll_layout = QVBoxLayout(self.scroll_content)

        add_city_cards(
            scroll_layout,
            self.cards,
            CITIES,
            self.select_card
        )

        scroll_layout.addStretch()

        self.scroll_area.setWidget(self.scroll_content)

    def select_card(self, selected_card):
        self.selected_card = selected_card

        select_card(self.cards, selected_card)

        try:
            self.api.request_current_weather(selected_card.city)
            self.show_data()

        except Exception as error:
            print(f"Помилка: {error}")

    def update_weather(self):
        if self.selected_card is not None:
            try:
                self.api.request_current_weather(
                    self.selected_card.city
                )

                self.show_data()

            except Exception as error:
                print(f"Помилка оновлення погоди: {error}")

    def show_data(self):
        data = read_data()

        self.current_widget.update_data(data)
        self.today_widget.set_offset(data["timezone"])

    def create_content(self):
        content_x = SIDEBAR_WIDTH + 10

        content_width = (
            self.WIDTH_WINDOW - content_x - 10
        )

        self.content_frame = QFrame(parent=self)

        self.content_frame.setGeometry(
            SIDEBAR_WIDTH,
            0,
            self.WIDTH_WINDOW - SIDEBAR_WIDTH,
            self.HEIGHT_WINDOW
        )

        self.content_frame.setStyleSheet(
            f"background-color: {CONTENT_COLOR};"
        )

        self.search_frame = QFrame(parent=self)

        self.search_frame.setGeometry(
            content_x,
            18,
            content_width,
            27
        )

        self.search_frame.setStyleSheet(
            f"background-color: {BLOCK_COLOR};"
        )

        self.search_input = QLineEdit(self.search_frame)

        self.search_input.setGeometry(
            0,
            0,
            content_width,
            27
        )

        self.search_input.setPlaceholderText("Пошук")

        self.search_input.setStyleSheet("""
            QLineEdit {
                background-color: #B8A83F;
                color: white;
                border: none;
                border-radius: 6px;
                padding-left: 10px;
                font-size: 14px;
            }
        """)

        half = (content_width - 18) // 2

        self.current_widget = CurrentWeatherWidget(parent=self)

        self.current_widget.setGeometry(
            content_x,
            63,
            half,
            300
        )

        self.today_widget = TodayWidget(parent=self)

        self.today_widget.setGeometry(
            content_x + half + 18,
            63,
            half,
            300
        )

        block2_y = 63 + 300 + 18

        self.block_frame2 = QFrame(parent=self)

        self.block_frame2.setGeometry(
            content_x,
            block2_y,
            content_width,
            self.HEIGHT_WINDOW - block2_y - 19
        )

        self.block_frame2.setStyleSheet(
            f"background-color: {BLOCK_COLOR};"
        )
