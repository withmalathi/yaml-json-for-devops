import json
import yaml

with open("servers.json", "r") as file:
    data = json.load(file)

with open("servers.yaml", "w") as file:
    yaml.safe_dump(data, file, sort_keys=False)

print("JSON converted to YAML successfully.")
