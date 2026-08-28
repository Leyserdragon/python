from PySide6.QtWidgets import QMainWindow
from .styles import STYLE
from .login_window import LoginWindow
from .library_window import LibraryWindow
from .admin_window import AdminWindow
from .reader_window import ReaderWindow

class AppController:
    def __init__(self, app):
        self.app=app
        self.app.setStyleSheet(STYLE)
        self.library_window=None

    def show_login(self):
        self.login=LoginWindow(self)
        self.login.show()

    def login_success(self):
        self.login.close()
        self.show_library()

    def show_library(self):
        self.library_window=LibraryWindow(self)
        self.library_window.show()

    def show_admin(self):
        self.admin=AdminWindow(self, self.library_window)
        self.admin.show()

    def open_reader(self,path):
        self.reader=ReaderWindow(path)
        self.reader.show()
