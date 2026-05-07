import subprocess
import os


SYSTEM_APPS = {

    # Windows system tools
    "settings":
        "ms-settings:",

    "task manager":
        "taskmgr",

    "control panel":
        "control",

    "cmd":
        "cmd",

    "powershell":
        "powershell",

    "calculator":
        "calc",

    "paint":
        "mspaint",

    "notepad":
        "notepad",

    "file explorer":
        "explorer",

    "explorer":
        "explorer",

    # VS Code
    "vs code":
        r"C:\Users\USER\AppData\Local\Programs\Microsoft VS Code\Code.exe",

    "visual studio code":
        r"C:\Users\USER\AppData\Local\Programs\Microsoft VS Code\Code.exe",

    # Spotify
    "spotify":
        r"C:\Users\USER\AppData\Roaming\Spotify\Spotify.exe",

    # Chrome
    "chrome":
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",

    # Edge
    "edge":
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",

    # User folders
    "downloads":
        os.path.join(
            os.path.expanduser("~"),
            "Downloads"
        ),

    "documents":
        os.path.join(
            os.path.expanduser("~"),
            "Documents"
        ),

    "desktop":
        os.path.join(
            os.path.expanduser("~"),
            "Desktop"
        ),

    "pictures":
        os.path.join(
            os.path.expanduser("~"),
            "Pictures"
        ),

    "music":
        os.path.join(
            os.path.expanduser("~"),
            "Music"
        ),

    "videos":
        os.path.join(
            os.path.expanduser("~"),
            "Videos"
        )
}


APP_PROCESSES = {

    "chrome":
        "chrome.exe",

    "spotify":
        "spotify.exe",

    "vs code":
        "Code.exe",

    "visual studio code":
        "Code.exe",

    "edge":
        "msedge.exe",

    "notepad":
        "notepad.exe",

    "cmd":
        "cmd.exe",

    "calculator":
        "CalculatorApp.exe",

    "file explorer":
        "explorer.exe"
}


APP_ALIASES = {

    "vscode":
        "vs code",

    "visual studio":
        "vs code",

    "edge browser":
        "edge",

    "google chrome":
        "chrome",

    "file manager":
        "file explorer",

    "explorer":
        "file explorer",

    "calc":
        "calculator",

    "minimise":
        "minimize"
}


def resolve_alias(target):

    target = (
        target
        .lower()
        .strip()
    )

    return APP_ALIASES.get(
        target,
        target
    )


def open_system_app(target):

    target = (
        target
        .lower()
        .strip()
    )

    target = resolve_alias(target)

    print(
        f"[SYSTEM APP CHECK] -> {target}"
    )

    if target not in SYSTEM_APPS:

        print(
            f"[NOT FOUND] -> {target}"
        )

        return False

    app = SYSTEM_APPS[target]

    print(
        f"[OPENING] -> {app}"
    )

    try:

        # =========================
        # FOLDERS
        # =========================
        if os.path.isdir(app):

            os.startfile(app)

            return True

        # =========================
        # WINDOWS SHELL COMMANDS
        # =========================
        shell_commands = [
            "calc",
            "cmd",
            "taskmgr",
            "control",
            "powershell",
            "explorer"
        ]

        # Windows Settings
        if app.startswith("ms-settings:"):

            subprocess.Popen(
                f"start {app}",
                shell=True
            )

            return True

        # Native Windows tools
        if app in shell_commands:

            subprocess.Popen(
                app,
                shell=True
            )

            return True

        # =========================
        # EXECUTABLE FILES
        # =========================
        os.startfile(app)

        return True

    except Exception as e:

        print(
            f"[SYSTEM APP ERROR] -> {e}"
        )

        return False


def close_system_app(target):

    target = (
        target
        .lower()
        .strip()
    )

    target = resolve_alias(target)

    print(
        f"[CLOSE REQUEST] -> {target}"
    )

    if target not in APP_PROCESSES:

        print(
            f"[PROCESS NOT FOUND] -> {target}"
        )

        return False

    process = APP_PROCESSES[target]

    print(
        f"[KILLING PROCESS] -> {process}"
    )

    try:

        subprocess.Popen(
            f'taskkill /IM "{process}" /F',
            shell=True
        )

        return True

    except Exception as e:

        print(
            f"[CLOSE APP ERROR] -> {e}"
        )

        return False