import pygetwindow as gw
import pyautogui


def minimize_window():

    window = gw.getActiveWindow()

    if not window:

        return (
            "No active window found."
        )

    window.minimize()

    return "Window minimized."


def maximize_window():

    window = gw.getActiveWindow()

    if not window:

        return (
            "No active window found."
        )

    window.maximize()

    return "Window maximized."


def switch_window():

    pyautogui.hotkey(
        "alt",
        "tab"
    )

    return "Switched window."