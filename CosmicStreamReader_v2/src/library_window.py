from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow,QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QLineEdit,QListWidget,QListWidgetItem,QMessageBox,QInputDialog
from .library import Library

class LibraryWindow(QMainWindow):
    def __init__(self,controller):
        super().__init__()
        self.controller=controller
        self.setWindowTitle("CosmicStream Reader · Biblioteca")
        self.resize(1200,760)
        self.library=Library(Path(__file__).resolve().parent.parent/"data"/"library")
        root=QWidget(); self.setCentralWidget(root)
        lay=QVBoxLayout(root); lay.setContentsMargins(28,24,28,24)
        head=QHBoxLayout()
        title=QLabel("Mi biblioteca"); title.setObjectName("section"); head.addWidget(title); head.addStretch()
        self.search=QLineEdit(); self.search.setPlaceholderText("🔎 Buscar título..."); self.search.textChanged.connect(self.refresh); self.search.setFixedWidth(300); head.addWidget(self.search)
        admin=QPushButton("🔐 Administración"); admin.clicked.connect(self.ask_admin); head.addWidget(admin)
        logout=QPushButton("Cerrar sesión"); logout.clicked.connect(self.logout); head.addWidget(logout)
        lay.addLayout(head)
        self.info=QLabel("Tus archivos aparecerán aquí."); self.info.setObjectName("muted"); lay.addWidget(self.info)
        self.list=QListWidget(); self.list.itemDoubleClicked.connect(self.open_item); lay.addWidget(self.list)
        self.refresh()

    def refresh(self):
        q=self.search.text().lower(); self.list.clear()
        for p in self.library.files():
            if q and q not in p.name.lower(): continue
            item=QListWidgetItem(f"📕  {p.stem}\\n    {p.suffix.upper()[1:]}  ·  Doble clic para leer")
            item.setData(Qt.ItemDataRole.UserRole,str(p)); self.list.addItem(item)
        self.info.setText(f"{self.list.count()} archivo(s) disponible(s)")

    def open_item(self,item):
        self.controller.open_reader(item.data(Qt.ItemDataRole.UserRole))

    def ask_admin(self):
        password,ok=QInputDialog.getText(self,"Zona de administración","Contraseña de administrador:",QLineEdit.EchoMode.Password)
        if ok:
            from .auth import check_admin
            if check_admin(password): self.controller.show_admin()
            else: QMessageBox.warning(self,"Acceso denegado","Contraseña de administrador incorrecta.")

    def logout(self):
        self.close(); self.controller.show_login()
