import webbrowser


def open_website(site):
    site = site.replace(" ", "")  # handle "stack overflow" → "stackoverflow"
    url = f"https://www.{site}.com"
    webbrowser.open(url)


def open_url(url):
    webbrowser.open(url)