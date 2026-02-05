import os
import datetime

def open_app(app_name):
    if "chrome" in app_name:
        os.system("start chrome")
        return "Opening Chrome"

    elif "notepad" in app_name:
        os.system("start notepad")
        return "Opening Notepad"

    else:
        return "Application not supported"

def get_time():
    return datetime.datetime.now().strftime("%H:%M:%S")

def get_date():
    return datetime.datetime.now().strftime("%d-%m-%Y")
