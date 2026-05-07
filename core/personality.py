def format_response(text):

    if not text:
        return ""

    text = text.strip()

    lower = text.lower()

    # Opening apps/websites
    if lower.startswith("opening"):

        cleaned = text.replace(
            "for you",
            ""
        ).strip()

        return cleaned + "."

    # Searching
    if lower.startswith("searching"):

        return text + "."

    # Showing results
    if lower.startswith("showing"):

        return text

    # Screenshot confirmation
    if "screenshot" in lower:

        return "Screenshot captured."

    # Scrolling
    if "scrolling" in lower:

        return text + "."

    # Generic cleanup
    text = text.replace("  ", " ")

    # Capitalize properly
    text = text[0].upper() + text[1:]

    # Ensure punctuation
    if text[-1] not in [".", "!", "?"]:

        text += "."
        
    text = text.replace(
    "taskmanager",
    "Task Manager"
)

    return text