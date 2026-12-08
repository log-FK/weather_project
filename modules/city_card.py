from datetime import datetime, timedelta, timezone

from PyQt6.QtCore import Qt, QTimer, pyqtSignal
from PyQt6.QtWidgets import QFrame, QGridLayout, QLabel


ICON_LOCATION = "➤"


class CityCard(QFrame):
    clicked = pyqtSignal(object)

    def __init__(self, city, offset, description, temp, t_max, t_min):
        super().__init__()

        self.city = city
        self.offset = offset
        self.setObjectName("cityCard")
        self.setFixedHeight(110)

        self.city_label = QLabel(city)
        self.time_label = QLabel()
        self.desc_label = QLabel(description)
        self.temp_label = QLabel(f"{round(temp)}°")
        self.minmax_label = QLabel(
            f"Макс.: {round(t_max)}°, мін.: {round(t_min)}°"
        )

        self.temp_label.setAlignment(
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
        )

        self.minmax_label.setAlignment(Qt.AlignmentFlag.AlignLeft)

        grid = QGridLayout(self)
        grid.setContentsMargins(14, 8, 14, 8)
        grid.setVerticalSpacing(2)

        grid.addWidget(self.city_label, 0, 0)
        grid.addWidget(self.temp_label, 0, 1, 2, 1)
        grid.addWidget(self.time_label, 1, 0)
        grid.addWidget(self.desc_label, 2, 0, 1, 2)
        grid.addWidget(self.minmax_label, 3, 0, 1, 2)

        # Стиль картки (однаковий для всіх станів)
        self.setStyleSheet("""
            QFrame#cityCard {
                background-color: rgba(0, 0, 0, 0.2);
                border-radius: 8px;
            }

            QLabel {
                background-color: transparent;
                color: white;
            }
        """)

        # Показує час міста одразу
        self.set_time(self.offset)

        # Оновлює час на картці щосекунди
        self.timer = QTimer(self)
        self.timer.timeout.connect(lambda: self.set_time(self.offset))
        self.timer.start(1000)

        self.set_selected(False)

    def set_time(self, offset):
        # Створюємо часовий пояс міста за його зміщенням від UTC
        city_tz = timezone(timedelta(seconds=offset))

        # Отримуємо поточний місцевий час міста
        self.time_label.setText(
            datetime.now(city_tz).strftime("%H:%M")
        )

    def set_selected(self, selected):
        # Відображаємо значок біля вибраного міста
        if selected:
            self.city_label.setText(f"{ICON_LOCATION} {self.city}")
        else:
            self.city_label.setText(self.city)

    def mousePressEvent(self, event):
        # Відправляємо сигнал про натискання на картку
        self.clicked.emit(self)

        # Викликаємо стандартну обробку натискання
        super().mousePressEvent(event)