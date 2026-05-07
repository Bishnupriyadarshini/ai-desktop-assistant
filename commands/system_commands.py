import os

from core.speak import speak

from tools.system import (
    get_time,
    get_date
)


def system_command(command):

    command = command.lower()

    # Time
    if "time" in command:

        now = get_time()

        speak(
            f"Right now it's {now}"
        )

        return True

    # Date
    if "date" in command:

        today = get_date()

        speak(
            f"Today's date is {today}"
        )

        return True

    # Task Manager
    if "task manager" in command:

        os.system("start taskmgr")

        speak("Opening Task Manager.")

        return True

    # Control Panel
    if "control panel" in command:

        os.system("control")

        speak("Opening Control Panel.")

        return True

    # Windows Settings
    if "settings" in command:

        os.system("start ms-settings:")

        speak("Opening Settings.")

        return True

    # Lock PC
    if "lock computer" in command \
    or "lock pc" in command:

        speak("Locking your computer.")

        os.system(
            "rundll32.exe user32.dll,"
            "LockWorkStation"
        )

        return True

    # Shutdown
    if "shutdown" in command:

        speak(
            "Shutting down the computer."
        )

        os.system("shutdown /s /t 5")

        return True

    # Restart
    if "restart computer" in command \
    or "restart pc" in command:

        speak(
            "Restarting the computer."
        )

        os.system("shutdown /r /t 5")

        return True

    return False