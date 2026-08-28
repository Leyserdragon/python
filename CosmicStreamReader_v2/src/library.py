from pathlib import Path
import shutil
import zipfile
import fitz

IMAGE_EXTENSIONS = {".jpg",".jpeg",".png",".webp",".bmp",".gif"}

class Library:
    def __init__(self, folder):
        self.folder = Path(folder)
        self.folder.mkdir(parents=True, exist_ok=True)

    def files(self):
        allowed = {".pdf",".cbz",".cbr",".zip",".rar"} | IMAGE_EXTENSIONS
        return sorted([p for p in self.folder.iterdir() if p.is_file() and p.suffix.lower() in allowed],
                      key=lambda p:p.name.lower())

    def add_file(self, source):
        source = Path(source)
        destination = self.folder / source.name
        shutil.copy2(source, destination)
        return destination

    def delete_file(self, path):
        Path(path).unlink(missing_ok=True)

class BookSource:
    def __init__(self, path):
        self.path=Path(path)
        self.kind=self._kind()

    def _kind(self):
        s=self.path.suffix.lower()
        if s==".pdf": return "pdf"
        if s in {".cbz",".zip"}: return "zip"
        if s in {".cbr",".rar"}: return "rar"
        if self.path.is_dir(): return "folder"
        return "unknown"

    def image_names(self):
        if self.kind=="folder":
            return sorted([p for p in self.path.iterdir() if p.suffix.lower() in IMAGE_EXTENSIONS], key=lambda p:p.name.lower())
        if self.kind=="zip":
            with zipfile.ZipFile(self.path) as z:
                return sorted([n for n in z.namelist() if Path(n).suffix.lower() in IMAGE_EXTENSIONS and not n.endswith("/")], key=str.lower)
        if self.kind=="rar":
            import rarfile
            with rarfile.RarFile(self.path) as r:
                return sorted([n for n in r.namelist() if Path(n).suffix.lower() in IMAGE_EXTENSIONS], key=str.lower)
        return []

    def count(self):
        if self.kind=="pdf":
            with fitz.open(self.path) as d: return d.page_count
        return len(self.image_names())

    def read_image(self,index):
        if self.kind=="folder": return self.image_names()[index].read_bytes()
        if self.kind=="zip":
            with zipfile.ZipFile(self.path) as z: return z.read(self.image_names()[index])
        if self.kind=="rar":
            import rarfile
            with rarfile.RarFile(self.path) as r: return r.read(self.image_names()[index])
        raise ValueError("Formato no compatible.")
