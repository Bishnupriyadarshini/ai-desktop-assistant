import webbrowser


def search_web(query):
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)


def search_images(query):
    url = f"https://www.google.com/search?tbm=isch&q={query}"
    webbrowser.open(url)


def search_videos(query):
    url = f"https://www.youtube.com/results?search_query={query}"
    webbrowser.open(url)