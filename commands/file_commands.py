import os
import pyautogui
from datetime import datetime
from core.speak import speak
from ..tools.files import open_folder, create_note, take_screenshot


def file_command(command):

    command = command.lower()

    if "desktop" in command:
        open_folder("desktop")
        speak("Opening Desktop")
        return True

    if "downloads" in command:
        open_folder("downloads")
        speak("Opening Downloads")
        return True

    if "documents" in command:
        open_folder("documents")
        speak("Opening Documents")
        return True

    if "create note" in command:
        create_note()
        speak("Opening Notepad")
        return True

    if "screenshot" in command:
        filename = take_screenshot()
        speak(f"Done, screenshot saved as {filename}")
        return True

    return False


