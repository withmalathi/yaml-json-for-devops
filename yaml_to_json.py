import json
import yaml

with open("app.yaml", "r") as file:
    data = yaml.safe_load(file)

with open("app.json", "w") as file:
    json.dump(data, file, indent=2)

print("YAML converted to JSON successfully.")
