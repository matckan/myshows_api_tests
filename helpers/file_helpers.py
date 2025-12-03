from pathlib import Path
import yaml

def load_sql(filename):
    path = Path(__file__).parent.parent / "data" / filename
    with open(path, encoding='utf-8') as file:
        return file.read()


def load_yaml(filename):
    path = Path(__file__).parent.parent / "schemas" / filename
    with path.open() as file:
        return yaml.safe_load(file)
