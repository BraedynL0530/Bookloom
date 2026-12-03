import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QHBoxLayout,QVBoxLayout,QWidget,QPushButton
from gui.windows.Home import Home
from gui.windows.Reading import Reader
#from gui.windows.Watching import Watching
from sqlalchemy.exc import ProgrammingError
from infastructure.storage.storage import init_db


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("main window TEST")
        self.resize(800, 600)

        
        self.container = QVBoxLayout()

        self.windows = {"Home":Home(), "Reading":Reader()}# this isnt casuing the 2 other windows atleast
        self.current_screen = "Home"# or just Home?
        self.load_screen(self.current_screen)

        self.main = QWidget()
        self.main.setLayout(self.container)
        self.setCentralWidget(self.main)


    def load_screen(self,current_screen):
        navbar = QHBoxLayout()
        for name, screen in self.windows.items():
            btn = QPushButton(name)
            btn.clicked.connect(self.nav)
            navbar.addWidget(btn)
            if name == current_screen:
                screen.show()
            else:
                screen.hide()


    def nav(self):
        btn = self.sender()
        self.load_screen(btn.text())

    def refresh(self): #may be needed later 4 now its good
        self.load_screen(self.current_screen) # may actually make it better later but for now this is it!
        pass


if __name__ == "__main__": # I KNEW THAT DOOR HAD A LOCK ON IT AND EVERYBODY WAS TRYING TO MAKE ME FEEL LIKE I WAS LOSSING MY MIND
    try:
        init_db()
        app = QApplication(sys.argv)
        window = MainWindow()
        window.show()
        sys.exit(app.exec())
    except ProgrammingError as e:
        print("Caught a SQLAlchemy ProgrammingError!")
        print("SQL statement:", e.statement)
        print("Original DB error:", e.orig)

        #its working but there rare 2 mystery windows, im assuming theyre the other windows? 