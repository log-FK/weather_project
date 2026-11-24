from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QFrame,
    QMainWindow,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
)

from .app import app  # QApplication має бути створений до вікна
from .city_card import CityCard

SIDEBAR_WIDTH = 245

SIDEBAR_COLOR = "#000000"
CONTENT_COLOR = "#33ff00"
BLOCK_COLOR = "#212529"

CITIES = [
    # місто, час, опис, температура, макс, мін
    ("Дніпро", "15:24", "Переважно хмарно", 11, 11, 0),
    ("Київ", "15:24", "Сонячно", 14, 15, 0),
    ("Братіслава", "14:24", "Подекуди хмарно", 9, 10, 1),
    ("Варшава", "14:24", "хмарно", 15, 18, 7),
    ("Рим", "14:24", "Сонячно", 24, 25, 16),
    ]



ICON_MOON = "☾"
ICON_SUN = "☀"
is_dark_theme = True








def change_theme_item(self):
    global is_dark_theme 

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Weather app")

        self.WIDTH_WINDOW = 1024
        self.HEIGHT_WINDOW = 800

        primary_screen = app.primaryScreen()
        screen_size = primary_screen.size()
        width_screen = screen_size.width()
        height_screen = screen_size.height()


        self.setGeometry(
            (width_screen // 2) - (self.WIDTH_WINDOW // 2),
            (height_screen // 2) - (self.HEIGHT_WINDOW // 2),
            self.WIDTH_WINDOW,
            self.HEIGHT_WINDOW,
        )
        self.setFixedSize(self.WIDTH_WINDOW, self.HEIGHT_WINDOW)

        self.is_dark_theme = True

        self.create_theme_button()
        self.create_cities_scroll()
        self.create_content()

    def create_theme_button(self):
        self.theme_button = QPushButton(ICON_MOON, parent=self)
        self.theme_button.setGeometry(SIDEBAR_WIDTH - 55, 8, 45, 25)
        self.theme_button.clicked.connect(self.change_theme_icon)
        
        
    def change_theme_icon(self):
        self.is_dark_theme = not self.is_dark_theme
        if self.is_dark_theme:
            self.theme_button.setText(ICON_MOON)
        else:
            self.theme_button.setText(ICON_SUN)
 
    def create_cities_scroll(self):
        self.scroll_area = QScrollArea(parent=self)
        self.scroll_area.setGeometry(0, 40, SIDEBAR_WIDTH, self.HEIGHT_WINDOW - 40)
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll_area.setStyleSheet("background-color: grey;")

        self.scroll_content = QFrame()
        scroll_layout = QVBoxLayout(self.scroll_content)
        for city in CITIES:
            scroll_layout.addWidget(CityCard(*city))
        scroll_layout.addStretch()
        self.scroll_area.setWidget(self.scroll_content)
        
    def create_content(self):
        content_x = SIDEBAR_WIDTH + 10
        content_width = self.WIDTH_WINDOW - content_x - 10

        self.content_frame = QFrame(parent=self)
        self.content_frame.setGeometry(
            SIDEBAR_WIDTH, 0, self.WIDTH_WINDOW - SIDEBAR_WIDTH, self.HEIGHT_WINDOW)
        self.content_frame.setStyleSheet(f"background-color: {CONTENT_COLOR};")

        self.search_frame = QFrame(parent=self)
        self.search_frame.setGeometry(content_x, 18, content_width, 27)
        self.search_frame.setStyleSheet(f"background-color: {BLOCK_COLOR};")

        self.block_frame = QFrame(parent=self)
        self.block_frame.setGeometry(content_x, 63, content_width, 300)
        self.block_frame.setStyleSheet(f"background-color: {BLOCK_COLOR};")

        block2_y = 63 + 300 + 18
        self.block_frame2 = QFrame(parent=self)
        self.block_frame2.setGeometry(
            content_x, block2_y, content_width, self.HEIGHT_WINDOW - block2_y - 19)
        self.block_frame2.setStyleSheet(f"background-color: {BLOCK_COLOR};")