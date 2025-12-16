# pip install yt_dlp

import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel,
    QLineEdit, QPushButton, QProgressBar, QMessageBox
)
from PyQt6.QtCore import Qt
import yt_dlp

class YoutubeDownloaderApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('YouTube Downloader App')
        self.setGeometry(200, 200, 460, 230)
        self.setStyleSheet(self.styleUI())
        self.UI()

    def styleUI(self):
        return """
        QWidget {
            background-color: #111827; 
            color: #FFFFFF;
            font-family: Segoe UI;
            font-size: 14px;
        }
        QLabel {
            font-size: 16px;
            font-weight: bold;
        }
        QLineEdit {
            background: #1f2937;
            border: 2px solid #3b82f6;
            border-radius: 8px;
            padding: 8px;
            color: white;
        }

        QPushButton {
            background-color: #2563eb;  
            border-radius: 8px;
            padding: 10px;
            font-size: 16px;
            color: white;
            font-weight: bold;
        }
        QProgressBar::chunk {
            background-color: #10b981;
            border-radius: 6px;
        }
        """

    def UI(self):
        layout = QVBoxLayout()

        self.urlLabel = QLabel(' YouTube URL:')
        layout.addWidget(self.urlLabel)
        
        self.urlInput = QLineEdit()
        layout.addWidget(self.urlInput)
        
        self.downloadButton = QPushButton(' Download Video')
        self.downloadButton.clicked.connect(self.downloadVideo)
        layout.addWidget(self.downloadButton)
        
        self.progressBar = QProgressBar()
        self.progressBar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.progressBar.setValue(0)
        layout.addWidget(self.progressBar)
        
        self.setLayout(layout)

    def downloadVideo(self):
        url = self.urlInput.text().strip()
        if not url:
            QMessageBox.warning(self, "Error", "Please enter a YouTube URL.")
            return
        
        os.makedirs("downloads", exist_ok=True)

        try:
            ydl_opts = {
                'outtmpl': 'downloads/%(title)s.%(ext)s',
                'progress_hooks': [self.onProgress],
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])

            QMessageBox.information(self, "Success", " Download completed!")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to download video.\n{str(e)}")

    def onProgress(self, d):
        if d['status'] == 'downloading':
            total = d.get('total_bytes') or d.get('total_bytes_estimate')
            downloaded = d.get('downloaded_bytes', 0)

            if total:
                percent = int(downloaded / total * 100)
            else:
                percent = 0

            percent = max(0, min(100, percent))
            self.progressBar.setValue(percent)


def main():
    app = QApplication(sys.argv)
    window = YoutubeDownloaderApp()
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()
