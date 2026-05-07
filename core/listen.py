import speech_recognition as sr

# Create ONCE (important)
recognizer = sr.Recognizer()
mic = sr.Microphone()


def listen():
    with mic as source:
        print("Mic active...")

        try:
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=5
            )

            print("Audio captured")

            text = recognizer.recognize_google(audio)

            print("You said:", text)

            return text.lower()

        except sr.WaitTimeoutError:
            print("No speech detected")
            return None

        except sr.UnknownValueError:
            print("Could not understand audio")
            return None

        except Exception as e:
            print("Listen error:", e)
            return None