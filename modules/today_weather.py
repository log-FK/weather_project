from datetime import datetime, timedelta, timezone

from PyQt6.QtCore import QPointF, Qt, QTimer
from PyQt6.QtGui import QColor, QFont, QPainter, QPen
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout, QWidget

WEEKDAYS = [
    "Понеділок",
    "Вівторок",
    "Середа",
    "Четвер",
    "П'ятниця",
    "Субота",
    "Неділя",
]

CLOCK_SIZE = 190


class ClockWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.time_text = ""
        self.setFixedSize(CLOCK_SIZE, CLOCK_SIZE)

    def set_time(self, text):
        self.time_text = text
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        center = QPointF(self.width() / 2, self.height() / 2)
        radius = self.width() / 2 - 2

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(0, 0, 0, 50))
        painter.drawEllipse(center, radius, radius)

        painter.setPen(QPen(QColor(255, 255, 255, 120), 3))
        painter.translate(center)
        for _ in range(12):
            painter.drawLine(0, int(-radius + 10), 0, int(-radius + 28))
            painter.rotate(30)

        painter.resetTransform()
        painter.setPen(QColor("white"))
        painter.setFont(QFont("Arial", 26))
        painter.drawText(
            self.rect(), Qt.AlignmentFlag.AlignCenter, self.time_text
        )


class TodayWidget(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.offset = 0

        self.setObjectName("today_block")
        self.setStyleSheet("""
            #today_block {
                background-color: rgba(105, 100, 35, 0.35);
                border-radius: 10px;
            }
            QLabel {
                color: white;
                background: transparent;
                border: none;
            }
        """)

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(18, 12, 18, 12)

        self.title = QLabel("Сьогодні")
        self.title.setStyleSheet("font-size: 18px;")
        self.main_layout.addWidget(self.title)

        self.day_row = QHBoxLayout()

        self.day_label = QLabel()
        self.day_label.setStyleSheet("font-size: 25px;")

        self.date_label = QLabel()
        self.date_label.setStyleSheet("font-size: 25px;")

        self.day_row.addWidget(self.day_label)
        self.day_row.addStretch()
        self.day_row.addWidget(self.date_label)
        self.main_layout.addLayout(self.day_row)

        self.clock = ClockWidget()
        self.main_layout.addWidget(
            self.clock, alignment=Qt.AlignmentFlag.AlignCenter
        )

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.refresh)
        self.timer.start(1000)

        self.refresh()

    def set_offset(self, offset):
        self.offset = offset
        self.refresh()

    def refresh(self):
        now = datetime.now(timezone(timedelta(seconds=self.offset)))

        self.day_label.setText(WEEKDAYS[now.weekday()])
        self.date_label.setText(now.strftime("%d.%m.%Y"))
        self.clock.set_time(now.strftime("%H:%M"))