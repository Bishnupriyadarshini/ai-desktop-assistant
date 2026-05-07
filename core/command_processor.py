def clean_command(command):

    if not command:
        return ""

    command = command.lower().strip()

    # Remove assistant wake words
    wake_words = [
        "assistant",
        "hey assistant",
        "ok assistant"
    ]

    for wake in wake_words:

        command = command.replace(
            wake,
            ""
        ).strip()

    # Remove filler phrases
    fillers = [
        "can you",
        "could you",
        "please",
        "would you",
        "help me",
        "for me"
    ]

    for filler in fillers:

        command = command.replace(
            filler,
            ""
        ).strip()

    # Normalize spaces
    command = " ".join(command.split())

    return command