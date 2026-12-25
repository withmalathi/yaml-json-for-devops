import sys
import yaml

def explore(data, path=""):
    if isinstance(data, dict):
        for key, value in data.items():
            explore(value, f"{path}.{key}" if path else str(key))
    elif isinstance(data, list):
        for index, value in enumerate(data):
            explore(value, f"{path}.{index}")
    else:
        print(f"{path} = {data}")

filename = sys.argv[1]

with open(filename) as file:
    config = yaml.safe_load(file)

explore(config)
