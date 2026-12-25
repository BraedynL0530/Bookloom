from PyQt6.QtWidgets import QWidget, QFileDialog, QPushButton, QDialog, QLabel, QLineEdit,QVBoxLayout
from core.events.Signal import Signal

class Upload(QWidget): #this is like a mini page
    def __init__(self, parent=None):
        super().__init__(parent)
        self.selected_file: str | None = None #bad naming may rename for readablity

        self.upload_button = QPushButton("Upload")
        
        self.upload_button.clicked.connect(self.open_file_dialog)
        Signal.connect(self.import_new_cbz)
        self.layout = QVBoxLayout()
        self.Title = QLineEdit("Required: Upload")
        self.Author = QLineEdit("Required: Artist")
        self.Tags = QLineEdit("Optional Tags")
        self.Description = QLineEdit("Optional Description:")#make these input
        self.import_button =QPushButton("Import Book")

        for widget in (
            self.Title,
            self.Author,
            self.Tags,
            self.Description,
            self.import_button
        ):
            widget.hide()
            self.layout.addWidget(widget)
        self.layout.addWidget(self.upload_button)
        self.Title.textChanged.connect(self.validate_text()) #can probally do a one liner to stop uploads /change text
        self.Author.textChanged.connect(self.validate_text())
        self.import_button.clicked.connect(self.import_new_cbz)
        


    def open_file_dialog(self) -> str | None:
        dialog = QFileDialog(self)
        dialog.setNameFilter("Books (*.epub *.cbz)")  # may add more support in future eg pdf

        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.start_import()
            self.selected_file=dialog.selectedFiles()
            return dialog.selectedFiles()


    def validate_text(self, ) -> bool:
        invalid_fields = {"", "Required: Upload", "Required: Artist", "Optional Tags", "Optional Description:","Invalid Feild"}
        author =self.Author.text().strip()
        title =self.Title.text().strip()
        valid = (
            self.selected_file is not None
            and title not in invalid_fields
            and author not in invalid_fields
        )
        return valid
