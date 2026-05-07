import pyttsx3

def speak(text):
    print("Assistant:", text)

    engine = pyttsx3.init()

    engine.setProperty("rate", 165)
    engine.setProperty("volume", 1.0)

    voices = engine.getProperty("voices")

    if len(voices) > 1:
        engine.setProperty("voice", voices[1].id)
    else:
        engine.setProperty("voice", voices[0].id)

    engine.say(text)
    engine.runAndWait()