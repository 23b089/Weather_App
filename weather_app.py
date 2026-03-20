import sys

import requests
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QLineEdit
from PyQt5.QtCore import Qt


class Whether_app(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label = QLabel("Enter the city name ...", self)
        self.city_input = QLineEdit(self)
        self.get_whether_button = QPushButton("GET WHETHER", self)
        self.temperature_label = QLabel(self)
        self.emoji_label = QLabel(self)
        self.description_label = QLabel(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("whether app")                       #window title

        vbox = QVBoxLayout()                                     #setting the layout of the weather app
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_whether_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)
        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_whether_button.setObjectName("get_whether_button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        self.setStyleSheet("""                           #making the design and requred fonts for the widgets
            QLabel,QPushButton{
                font-family:calibri;
            }
            QLabel#city_label{
                font-size:40px;
                font-style:italic;
                background-color:#93e35d;
            }
            QLineEdit#city_input{
                font-size:40px;
                background-color:#93e35d;
            } 
            QPushButton#get_whether_button{
                font-size:30px;
                font-weight:bold;
                background-color:#569ed1;
            }
            QLabel#emoji_label{
                font-size: 100px;
                font-family: Segoe UI emoji;
            }
            QLabel#temperature_label{
                font-size:30px;
            }
            QLabel#description_label{
                font-size:30px;
            }


        """)
        self.get_whether_button.clicked.connect(self.get_whether)

    def get_whether(self):
        api_key = "864d87b34724e3805dda5e4aa1db46dc"
        city = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            if data["cod"] == 200:
                self.display_whether(data)
        except requests.exceptions.HTTPError as http_error:
            match response.status_code:
                case 400:
                    self.display_error("Bad request :\n check your input")
                case 401:
                    self.display_error("unauthorised :\n invalid API key")
                case 403:
                    self.display_error("Bad request :\n check your input")
                case 404:
                    self.display_error("not found :\n city name not found")
                case 500:
                    self.display_error("internal server error \n please try again")
                case 502:
                    self.display_error("Bad gateway \n invalid response from the server")
                case 503:
                    self.display_error("service unavailable \n server is down")
                case 504:
                    self.display_error("gateway timeout \n no response from the server")
                case _:
                    self.display_error(f"HTTP Erron occured \n {http_error}")


        except requests.exceptions.ConnectionError:
            self.display_error("connection error\n check you internet connection")
        except  requests.exceptions.Timeout:
            self.display_error("Timeout error \n the requesst time out")
        except  requests.exceptions.ToomanyRedirects:
            self.display_error("too many redirects \n check the URL")
        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Request error {req_error}")

    def display_error(self, message):
        self.temperature_label.setStyleSheet("font-size:30px;")
        self.temperature_label.setText(message)
        self.emoji_label.setText("☹️")
        self.description_label.clear()

    def display_whether(self, data):
        self.temperature_label.setStyleSheet("font-size:70px;")
        temperature_k = data["main"]["temp"]
        temperature_c = temperature_k - 273.15
        weather_id = data["weather"][0]["id"]
        whether_description = data["weather"][0]["description"]

        self.temperature_label.setText(f"{temperature_c:.0f}° C")
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        self.description_label.setText(whether_description)

    @staticmethod
    def get_weather_emoji(weather_id):
        if 200 <= weather_id <= 232:
            return "⛈️"
        elif 300 <= weather_id <= 531:
            return "🌦️"
        elif 500 <= weather_id <= 321:
            return ("🌧️")
        elif 600 <= weather_id <= 622:
            return "❄️"
        elif 701 <= weather_id <= 741:
            return "🌫️"
        elif weather_id == 762:
            return "🌋"
        elif weather_id == 771:
            return "💨"
        elif weather_id == 781:
            return "🌪️"
        elif weather_id == 800:
            return "🌞"
        elif 801 <= weather_id <= 804:
            return "☁️"
        else:
            return "☹️"


if __name__ == "__main__":
    app = QApplication(sys.argv)
    whetherapp = Whether_app()
    whetherapp.show()
    sys.exit(app.exec_())