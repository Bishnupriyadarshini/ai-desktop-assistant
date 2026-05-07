import wikipedia
import pywhatkit
from core.speak import speak

def web_command(command):
    if "who is" in command:
        person = command.replace("who is", "")
        info = wikipedia.summary(person, 2)
        speak(info)
        return True

    if "play" in command:
        song = command.replace("play", "")
        pywhatkit.playonyt(song)
        speak(f"Playing {song}")
        return True

    return False