import sys
from PyQt6.QtWidgets import QLabel, QWidget, QVBoxLayout
from gui.widgets.BookShelf import BookShelfObject




class Home(QWidget): #sometimes i dislike pyqt
    def __init__(self):
        super().__init__()
        #this is just bookshelf for now, later it should have ac ouch w/ tv. desktop to search web, keeps bookshelf, and then app.py will have buttons for other windows instead!

        self.setWindowTitle("HOME TEST")
        self.layout = QVBoxLayout()
        self.Test = QLabel("THIS IS HOME, is this a HOME issue or a BOOKSHELF issue?")
        self.shelf = BookShelfObject()
        self.layout.addWidget(self.Test)
        self.layout.addWidget(self.shelf)

        self.setLayout(self.layout)

# we did it yippe! cant forget to set layours!