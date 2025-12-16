import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QMessageBox

class VocabularyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Vocabulary English-Thai')
        self.setGeometry(100,100,600,300)
        self.vocabulary = self.get_vocabulary()
        self.UI()

    def UI(self):
        layout = QVBoxLayout()
        self.wordInput = QLineEdit(self)
        self.wordInput.setPlaceholderText('Enter and English Word')
        layout.addWidget(self.wordInput)

        self.searchButton = QPushButton('Search',self)
        self.searchButton.clicked.connect(self.searchWord)
        layout.addWidget(self.searchButton)

        self.setLayout(layout)

    def get_vocabulary(self):
        return {
            "hello":"สวัสดี",
            "world":"โลก",
            "python":"ไพธอน",
            "man":"ผู้ชาย",
            "woman":"ผู้หญิง"
        }

    def searchWord(self):
        word = self.wordInput.text().lower()
        meaning = self.vocabulary.get(word)
        if meaning :
            QMessageBox.information(self,"Meaning",f"The meaning of {word} is {meaning}")
        else :
            QMessageBox.warning(self,"Not Found ",f"{word} not found in this vocabulary")

    



def main():
    app = QApplication(sys.argv)
    window = VocabularyApp()
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()

