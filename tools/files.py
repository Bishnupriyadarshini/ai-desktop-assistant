import os
import pyautogui
from datetime import datetime


def open_folder(folder_name):

    paths = {
        "desktop": os.path.expanduser("~/Desktop"),
        "downloads": os.path.expanduser("~/Downloads"),
        "documents": os.path.expanduser("~/Documents")
    }

    if folder_name in paths:
        os.startfile(paths[folder_name])
        return True

    return False


def create_note():
    os.system("notepad")


def take_screenshot():

    filename = datetime.now().strftime("screenshot_%H%M%S.png")

    screenshot = pyautogui.screenshot()
    screenshot.save(filename)

    return filename