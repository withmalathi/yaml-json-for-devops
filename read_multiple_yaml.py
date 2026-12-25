import yaml

with open("multi-document.yaml", "r") as file:
    documents = yaml.safe_load_all(file)

    for document in documents:
        print(document)
