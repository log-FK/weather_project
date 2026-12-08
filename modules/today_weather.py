from datetime import datetime, timezone, timedelta

from PyQt6.QtWidgets import (
    QFrame,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
)
from PyQt6.QtCore import Qt

class TodayWidget(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        
        self.setStyleSheet("""
            Qframe {
                background-color: rgba(105, 100, 35, 0.35);
                border-radius : 10px;
                }                     
            QLabel{
                color: white;
                background: transparent;
                border: none;
                
                }
                           """)
        
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(18, 12, 18, 12)
        
        self.title = QLabel("Сьогодні")
        self.title.setStyleSheet("font-size: 18px;")
        
        self.layout.addWidget(self.title)
        
        #Создать QLabel с названием day_label задать розмищение по центру и размер шрифта 25px
        self.day_label = QLabel()
        self.day_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.day_label.setStyleSheet("font-size : 25px;")
        
        self.date_label = QLabel()
        self.date_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.layout.addWidget(self.date_label)
        
        #Создать QLabel с названием time_label задать розмищение по центру и размер шрифта 35px
        
        self.time_label = QLabel()
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.time_label.setStyleSheet("font-size : 35px;")
        
        self.layout.addWidget(self.time_label)

    def set_offset(self, offset):
        city_timezone = timezone(
            timedelta(seconds=offset)
        )
        now = datetime.now(city_timezone)

        weekdays = [
            "Понеділок",
            "Вівторок",
            "Середа",
            "Четвер",
            "П'ятниця",
            "Субота",
            "Неділя",
        ]
        
        self.day_label.setText(
            weekdays[now.weekday()]
        )

        self.date_label.setText(
            now.strftime("%d.%m.%Y")
        )

        self.time_label.setText(
            now.strftime("%H:%M")
        )
