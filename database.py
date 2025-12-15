import json
from config import DB_FILE_PATH

def read_todos():
    if not DB_FILE_PATH.exists():
        return []
    with open(DB_FILE_PATH, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def write_todos(todos):
    with open(DB_FILE_PATH, "w") as f:
        json.dump(todos, f, indent=4)
