import sys
import os
from PyQt5.QtWidgets import QApplication, QLabel
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt
from voice import listen, speak
from brain import process
from ai_brain import ask_ai
from skills.system import open_app, get_time, get_date
from skills.web import web_search
from memory import remember, recall
import sys
import os
from PyQt5.QtWidgets import QApplication, QLabel
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt

# ✅ MUST BE DEFINED BEFORE CLASS
def resource_path(relative_path):
    """
    Get absolute path to resource (works in .py and .exe)
    """
    try:
        base_path = sys._MEIPASS  # PyInstaller temp folder
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)


class RobotJarvis(QLabel):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint |
            Qt.Tool
        )
        self.setStyleSheet("background-color: black;")


        pixmap = QPixmap(resource_path("robot.png"))

        if pixmap.isNull():
          print("ERROR: robot.png not found")
        else:
          pixmap = pixmap.scaled(
        180, 180, Qt.KeepAspectRatio, Qt.SmoothTransformation
    )

        self.setPixmap(pixmap)

        screen = QApplication.primaryScreen().geometry()
        x = screen.width() - 200
        y = screen.height() - 260
        self.move(x, y)

        self.show()

    def mousePressEvent(self, event):
        speak("Yes? How can I help you?")
        command = listen()

        if not command:
            speak("I didn't hear you")
            return

        intent, data = process(command)

        if intent == "OPEN_APP":
            response = open_app(data)

        elif intent == "GET_TIME":
            response = f"The time is {get_time()}"

        elif intent == "GET_DATE":
            response = f"Today's date is {get_date()}"

        elif intent == "WEB_SEARCH":
            response = web_search(data)

        elif intent == "REMEMBER":
            if "my name is" in data:
                name = data.replace("my name is", "").strip()
                remember("name", name)
                response = f"I will remember your name is {name}"
            else:
                response = "I can remember names for now"

        elif intent == "RECALL":
            value = recall(data)
            response = f"Your {data} is {value}" if value else "I don't know that yet"

        else:
            response = ask_ai(command)

        speak(response)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    jarvis = RobotJarvis()
    sys.exit(app.exec_())
def resource_path(relative_path):
    """
    Get absolute path to resource, works for dev and for PyInstaller
    """
    try:
        base_path = sys._MEIPASS  # PyInstaller temp folder
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)
