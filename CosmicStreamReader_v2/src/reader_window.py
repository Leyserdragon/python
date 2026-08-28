import io
from pathlib import Path
import fitz
from PIL import Image
from PySide6.QtCore import Qt,QTimer
from PySide6.QtGui import QImage,QPixmap,QKeySequence,QShortcut
from PySide6.QtWidgets import QMainWindow,QWidget,QVBoxLayout,QHBoxLayout,QPushButton,QLabel,QScrollArea,QComboBox,QSlider,QSizePolicy
from .clickable_label import ClickablePageLabel
from .library import BookSource

class ReaderWindow(QMainWindow):
    def __init__(self,path):
        super().__init__(); self.setWindowTitle(f"CosmicStream Reader · {Path(path).name}"); self.resize(1200,800)
        self.source=BookSource(path); self.page_index=0; self.mode="LTR"; self.zoom=1.; self.fit=True; self.full=False
        root=QWidget(); self.setCentralWidget(root); lay=QVBoxLayout(root); lay.setContentsMargins(0,0,0,0)
        bar=QHBoxLayout()
        back=QPushButton("← Biblioteca"); back.clicked.connect(self.close); bar.addWidget(back)
        self.info=QLabel("0 / 0"); self.info.setObjectName("pageInfo"); bar.addWidget(self.info); bar.addStretch()
        combo=QComboBox(); combo.addItem("Normal · LTR","LTR"); combo.addItem("Manga · RTL","RTL"); combo.currentIndexChanged.connect(lambda i:self.set_mode(combo.itemData(i))); bar.addWidget(combo)
        b=QPushButton("Ajustar"); b.clicked.connect(self.fit_page); bar.addWidget(b)
        minus=QPushButton("−"); minus.clicked.connect(lambda:self.change_zoom(-.1)); bar.addWidget(minus)
        plus=QPushButton("+"); plus.clicked.connect(lambda:self.change_zoom(.1)); bar.addWidget(plus)
        fs=QPushButton("⛶"); fs.clicked.connect(self.toggle_fullscreen); bar.addWidget(fs)
        lay.addLayout(bar)
        self.scroll=QScrollArea(); self.scroll.setWidgetResizable(True)
        self.label=ClickablePageLabel(); self.label.setAlignment(Qt.AlignmentFlag.AlignCenter); self.label.setSizePolicy(QSizePolicy.Policy.Expanding,QSizePolicy.Policy.Expanding)
        self.label.leftClicked.connect(self.left); self.label.rightClicked.connect(self.right); self.scroll.setWidget(self.label); lay.addWidget(self.scroll)
        for key,fn in [("Left",self.left),("Right",self.right),("A",self.left),("D",self.right),("F11",self.toggle_fullscreen),("Escape",self.escape),("Ctrl++",lambda:self.change_zoom(.1)),("Ctrl+-",lambda:self.change_zoom(-.1)),("Ctrl+0",self.fit_page)]:
            s=QShortcut(QKeySequence(key),self); s.activated.connect(fn)
        self.render()

    def set_mode(self,m): self.mode=m
    def left(self): self.next() if self.mode=="RTL" else self.prev()
    def right(self): self.prev() if self.mode=="RTL" else self.next()
    def next(self):
        if self.page_index<self.source.count()-1:self.page_index+=1;self.render()
    def prev(self):
        if self.page_index>0:self.page_index-=1;self.render()
    def fit_page(self): self.fit=True;self.render()
    def change_zoom(self,v):
        self.fit=False;self.zoom=max(.25,min(4.,self.zoom+v));self.render()
    def render(self):
        if self.source.kind=="pdf":
            with fitz.open(self.source.path) as d:
                p=d.load_page(self.page_index); r=p.rect
                if self.fit:
                    vp=self.scroll.viewport().size(); scale=min((vp.width()-35)/r.width,(vp.height()-35)/r.height)
                else:scale=self.zoom
                pix=p.get_pixmap(matrix=fitz.Matrix(scale,scale),alpha=False)
                img=QImage(pix.samples,pix.width,pix.height,pix.stride,QImage.Format.Format_RGB888).copy()
        else:
            data=self.source.read_image(self.page_index); im=Image.open(io.BytesIO(data)).convert("RGB")
            img=QImage(im.tobytes("raw","RGB"),im.width,im.height,im.width*3,QImage.Format.Format_RGB888).copy()
            if self.fit:
                vp=self.scroll.viewport().size(); scale=min((vp.width()-35)/img.width(),(vp.height()-35)/img.height())
            else:scale=self.zoom
            img=img.scaled(int(img.width()*scale),int(img.height()*scale),Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation)
        self.label.setPixmap(QPixmap.fromImage(img)); self.label.adjustSize(); self.info.setText(f"{self.page_index+1} / {self.source.count()}")
    def toggle_fullscreen(self):
        if self.full:self.escape()
        else:self.full=True;self.showFullScreen()
    def escape(self):
        if self.full:self.full=False;self.showNormal()
    def resizeEvent(self,e):
        super().resizeEvent(e)
        if self.fit and self.source:QTimer.singleShot(100,self.render)
