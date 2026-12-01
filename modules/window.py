
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QFrame,
    QMainWindow,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
)

from .app import app
from .main import add_city_cards, select_card

SIDEBAR_WIDTH = 245

CONTENT_COLOR = "#33ff00"
BLOCK_COLOR = "#212529"

# Список міст
CITIES = [
    "Dnipro",
    "Kyiv",
]

ICON_MOON = "☾"
ICON_SUN = "☀"


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Назва вікна
        self.setWindowTitle("Weather app")

        # Розміри вікна
        self.WIDTH_WINDOW = 1200
        self.HEIGHT_WINDOW = 800

        # Отримує розміри екрана
        primary_screen = app.primaryScreen()
        screen_size = primary_screen.size()

        width_screen = screen_size.width()
        height_screen = screen_size.height()

        # Розміщує вікно по центру екрана
        self.setGeometry(
            (width_screen // 2) - (self.WIDTH_WINDOW // 2),
            (height_screen // 2) - (self.HEIGHT_WINDOW // 2),
            self.WIDTH_WINDOW,
            self.HEIGHT_WINDOW,
        )

        # Забороняє змінювати розмір вікна
        self.setFixedSize(self.WIDTH_WINDOW, self.HEIGHT_WINDOW)

        # Початкова тема
        self.is_dark_theme = True

        # Список карток міст
        self.cards = []

        # Створює елементи інтерфейсу
        self.create_theme_button()
        self.create_cities_scroll()
        self.create_content()

    def create_theme_button(self):
        # Створює кнопку зміни теми
        self.theme_button = QPushButton(ICON_MOON, parent=self)
        self.theme_button.setGeometry(SIDEBAR_WIDTH - 55, 8, 45, 25)

        # Підключає натискання кнопки
        self.theme_button.clicked.connect(self.change_theme_icon)

    def change_theme_icon(self):
        # Змінює поточну тему
        self.is_dark_theme = not self.is_dark_theme

        # Змінює значок кнопки
        if self.is_dark_theme:
            self.theme_button.setText(ICON_MOON)
        else:
            self.theme_button.setText(ICON_SUN)

    def create_cities_scroll(self):
        # Створює область прокручування
        self.scroll_area = QScrollArea(parent=self)
        self.scroll_area.setGeometry(
            0, 40, SIDEBAR_WIDTH, self.HEIGHT_WINDOW - 40
        )
        self.scroll_area.setWidgetResizable(True)

        # Вимикає горизонтальну прокрутку
        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        self.scroll_area.setStyleSheet("background-color: grey;")

        # Створює контейнер для карток
        self.scroll_content = QFrame()
        scroll_layout = QVBoxLayout(self.scroll_content)

        # Додає картки міст за допомогою файлу weather.py
        add_city_cards(scroll_layout, self.cards, CITIES)

        # Додає вільний простір після карток
        scroll_layout.addStretch()

        # Встановлює контейнер у область прокручування
        self.scroll_area.setWidget(self.scroll_content)

        # Вибирає першу картку
        if self.cards:
            self.select_card(self.cards[0])

    def select_card(self, selected_card):
        # Викликає функцію вибору картки
        select_card(self.cards, selected_card)

    def create_content(self):
        # Розраховує розташування основної області
        content_x = SIDEBAR_WIDTH + 10
        content_width = self.WIDTH_WINDOW - content_x - 10

        # Створює основну область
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

        # Створює поле пошуку
        self.search_frame = QFrame(parent=self)
        self.search_frame.setGeometry(
            content_x, 18, content_width, 27
        )
        self.search_frame.setStyleSheet(
            f"background-color: {BLOCK_COLOR};"
        )

        # Створює перший блок
        self.block_frame = QFrame(parent=self)
        self.block_frame.setGeometry(
            content_x, 63, content_width, 300
        )
        self.block_frame.setStyleSheet(
            f"background-color: {BLOCK_COLOR};"
        )

        # Розраховує розташування другого блоку
        block2_y = 63 + 300 + 18

        # Створює другий блок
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
