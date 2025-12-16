from PyQt6.QtWidgets import (
    QApplication, QWidget, QPushButton, QSlider, QLabel,
    QFileDialog, QVBoxLayout, QHBoxLayout
)
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
from PyQt6.QtCore import Qt, QUrl
import sys

class WinampStylePlayer(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Music Player")
        self.resize(500,200)

        self.player = QMediaPlayer(self)
        self.audio = QAudioOutput(self)
        self.player.setAudioOutput(self.audio)

        self.openBtn = QPushButton("Open")
        self.playBtn = QPushButton("Play")
        self.pauseBtn = QPushButton("Pause")
        self.stopBtn = QPushButton("Stop")
        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.label = QLabel("00:00 / 00:00")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        btns = QHBoxLayout()
        btns.addWidget(self.openBtn)
        btns.addWidget(self.playBtn)
        btns.addWidget(self.pauseBtn)
        btns.addWidget(self.stopBtn)

        layout = QVBoxLayout(self)
        layout.addLayout(btns)
        layout.addWidget(self.slider)
        layout.addWidget(self.label)

        self.setLayout(layout)

        self.openBtn.clicked.connect(self.open_file)
        self.playBtn.clicked.connect(self.player.play)
        self.pauseBtn.clicked.connect(self.player.pause)
        self.stopBtn.clicked.connect(self.player.stop)
        self.slider.sliderMoved.connect(self.seek)
        self.player.durationChanged.connect(self.update_duration)
        self.player.positionChanged.connect(self.update_position)
    ############ StyleSheet ####################################
        self.setStyleSheet("""
            QWidget {
                background-color: qlineargradient(
                    x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1a1a2e, stop:1 #16213e
                );
                color: #E0E0E0;
                font-family: 'Segoe UI';
                font-size: 12pt;
            }
            QPushButton {
                background-color: qlineargradient(
                    x1:0, y1:0, x2:0, y2:1,
                    stop:0 #6a11cb, stop:1 #2575fc
                );
                color: white;
                border: none;
                border-radius: 6px;
                padding: 6px 10px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: qlineargradient(
                    x1:0, y1:0, x2:0, y2:1,
                    stop:0 #7b2ff7, stop:1 #00c6ff
                );
            }
            QPushButton:pressed {
                background-color: #222;
            }
            QSlider::groove:horizontal {
                border: 1px solid #333;
                height: 8px;
                background: #2a2a72;
                border-radius: 4px;
            }
            QSlider::handle:horizontal {
                background: qradialgradient(
                    cx:0.5, cy:0.5, radius:0.5,
                    fx:0.5, fy:0.5,
                    stop:0 #00c6ff, stop:1 #0072ff
                );
                border: 1px solid #1e1e1e;
                width: 14px;
                margin: -4px 0;
                border-radius: 7px;
            }
            QLabel {
                color: #A0C4FF;
                font-weight: bold;
            }
        """) 






    def open_file(self):
        file,_ = QFileDialog.getOpenFileName(self,"Open Audio File","","Audio Files (*.mp3 *.wav *.ogg *.flac)")
        if file:
            self.player.setSource(QUrl.fromLocalFile(file))
            self.player.play()

    def update_duration(self,duration):
        self.slider.setRange(0,duration)

    def update_position(self,pos):
        self.slider.blockSignals(True)
        self.slider.setValue(pos)
        self.slider.blockSignals(False)
        self.label.setText(f"{self.time_str(pos)}/{self.time_str(self.player.duration())}")

    def seek(self,pos):
        self.player.setPosition(pos)

    def time_str(self,ms):
        s = ms // 1000
        return f"{s // 60:02d} : {s % 60:02d}"












if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = WinampStylePlayer()
    w.show()
    sys.exit(app.exec())