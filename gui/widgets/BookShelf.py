from PyQt6.QtWidgets import QLabel, QWidget,QGridLayout,QPushButton
from PyQt6.QtGui import QIcon
from infastructure.storage.storage import engine # is vs code stupid or is this a me issue?
from sqlalchemy.orm import sessionmaker
from sqlalchemy import select
from core.classes.Bookshelf import Bookshelf
from core.classes.Book import Book
import random
from gui.widgets.Upload import Upload
from sqlalchemy.exc import ProgrammingError

#NOTE: this is error filled because i suck at coding mainlt in DV stuff
class BookShelfObject(QWidget):
    def __init__(self, parent = None):
        super().__init__(parent)

        self.shelf_img = "temp_path/to/image"# base image 4 this widget,
        self.book_img =""# paths ofc
        self.book_img2 = ""
        self.book_img3 = ""

        self.books = [] #list of dicts, should be able to use everything from here to make
        self.favorites = []
        self.sort = ""

        self.rows = 0
        self.books_per_row = 8 #random values idc


        self.add_new_book = QPushButton("+")# use icon in future
        self.add_new_book.clicked.connect(self.upload_wrapper)

        self.upload_widget = None
        


        self.create_object()
        self.init_ui()





    def upload_wrapper(self):#TODO: do stuff w/ this if need be
        if self.upload_widget == None:
            self.upload_widget = Upload()
            #signal stuff TODO
        self.upload_widget.show()
        self.upload_widget.raise_()
        self.upload_widget.activateWindow()
        


        


    def get_or_create(self,Bookshelf):
        with sessionmaker(bind=engine)() as s:
            stmt = select(Bookshelf)
            instance = s.scalar(stmt)

            if instance:
                return instance

            instance = Bookshelf()

            s.add(instance)
            s.commit()
            s.refresh(instance)
            return instance


    def create_object(self) -> None:
        shelf = self.get_or_create(Bookshelf)

        if not shelf.books:
            self.books = [] 

        else:

            with sessionmaker(bind=engine)() as s:
                try:
                    stmt = select(Book).where(Book.id.in_(shelf.books)) 
                    books = s.scalars(stmt) 

                except ProgrammingError as e:
                        print("Caught a SQLAlchemy ProgrammingError!")
                        print("SQL statement:", e.statement)
                        print("Original DB error:", e.orig) #now what was i doing...

            for book in books:
                self.books.append({
                    "id":book.id,
                    "title":book.title,
                    "author":book.author,
                    "desc":book.description,
                    "source":book.source,
                    "chapterCount":book.chapter_count,
                    "currentChapter":book.current_chapter,
                    "lastViewed":book.last_viewed,
                    "coverImg": book.cover_img_path
                })

            #for favorite in shelf.favorite: #trying not to have 2 diffrent for loops but this should loop over favorites and append the title, worse case ill just append book.id but title would be nice
            #    self.favorites == [] #may change


                
    def init_ui(self):# NOTE: need a way to rerender in diffrent sorts init is basic sort and wont save currently
        try:
            layout = QGridLayout()# gotta figure out how to manipiulate ts to arrange how i want,
            col = 0
            for i, book in enumerate(self.books): 
                icon_list = [self.book_img, self.book_img2,self.book_img3]
                index = random.randint(0,2)#randomizes book color/img
                btn = QPushButton(QIcon(icon_list[index]))
                btn.clicked.connect(lambda checked = False, id=book["id"]:self.book_info(id = book["id"])) 
                if i == 0:
                    row = self.rows
                    col = 0
                elif i % self.books_per_row  == 0:
                    self.rows += 1
                    row = self.rows
                    col = 0
                else:
                    row = self.rows
                    col +=1
                    
                    
                layout.addWidget(btn, row, col)
            self.setLayout(layout)
        except Exception as e:
            print(str(e))# i dont think it needs type casting but go has scared me

        


    def book_info(self, id:str) -> QWidget: #alr know what this should do just want a way to kill this specific function or something like that
        for book in self.books: #why did i do a forloop? is this even neded for dict/list? TODO:research ts
            if id == book["id"]:
                title = QLabel(book["title"]) #should be big
                img = QIcon(book["coverImg"])# QICON is temp unless this is proper method!
                chap = QLabel(f"ch.{book['currentChapter']}/{book['chapterCount']}")
                #should add statuses like Reading, and Comleted to DB
                last_read = QLabel("last read" + book["lastViewed"])#make this is a date or check db and used lastviewed days ago or something
                description = QLabel(book["desc"])#big little textarea like or atleast style wise i dont want it editable.
                read = QPushButton(f"Read chapter {book['currentChapter']}")

                for chapter in book.chapters:#ts was proper 
                    btn = QPushButton(chapter.title)
                    #botton should connect to Reading.py