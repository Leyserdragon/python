import sys
from PySide6.QtWidgets import QApplication
from src.app import AppController

def main():
    app = QApplication(sys.argv)
    app.setApplicationName("CosmicStream Reader")
    controller = AppController(app)
    controller.show_login()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
