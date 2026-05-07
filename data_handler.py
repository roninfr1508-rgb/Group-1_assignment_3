import json
import os
DATA_FILE = 'students.json'
def load_students():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, 'r',encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.decoder.JSONDecodeError:
            return []

def save_students(students):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        # indent=4 это пробелы(отступы)
        json.dump(students, f, indent=4, ensure_ascii=False)