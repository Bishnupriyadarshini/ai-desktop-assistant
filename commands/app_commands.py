from core.speak import speak

from tools.browser import (
    open_website,
    search_web,
    search_images,
    search_videos
)

from tools.system_apps import (
    open_system_app
)


def app_command(command):

    command = command.lower()

    # Open apps/websites
    if command.startswith("open "):

        target = command.replace(
            "open ",
            ""
        ).strip()

        # Try system apps/folders FIRST
        if open_system_app(target):

            speak(f"Opening {target}.")

            return True

        # Fallback to website
        open_website(target)

        speak(f"Opening {target}.")

        return True

    # Search web
    if command.startswith("search "):

        query = command.replace(
            "search ",
            ""
        ).strip()

        search_web(query)

        speak(f"Searching for {query}.")

        return True

    # Image search
    if "images of" in command:

        query = (
            command
            .replace("show", "")
            .replace("images of", "")
            .strip()
        )

        search_images(query)

        speak(
            f"Showing images of {query}."
        )

        return True

    # Video search
    if "videos of" in command:

        query = (
            command
            .replace("show", "")
            .replace("videos of", "")
            .strip()
        )

        search_videos(query)

        speak(
            f"Showing videos of {query}."
        )

        return True

    return False