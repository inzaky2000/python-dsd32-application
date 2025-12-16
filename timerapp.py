import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt6.QtCore import QTimer, QTime
from PyQt6.QtGui import QFont

class TimerApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Timer App')
        self.setGeometry(100,100,500,200)
        self.time = QTime(0, 0, 0)
        self.UI()
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.updateTime)
        self.timer.setInterval(100)

        self.setStyleSheet("""
            QWidget{
                background-color : #f0f4f8;
                font-family: 'Segoe UI';
            }
         
        """)

    def UI(self):
        self.layout = QVBoxLayout()
        self.timeLabel = QLabel(self.time.toString("hh:mm:ss.z"),self)
        self.timeLabel.setFont(QFont("Arial",28,QFont.Weight.Bold))
        self.timeLabel.setStyleSheet("""
            QLabel {
                background-color : #ffffff;
                color : #1a1a1a;
                padding : 15px;
                border : 2px solid #a0a0a0;
                border-radius: 10px;
                qproperty-alignment: AlignCenter;
            }

        """)
        self.layout.addWidget(self.timeLabel)

        self.startButton = QPushButton('Start',self)
        self.startButton.setStyleSheet(""" 
            QPushButton {
                background-color : #4caf50;
                color : white;
                padding : 10px;
                border-radius : 8px;
                font-size : 16px;  
            }
            QPushButton:hover{
                background-color : #45a049;
            }
        """)

        self.startButton.clicked.connect(self.startTimer)
        self.layout.addWidget(self.startButton)

        self.stopButton = QPushButton('Stop',self)
        self.stopButton.setStyleSheet(""" 
            QPushButton {
                background-color : #f44336;
                color : white;
                padding : 10px;
                border-radius : 8px;
                font-size : 16px;  
            }
            QPushButton:hover{
                background-color : #da190b;
            }
        """)

        self.stopButton.clicked.connect(self.stopTimer)
        self.layout.addWidget(self.stopButton)

        self.resetButton = QPushButton('Reset',self)
        self.resetButton.setStyleSheet(""" 
            QPushButton {
                background-color : #2196f3;
                color : white;
                padding : 10px;
                border-radius : 8px;
                font-size : 16px;  
            }
            QPushButton:hover{
                background-color : #0b7dda;
            }
        """)

        self.resetButton.clicked.connect(self.resetTimer)
        self.layout.addWidget(self.resetButton)      

        self.setLayout(self.layout)

    
    def startTimer(self):
        self.timer.start()

    def stopTimer(self):
        self.timer.stop()

    def resetTimer(self):
        self.timer.stop()
        self.time.setHMS(0, 0, 0, 0)
        self.timeLabel.setText(self.time.toString("hh:mm:ss.z"))

    def updateTime(self):
        self.time = self.time.addMSecs(self.timer.interval())
        self.timeLabel.setText(self.time.toString("hh:mm:ss.z"))














def main():
    app = QApplication(sys.argv)
    window = TimerApp()
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()