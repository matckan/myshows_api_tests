from pathlib import Path

def load_sql(filename):
    path = Path(__file__).parent.parent / "data" / filename
    with open(path, encoding='utf-8') as file:
        return file.read()
