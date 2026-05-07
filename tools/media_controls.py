import pyautogui


def volume_up():

    pyautogui.press("volumeup")

    return "Volume increased."


def volume_down():

    pyautogui.press("volumedown")

    return "Volume decreased."


def mute_system():

    pyautogui.press("volumemute")

    return "System muted."


def unmute_system():

    pyautogui.press("volumemute")

    return "System unmuted."


def pause_music():

    pyautogui.press("playpause")

    return "Media paused."


def play_music():

    pyautogui.press("playpause")

    return "Playing media."


def next_song():

    pyautogui.press("nexttrack")

    return "Skipping track."


def previous_song():

    pyautogui.press("prevtrack")

    return "Playing previous track."