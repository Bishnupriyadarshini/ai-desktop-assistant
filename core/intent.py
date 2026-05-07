from core.brain import ask_ai


def clean_text(command, words):

    for word in words:

        command = command.replace(
            word,
            ""
        )

    return " ".join(
        command.split()
    )


def classify_intent(command):

    command = (
        command
        .lower()
        .strip()
    )

    # =========================
    # FILE COMMANDS
    # =========================
    if any(
        x in command for x in [
            "screenshot",
            "downloads",
            "documents",
            "desktop"
        ]
    ):

        return f"file|{command}"

    # =========================
    # SYSTEM COMMANDS
    # =========================
    if any(
        x in command for x in [
            "time",
            "date",
            "settings",
            "task manager",
            "calculator",
            "control panel"
        ]
    ):

        return f"app|{command}"

    # =========================
    # IMAGE SEARCH
    # =========================
    if "images of" in command:

        cleaned = (
            command
            .replace("show", "")
            .replace("images of", "")
            .strip()
        )

        return f"browser|images|{cleaned}"

    # =========================
    # VIDEO SEARCH
    # =========================
    if "videos of" in command:

        cleaned = (
            command
            .replace("show", "")
            .replace("videos of", "")
            .strip()
        )

        return f"browser|videos|{cleaned}"

    # =========================
    # OPEN APPS / WEBSITES
    # =========================
    if command.startswith("open "):

        cleaned = clean_text(
            command,
            [
                "can you",
                "please",
                "for me",
                "open"
            ]
        )

        return f"app|{cleaned}"

    # =========================
    # SEARCH
    # =========================
    if (
        command.startswith("search ")
        or command.startswith("find ")
    ):

        cleaned = clean_text(
            command,
            [
                "search",
                "find"
            ]
        )

        return f"browser|web|{cleaned}"

    # =========================
    # AI FALLBACK
    # =========================
    return f"ai|{command}"