
import sys
import qrcode
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt

class QRCodeGeneratorApp(QWidget):
    # ส่วนของการ Widget
    def __inite__(self):
        super().__init__()
        self.setWindowTitle(" QR Code Genenrator")
        self.setGeometry(100,100,600,600)
        self.UI()

    def UI(self):
        layout = QVBoxLayout(self)
        self.urlInput = QLineEdit()
        self.urlInput.setPlaceholderText('Enter URL or Text')
    # นำ Widget ใส่ใน Layout ซึ่งก็คือ verticalbox
        layout.addWidget(self.urlInput)

        self.generateButton = QPushButton('Generate QR Code',self)
        self.generateButton.clicked.connect(self.generateQRCode)
        layout.addWidget(self.generateButton)

        self.qrCodeImage = QLabel(self)
        self.qrCodeImage.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.qrCodeImage)

        # layout หลัก คือ ใคร
        self.setLayout(layout)

    def generateQRCode(self):
        url = self.urlInput.text()
        qr = qrcode.QRCode(
            version = 1,
            error_correction= qrcode.constants.ERROR_CORRECT_L,
            box_size = 15,
            border = 4
        )

        qr.add_data(url)
        qr.make(fit=True)

        img = qr.make_imge(fill='black',back_color='white')
        img.save("qr_code.png")

        pixmap = QPixmap("qr_code.png")
        self.qrCodeImage.setPixmap(pixmap)

def main():
    app = QApplication(sys.argv)
    window = QRCodeGeneratorApp()
    window.show()
    sys.exit(app.exec())

    

if __name__ == '__main__':
    main()

