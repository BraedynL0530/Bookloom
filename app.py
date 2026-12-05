import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QHBoxLayout,QVBoxLayout,QWidget,QPushButton, QStackedLayout
from gui.windows.Home import Home
from gui.windows.Reading import Reader
#from gui.windows.Watching import Watching
from sqlalchemy.exc import ProgrammingError
from infastructure.storage.storage import init_db
#TODO: possibly use config? for db and such since it wont look like my current directory

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("main window TEST")
        self.resize(800, 600)

        self.windows = {"Home":Home(), "Reading":Reader()}
        #TODO:debug the duplicate windows, possibly just put the windows as a widget instead of serpeate window?

        
        self.content = QVBoxLayout()
        self.navbar = QHBoxLayout()
        self.content.addLayout(self.navbar)# dude i just found out i can nest layouts, i thought i couldnt because i did layout.addwidget(layout2)

        for name, screen in self.windows.items():
            btn = QPushButton(name)
            btn.clicked.connect(self.nav)
            self.navbar.addWidget(btn)

        self.widget_content = QStackedLayout() #worst naming ever???
        self.content.addLayout(self.widget_content)

        self.current_screen = "Home" # not really used thinking about it

        self.main = QWidget()
        self.main.setLayout(self.content)
        self.setCentralWidget(self.main)


    def load_screen(self,current_screen):
        for name, screen in self.windows.items():
            if name == current_screen:#find a way to add screen under navbar instead of new windows later
                self.widget_content.addWidget(screen)
            else:
                self.widget_content.removeWidget(screen)


    def nav(self):
        btn = self.sender()
        self.current_screen = btn.text()
        self.refresh() #i <3 useless functions

    def refresh(self):
        self.load_screen(self.current_screen) # may actually make it better later but for now this is it!
        pass


if __name__ == "__main__": 
    try:
        init_db()
        app = QApplication(sys.argv)
        window = MainWindow()
        window.show()
        window.load_screen(window.current_screen)
        sys.exit(app.exec())
    except ProgrammingError as e:
        print("Caught a SQLAlchemy ProgrammingError!")
        print("SQL statement:", e.statement)
        print("Original DB error:", e.orig)
#NOTE: appears to be working but widgets are empty regardless so not the best clue