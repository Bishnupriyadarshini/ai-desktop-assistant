def split_actions(command):

    separators = [
        " and then ",
        " then ",
        " and "
    ]

    actions = [command]

    for separator in separators:

        temp = []

        for action in actions:

            parts = action.split(separator)

            for part in parts:

                cleaned = part.strip()

                if cleaned:
                    temp.append(cleaned)

        actions = temp

    return actions