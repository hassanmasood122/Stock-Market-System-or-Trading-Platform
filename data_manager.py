import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_data(filename):
    try:
        filepath = os.path.join(BASE_DIR, filename)
        with open(filepath, 'r') as f:
            return json.load(f)
    except:
        return []

def save_data(filename, data):
    filepath = os.path.join(BASE_DIR, filename)
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=4)