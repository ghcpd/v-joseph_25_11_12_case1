import yaml

class Config:
    def __init__(self, path):
        with open(path) as f:
            data = yaml.safe_load(f)
        self.input_dir = data["input_dir"]
        self.db_path = data["database"]["path"]
