from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow,QWidget,QVBoxLayout,QLabel,QLineEdit,QPushButton,QFrame,QHBoxLayout

class LoginWindow(QMainWindow):
    def __init__(self,controller):
        super().__init__()
        self.controller=controller
        self.setWindowTitle("CosmicStream Reader · Iniciar sesión")
        self.setFixedSize(500,600)
        root=QWidget(); self.setCentralWidget(root)
        outer=QVBoxLayout(root); outer.setContentsMargins(60,45,60,45)
        card=QFrame(); card.setObjectName("panel")
        lay=QVBoxLayout(card); lay.setContentsMargins(35,35,35,35); lay.setSpacing(14)
        logo=QLabel("☄ CosmicStream"); logo.setObjectName("logo")
        sub=QLabel("Tu biblioteca personal de cómics, manga y manhua"); sub.setObjectName("subtitle")
        lay.addWidget(logo); lay.addWidget(sub); lay.addSpacing(20)
        lay.addWidget(QLabel("Usuario"))
        self.user=QLineEdit(); self.user.setPlaceholderText("Escribe tu usuario"); lay.addWidget(self.user)
        lay.addWidget(QLabel("Contraseña"))
        self.password=QLineEdit(); self.password.setPlaceholderText("Escribe tu contraseña"); self.password.setEchoMode(QLineEdit.EchoMode.Password)
        self.password.returnPressed.connect(self.login); lay.addWidget(self.password)
        self.error=QLabel(""); self.error.setStyleSheet("color:#ff7081;"); lay.addWidget(self.error)
        btn=QPushButton("INICIAR SESIÓN"); btn.setObjectName("primary"); btn.clicked.connect(self.login); lay.addWidget(btn)
        info=QLabel("Acceso autorizado únicamente para usuarios registrados."); info.setObjectName("subtitle"); info.setAlignment(Qt.AlignmentFlag.AlignCenter); lay.addWidget(info)
        outer.addWidget(card)

    def login(self):
        from .auth import check_user
        if check_user(self.user.text(),self.password.text()):
            self.controller.login_success()
        else:
            self.error.setText("Usuario o contraseña incorrectos.")
            self.password.clear()
