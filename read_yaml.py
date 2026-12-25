import yaml

with open("app.yaml", "r") as file:
    data = yaml.safe_load(file)

print("Resource kind:", data["kind"])
print("Resource name:", data["metadata"]["name"])
print("Replicas:", data["spec"]["replicas"])

for container in data["spec"]["template"]["spec"]["containers"]:
    print("Container name:", container["name"])
    print("Container image:", container["image"])
