import json

MEMORY_FILE = "data/memory.json"

def save_memory(key, value):
    with open(MEMORY_FILE, "r") as f:
        data = json.load(f)

    data[key] = value

    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=4)

def get_memory(key):
    with open(MEMORY_FILE, "r") as f:
        data = json.load(f)

    return data.get(key, None)