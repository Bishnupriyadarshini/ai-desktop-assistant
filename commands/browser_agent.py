from selenium import webdriver

def start_browser():
    return webdriver.Chrome()

def speak(text):
    pass

def browser_command(command):

    command = command.lower().strip()

    # Only browser-specific commands allowed
    if not (
        command.startswith("search ") or
        command.startswith("youtube search ") or
        command.startswith("open first result") or
        command.startswith("scroll down") or
        command.startswith("scroll up") or
        command.startswith("go back")
    ):
        return False

    global driver
    driver = start_browser()

    # Google search
    if command.startswith("search "):
        query = command.replace("search ", "").strip()

        driver.get("https://www.google.com/search?q=" + query)
        speak(f"Searching for {query}")
        return True

    # YouTube search
    if command.startswith("youtube search "):
        query = command.replace("youtube search ", "").strip()

        driver.get("https://www.youtube.com/results?search_query=" + query)
        speak(f"Searching YouTube for {query}")
        return True

    # Scroll down
    if command.startswith("scroll down"):
        driver.execute_script("window.scrollBy(0,700)")
        speak("Scrolling down")
        return True

    # Scroll up
    if command.startswith("scroll up"):
        driver.execute_script("window.scrollBy(0,-700)")
        speak("Scrolling up")
        return True

    # Go back
    if command.startswith("go back"):
        driver.back()
        speak("Going back")
        return True

    return False