import yaml

with open("wrong-indentation.yaml", "r") as file:
    data = yaml.safe_load(file)

print("Server protocol:", data.get("server", {}).get("protocol"))
print("Root protocol:", data.get("protocol"))
