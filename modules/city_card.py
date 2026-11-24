from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QFrame, QGridLayout, QLabel


class CityCard(QFrame):
    """Картка міста: назва, час, опис, температура, макс/мін."""

    def __init__(self, city, time, description, temp, t_max, t_min):
        super().__init__()
        self.setFixedHeight(100)

        city_label = QLabel(city)
        city_label.setStyleSheet("font-size: 18px; font-weight: bold;")
        time_label = QLabel(time)
        desc_label = QLabel(description)
        temp_label = QLabel(f"{temp}°")
        temp_label.setStyleSheet("font-size: 32px;")
        temp_label.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        minmax_label = QLabel(f"Макс:{t_max}°, мін:{t_min}°")
        minmax_label.setAlignment(Qt.AlignmentFlag.AlignRight)

        grid = QGridLayout(self)
        grid.addWidget(city_label, 0, 0)
        grid.addWidget(temp_label, 0, 1, 2, 1)
        grid.addWidget(time_label, 1, 0)
        grid.addWidget(desc_label, 2, 0)
        grid.addWidget(minmax_label, 2, 1)