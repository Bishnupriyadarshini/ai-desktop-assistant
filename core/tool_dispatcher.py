from core import intent

from tools.browser import (
    open_website
)

from tools.search import (
    search_web,
    search_images,
    search_videos
)

from tools.files import (
    open_folder,
    create_note,
    take_screenshot
)

from tools.system import (
    get_time,
    get_date
)

from tools.system_apps import (
    open_system_app,
    close_system_app
)

from tools.media_controls import (
    volume_up,
    volume_down,
    mute_system,
    unmute_system,
    pause_music,
    play_music,
    next_song,
    previous_song
)

from tools.window_controls import (
    minimize_window,
    maximize_window,
    switch_window
)


def dispatch_tool(intent, command, mode=None):

    command = command.lower().strip()

    # =========================
    # WINDOW CONTROLS
    # =========================
    if "minimize window" in command:

        return minimize_window()

    if "maximize window" in command:

        return maximize_window()

    if "switch window" in command:

        return switch_window()

    # =========================
    # MEDIA CONTROLS
    # =========================
    if "volume up" in command:

        return volume_up()

    if "volume down" in command:

        return volume_down()

    if "mute" in command and "unmute" not in command:

        return mute_system()

    if "unmute" in command:

        return unmute_system()

    if "pause music" in command:

        return pause_music()

    if "play music" in command:

        return play_music()

    if "next song" in command:

        return next_song()

    if "previous song" in command:

        return previous_song()

    # =========================
    # CLOSE APPLICATIONS
    # =========================
    if command.startswith("close "):

        target = command.replace(
            "close ",
            ""
        ).strip()

        print(
            f"[CLOSE TARGET] -> {target}"
        )

        if close_system_app(target):

            return f"Closing {target}"

        return (
            f"I couldn't close "
            f"{target}"
        )

    # =========================
    # APP / SYSTEM APP ROUTING
    # =========================
    if intent == "app":

        if not command:

            return (
                "I couldn't understand "
                "what to open."
            )

        # Remove "open" keyword
        target = command.replace(
            "open ",
            ""
        ).strip()

        print(
            f"[DISPATCH TARGET] -> {target}"
        )

        # FIRST:
        # Try local system app
        if open_system_app(target):

            return f"Opening {target}"

        # SECOND:
        # Fallback to website
        open_website(target)

        return f"Opening {target}"

    # =========================
    # BROWSER SEARCH
    # =========================
    if intent == "browser":

        if mode == "images":

            search_images(command)

            return (
                f"Showing images of "
                f"{command}"
            )

        if mode == "videos":

            search_videos(command)

            return (
                f"Showing videos of "
                f"{command}"
            )

        search_web(command)

        return f"Searching for {command}"

    # =========================
    # FILE COMMANDS
    # =========================
    if intent == "file":

        if "downloads" in command:

            open_folder("downloads")

            return "Opening Downloads"

        if "desktop" in command:

            open_folder("desktop")

            return "Opening Desktop"

        if "documents" in command:

            open_folder("documents")

            return "Opening Documents"

        if "note" in command:

            create_note()

            return "Opening Notepad"

        if "screenshot" in command:

            filename = take_screenshot()

            return (
                f"Screenshot saved as "
                f"{filename}"
            )

    # =========================
    # SYSTEM COMMANDS
    # =========================
    if intent == "system":

        if "time" in command:

            return (
                f"Right now it's "
                f"{get_time()}"
            )

        if "date" in command:

            return (
                f"Today's date is "
                f"{get_date()}"
            )

    return None