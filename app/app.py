import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QHBoxLayout,QVBoxLayout
from gui.windows.Home import Home
from gui.windows.Reading import Reader
#from gui.windows.Watching import Watching

app = QApplication(sys.argv)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.container = QVBoxLayout()

        self.windows = {"Home":Home, "Reading":Reader}
        self.current_screen = "Home"# or just Home?
        self.load_screen(self.current_screen)


    def load_screen(self,current_screen):
        navbar = QHBoxLayout()
        for name, screen in enumerate(self.windows):
            btn = (name)
            btn.clicked.connect(self.nav)
            navbar.addWidget(btn)
            if name == current_screen:
                screen.show()
            else:
                screen.hide()

        self.container.addWidget(navbar)

    def nav(self):
        btn = self.sender()
        self.load_screen(btn.text())

    def refresh(self): #may be needed later 4 now its good
        
        pass

#deleted nav bar to be easier