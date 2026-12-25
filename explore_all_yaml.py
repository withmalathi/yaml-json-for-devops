import yaml
from pathlib import Path

def explore(data, path=""):
    if isinstance(data, dict):
        for key, value in data.items():
            explore(value, f"{path}.{key}" if path else str(key))
    elif isinstance(data, list):
        for index, value in enumerate(data):
            explore(value, f"{path}.{index}")
    else:
        print(f"{path} = {data}")

files = sorted(
    list(Path(".").rglob("*.yaml")) +
    list(Path(".").rglob("*.yml"))
)

for filename in files:
    print(f"\n========== {filename} ==========")

    try:
        with filename.open() as file:
            documents = yaml.safe_load_all(file)

            for index, config in enumerate(documents, start=1):
                if config is None:
                    continue

                if len(files) > 0:
                    print(f"Document {index}:")
                explore(config)

    except Exception as error:
        print(f"ERROR: {error}")
