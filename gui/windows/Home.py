import sys
from PyQt6.QtWidgets import QLabel, QWidget
from gui.widgets.BookShelf import BookShelfObject




class Home(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("HOME TEST")
        #not gonna style gonna get a bare bones app to test it out!
        #so gotta hook up storage to app.py/config

        self.shelf = BookShelfObject()
        self.shelf.show()