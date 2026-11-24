#система сус
import sys

from modules.app import app  # QApplication створюється першим
from modules.window import MainWindow

main_window = MainWindow()  # створюємо вікно з класу
main_window.show()
sys.exit(app.exec())