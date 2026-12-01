from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QPushButton, QLabel, QHBoxLayout, QVBoxLayout,QScrollArea 
from PyQt6.QtGui import QImage, QPixmap
from sqlalchemy import select
from infastructure.storage.storage import engine
from sqlalchemy.orm import sessionmaker
import pymupdf
from core.classes.Chapters import Chapter

THEMES = {
    "beige": ("#F5EFE6", "#2C221E"),
    "white": ("#FFFFFF", "#111111"),
    "dark": ("#18181B", "#E4E4E7"),
}

class Reader(QWidget):
    def __init__(self, parent = None): #OMFG I PUT EVERY FUNCTIONS IN INIT probally my fualt lol
        super().__init__(parent)


        self.container = QVBoxLayout()

        self.doc = None
        self.doc_type = None
        self.doc_type = self.get_doc_type()

        
        self.page_index = 0
        self.theme = "beige"


        if self.doc_type == "epub":
            self.pages = QHBoxLayout()
            self.left_page = QLabel()
            self.right_page = QLabel()
            self.pages.addWidget(self.left_page)
            self.pages.addWidget(self.right_page)

            self.container.addWidget(self.pages)

            self.previous.clicked.connect(lambda: self.turn_page(2))
            self.next.clicked.connect(lambda: self.turn_page(2))
            self.chapter.setText(f"page.{self.page_index+2}/{len(self.doc)}")# can calc with db but wanna see if the various calls affect proformance
        else: #maybe i should use another if statement
            self.scrool = QScrollArea()
            self.scroll.setWidgetResizable(True)

            self.scroll_content = QWidget()
            self.pages = QVBoxLayout(self.scroll_content)
            self.pages.setSpacing(0)
            

            self.scroll_area.setWidget(self.scroll_content)
            self.container.addWidget(self.scroll_area)
            self.previous.clicked.connect(next_chapter()) #bleh
            self.next.clicked.connect(next_chapter())

        


        self.corners = QHBoxLayout()
        self.left_num = QLabel(alignment=Qt.AlignmentFlag.AlignLeft)
        self.right_num = QLabel(alignment=Qt.AlignmentFlag.AlignRight)
        self.corners.addWidget(self.left_num)#may need to fix
        self.corners.addWidget(self.right_num)
        self.container.addWidget(self.corners)
        
        self.nav = QHBoxLayout()

        self.previous = QPushButton("<-")# icons later
        self.chapter = QLabel("")
        self.previous = QPushButton("<-")
        self.next = QPushButton("->")
        self.nav.addWidget(self.previous)
        self.nav.addWidget(self.chapter)
        self.nav.addWidget(self.next)

        self.container.addWidget(self.nav)




        
        def get_doc_type(self) -> str:
            session = sessionmaker(bind=engine)()
            stmt = select(Chapter).where(Chapter.id==id)

            with session:
                chapter = session.scalars(stmt)

            if chapter.chapter_path.endswith(".cbz"):
                return "cbz"
            if chapter.chapter_path.endswith(".epub"):
                            return "epub"
            else:
                 raise ValueError("Unexpected file type")
            

        #TODO:
        #vertical viewer for cbz


        def read_local_cbz(self, id:str) -> None:
            session = sessionmaker(bind=engine)()
            stmt = select(Chapter).where(Chapter.id==id)
            with session:
                chapter = session.scalars(stmt)
            path = chapter.chapter_path
        
            #now to actually get the data...


        def render_page(self, index:int) ->QPixmap: #gemni helped here because idk this lib nor how epubs work but no ai code? or ai didnt do it for me.
            if not self.doc or index < 0:
                return QPixmap() #so empty pages can exist/not break render

            pix = self.doc[index].get_pixmap(matrix=pymupdf.Matrix(2, 2), alpha=False) # is this gonna work with cbz or should i like, make a helper func for cbz?

            img = QImage(
                pix.samples, pix.width, pix.height, pix.stride, QImage.Format.Format_RGB888
            )
            qpix = QPixmap.fromImage(img)
            return qpix

        #yayyyy it works no need to  refactor

        def render_spread(self, index:int) -> None: 
            self.left_page.setPixmap(self.render_page(index))
            self.right_page.setPixmap(self.render_page(index+1))

            self.left_num.setText(str(index+1))
            self.right_num.setText(
                str(self.index+2) if self.index +1 < len(self.doc) else ""
            )

        def render_scroller(self) -> None:
            if not self.doc:
                 return None

            while self.pages.count(): #should remove old pages on delete
                child =self.pages.takeAt(0)
                if child.widget():
                    child.widget().deleteLater()


            for i in range(len(self.doc)):
                page = QLabel()
                page.setAlignment(Qt.AlignmentFlag.AlignCenter)
                page.setPixmap(self.render_page(i))
                self.pages.addWidget(page) #im probally doing this wrong TwT supposibly im not, i took a day break and my comments suck



                     


        def turn_page(self, steps:int) -> None:
            if not self.doc:
                 return
            
            if self.doc_type == "epub" :
                 new_index += steps
                 if 0 <= new_index < len(self.doc):
                    self.page_index = new_index
                    self.render_spread(self.page_index)

        def next_chapter(self) -> None:
            pass


        def read_local_epub(self, id:str) -> None:  #heh, ill take it from here gemni

            session = sessionmaker(bind=engine)()
            stmt = select(Chapter).where(Chapter.id==id)

            with session:
                chapter = session.scalars(stmt)

            path = chapter.chapter_path
            if chapter.current_page:
                self.page_index = chapter.current_page - 1

            self.doc = pymupdf.open(path)
            self.render_spread(self.page_index)

        def read_local_cbz(self, id:str) -> None:
            session = sessionmaker(bind=engine)()
            stmt = select(Chapter).where(Chapter.id==id)
            
            with session:
                chapter = session.scalars(stmt)
            
            path = chapter.chapter_path
            if chapter.current_page:
                self.page_index = chapter.current_page - 1
            
            self.doc = pymupdf.open(path)
            self.render_scroller(self.page_index)
            
            

        def web_viewer(self, viewer:object): #uses the Browser interface
            pass
