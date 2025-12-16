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
        self.slider= QSlider(Qt.Orientation.Horizontal)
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


    def open_file(self):
        file,_ = QFileDialog.getOpenFileName(self,"Open Audio File","","Audio Files (*.mp3 *.wav *.ogg *.flac)")
        if file:
            self.player.setSource(QUrl.fromLocationFile(file))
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
        return f"{s //60:02d} : {s % 60:02d}"



if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = WinampStylePlayer()
    w.show()
    sys.exit(app.exec())
