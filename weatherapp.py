import sys
import requests
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton

API_KEY ='4101974cee138486f6b4a551a6aa091b'

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Weather App')
        self.setGeometry(100,100,600,400)
        self.UI()

    def UI(self):
        self.layout = QVBoxLayout()
        self.cityInput = QLineEdit(self)
        self.cityInput.setPlaceholderText('Enter City Name')
        self.cityInput.setStyleSheet("border:2px solid gray;border-radius:10px;padding:8px;background:white;font-size:16px;color:black;")
        self.layout.addWidget(self.cityInput)

        self.searchButton = QPushButton('Get Weather',self)
        self.searchButton.setStyleSheet("QPushButton {background-color:#4CAF50;color:white;border-radius:10px;padding:10px;font-size:16px;} QPushButton:hover {background-color:#45a049;}")
        self.searchButton.clicked.connect(self.getWeather)
        self.layout.addWidget(self.searchButton)

        self.resultLabel = QLabel('',self)
        self.resultLabel.setStyleSheet("background-color:#f0f0f0;color:333;padding:15px;font-size:16px;border-radius:10px;color:black")
        self.layout.addWidget(self.resultLabel)

        self.setLayout(self.layout)

    def getWeather(self):
        city_name = self.cityInput.text()
        base_url = "https://api.openweathermap.org/data/2.5/weather?"
        complete_url = f"{base_url}appid={API_KEY}&q={city_name}&units=metric"
        response = requests.get(complete_url)
        weather_data = response.json()

        if weather_data['cod'] != "404":
            main_data = weather_data['main']
            temperature = main_data['temp']
            pressure = main_data['pressure']
            humidity = main_data['humidity']
            weather_description = weather_data['weather'][0]['description']

            weather_info = f"Temperature: {temperature} °C \n Pressure: {pressure} hPa \n Humidity: {humidity} % \n Description : {weather_description}"

        else :
            weather_info = "City Not Found"

        self.resultLabel.setText(weather_info)





def main():
    app = QApplication(sys.argv)
    window = WeatherApp()
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()


