from PySide6.QtWidgets import QMainWindow,QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QListWidget,QListWidgetItem,QFileDialog,QMessageBox
from .library import Library
from pathlib import Path

class AdminWindow(QMainWindow):
    def __init__(self,controller,library_window):
        super().__init__()
        self.controller=controller; self.library_window=library_window
        self.setWindowTitle("CosmicStream Reader · Administración")
        self.resize(850,600)
        self.library=library_window.library
        root=QWidget(); self.setCentralWidget(root)
        lay=QVBoxLayout(root); lay.setContentsMargins(30,25,30,25)
        title=QLabel("Panel de administración"); title.setObjectName("section"); lay.addWidget(title)
        sub=QLabel("Desde aquí puedes subir y eliminar archivos de la biblioteca."); sub.setObjectName("muted"); lay.addWidget(sub)
        bar=QHBoxLayout()
        up=QPushButton("⬆ Subir archivos"); up.setObjectName("primary"); up.clicked.connect(self.upload); bar.addWidget(up)
        delete=QPushButton("🗑 Eliminar seleccionado"); delete.setObjectName("danger"); delete.clicked.connect(self.delete); bar.addWidget(delete)
        bar.addStretch(); lay.addLayout(bar)
        self.list=QListWidget(); lay.addWidget(self.list)
        self.refresh()

    def refresh(self):
        self.list.clear()
        for p in self.library.files():
            i=QListWidgetItem(p.name); i.setData(256,str(p)); self.list.addItem(i)

    def upload(self):
        paths,_=QFileDialog.getOpenFileNames(self,"Subir cómics","","PDF (*.pdf);;CBZ/ZIP (*.cbz *.zip);;CBR/RAR (*.cbr *.rar);;Imágenes (*.jpg *.jpeg *.png *.webp *.bmp *.gif);;Todos (*)")
        if not paths:return
        try:
            for p in paths:self.library.add_file(p)
            self.refresh(); self.library_window.refresh()
            QMessageBox.information(self,"Listo",f"Se subieron {len(paths)} archivo(s).")
        except Exception as e: QMessageBox.critical(self,"Error",str(e))

    def delete(self):
        item=self.list.currentItem()
        if not item:return
        p=item.data(256)
        if QMessageBox.question(self,"Confirmar","¿Eliminar este archivo?")==QMessageBox.StandardButton.Yes:
            self.library.delete_file(p); self.refresh(); self.library_window.refresh()
