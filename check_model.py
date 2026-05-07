import webbrowser
import os
from core.speak import speak

def app_command(command):

    command = command.lower()

    if "youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")
        return True

    if "google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")
        return True

    if "gmail" in command:
        webbrowser.open("https://mail.google.com")
        speak("Opening Gmail")
        return True

    if "chrome" in command:
        os.system("start chrome")
        speak("Opening Chrome")
        return True

    if "vscode" in command:
        os.system("code")
        speak("Opening VS Code")
        return True

    if "notepad" in command:
        os.system("notepad")
        speak("Opening Notepad")
        return True

    return False