# YAML and JSON for DevOps — Hands-on Lab

This repository contains beginner-friendly hands-on exercises for understanding, reading, inspecting, converting and validating YAML and JSON configuration files.

The exercises use Linux commands, `jq`, Python, PyYAML, `yamllint` and Kubernetes `kubectl` commands.

The examples are intended for learning and practice. The Kubernetes demonstrations use dry-run commands and do not require deploying an application.

## 1. Clone the repository

Open your terminal and run:

```bash
git clone https://github.com/withmalathi/yaml-json-for-devops.git
cd yaml-json-for-devops
```

Check the files:

```bash
ls -l
```

## 2. Install the required tools

These instructions are for Ubuntu.

Update the package list:

```bash
sudo apt update
```

Install jq, yamllint and PyYAML:

```bash
sudo apt install -y jq yamllint python3-yaml
```

Check the installations:

```bash
python3 --version
python3 -c "import yaml; print(yaml.__version__)"
jq --version
yamllint --version
```

For the Kubernetes exercises, you also need `kubectl` and access to a running Kubernetes cluster.

Check:

```bash
kubectl version --client
kubectl get nodes
```

If you use Minikube:

```bash
minikube start
```

---

# Exercise 1 — Understand the JSON file

View the sample JSON file:

```bash
cat servers.json
```

The file contains a project name and three server records.

## Extract the project name

```bash
jq '.project' servers.json
```

Expected output:

```text
"demo-shop"
```

## Extract all server names

```bash
jq -r '.servers[].name' servers.json
```

Expected output:

```text
web-1
web-2
batch-1
```

## Find unhealthy servers

```bash
jq '.servers[] | select(.healthy == false)' servers.json
```

This displays the server record where the health status is `false`.

## Calculate the total CPU value

```bash
jq '[.servers[].cpu] | add' servers.json
```

Expected output:

```text
12
```

---

# Exercise 2 — Find JSON syntax errors

View the intentionally incorrect JSON file:

```bash
cat wrong.json
```

The file contains a missing comma between two properties.

## Validate using jq

```bash
jq . wrong.json
```

jq reports a parsing error because the JSON syntax is incorrect.

## Validate using Python

```bash
python3 -m json.tool wrong.json
```

Python also reports a JSON parsing error.

## Correct the JSON file

Open the file:

```bash
nano wrong.json
```

Replace its contents with:

```json
{
  "application": "cloud-demo",
  "region": "us-west-2"
}
```

Save the file and run:

```bash
jq . wrong.json
```

You can also check it with:

```bash
python3 -m json.tool wrong.json
```

Both commands should now display the formatted JSON.

---

# Exercise 3 — Read YAML using Python and PyYAML

View the sample YAML file:

```bash
cat app.yaml
```

Open the Python script:

```bash
cat read_yaml.py
```

The script uses PyYAML's `safe_load()` function to read the YAML file and access its values.

Run the script:

```bash
python3 read_yaml.py
```

Expected output:

```text
Resource kind: Deployment
Resource name: shop-web
Replicas: 3
Container name: web
Container image: nginx:1.27
Container name: sidecar
Container image: busybox:1.36
```

---

# Exercise 4 — Convert YAML into JSON

First, let's look at the YAML file that we already created.

**Run:**

```bash
cat app.yaml
```

We will read this file with PyYAML and write the same data into a new file called `app.json`.

Open the conversion script:

```bash
cat yaml_to_json.py
```

Run it:

```bash
python3 yaml_to_json.py
```

Expected message:

```text
YAML converted to JSON successfully.
```

View the generated JSON file:

```bash
cat app.json
```

The script reads `app.yaml` using PyYAML and writes the data into `app.json` using Python's built-in JSON module.

---

# Exercise 5 — Convert JSON into YAML

Now let's do the reverse.

We will read our existing `servers.json` file and create `servers.yaml`.

```bash
cat servers.json
```

Open the conversion script:

```bash
cat json_to_yaml.py
```

Run it:

```bash
python3 json_to_yaml.py
```

Expected message:

```text
JSON converted to YAML successfully.
```

View the generated YAML file:

```bash
cat servers.yaml
```

The script reads `servers.json` and writes the data into `servers.yaml`.

---

# Exercise 6 — Understand YAML indentation

View the sample file:

```bash
cat wrong-indentation.yaml
```

Open the Python script:

```bash
cat inspect_indent.py
```

Run it:

```bash
python3 inspect_indent.py
```

Expected output with the original file:

```text
Server protocol: None
Root protocol: https
```

The `protocol` key is currently at the root level.

## Correct the indentation

Open the file:

```bash
nano wrong-indentation.yaml
```

Change the relevant section to:

```yaml
server:
  port: 8080
  protocol: https
```

Make sure `protocol` is indented under `server`.

Run the Python script again:

```bash
python3 inspect_indent.py
```

Expected output:

```text
Server protocol: https
Root protocol: None
```

The Python script is unchanged. Only the YAML indentation has changed.

---

# Exercise 7 — Identify tabs in YAML

View the sample file:

```bash
cat tab-error.yaml
```

To reveal hidden characters, run:

```bash
cat -A tab-error.yaml
```

The output contains:

```text
^I
```

This represents a tab character.

The dollar sign (`$`) marks the end of a line.

## Try reading the file using PyYAML

```bash
python3 -c "import yaml; print(yaml.safe_load(open('tab-error.yaml')))"
```

The YAML parser reports an error because a tab character is being used for indentation.

## Re-create the tab example if needed

If the tab is not visible or has been replaced during editing, recreate the file using:

```bash
printf '%s\n' '---' 'application: cloud-demo' 'server:' $'\tport: 8080' > tab-error.yaml
```

Run:

```bash
cat -A tab-error.yaml
```

## Correct the file

Open it:

```bash
nano tab-error.yaml
```

Replace the content with:

```yaml
---
application: cloud-demo
server:
  port: 8080
```

Use two spaces before `port`.

Run:

```bash
cat -A tab-error.yaml
```

Then check it with Python:

```bash
python3 -c "import yaml; print(yaml.safe_load(open('tab-error.yaml')))"
```

Expected output:

```text
{'application': 'cloud-demo', 'server': {'port': 8080}}
```

---

# Exercise 8 — Understand YAML quotation marks and data types

View the file:

```bash
cat quotes.yaml
```

Read the YAML using PyYAML:

```bash
python3 -c "import yaml; print(yaml.safe_load(open('quotes.yaml')))"
```

The file contains:

```yaml
account_id: 00123
```

With the PyYAML version used in this lab, this unquoted value is interpreted as an integer using YAML 1.1-style resolution.

To preserve the leading zeros, quote the value.

Open the file:

```bash
nano quotes.yaml
```

Change it to:

```yaml
---
application: cloud-demo
account_id: "00123"
enabled: true
port: 8080
```

Run the Python command again:

```bash
python3 -c "import yaml; print(yaml.safe_load(open('quotes.yaml')))"
```

The account ID should now be read as a string.

---

# Exercise 9 — Read multiple YAML documents

View the file:

```bash
cat multi-document.yaml
```

Notice the three hyphens:

```yaml
---
```

They separate YAML documents.

Open the Python script:

```bash
cat read_multiple_yaml.py
```

Run it:

```bash
python3 read_multiple_yaml.py
```

The script uses:

```python
yaml.safe_load_all(file)
```

It then uses a `for` loop to process each document individually.

The output contains two separate Python dictionaries, one for each YAML document.

---

# Exercise 10 — Work with multiple Kubernetes resources in one YAML file

View the Kubernetes manifest:

```bash
cat kubernetes-multi.yaml
```

The file contains:

- A Kubernetes Deployment.
- A Kubernetes Service.

Both resources are separated by `---`.

Check that your cluster is accessible:

```bash
kubectl get nodes
```

Run a client-side dry run:

```bash
kubectl apply --dry-run=client -f kubernetes-multi.yaml
```

Expected output:

```text
deployment.apps/cloud-demo created (dry run)
service/cloud-demo-service created (dry run)
```

The resources are processed in dry-run mode. They are not created in the cluster by this command.

You can inspect the resources with:

```bash
kubectl get deployment cloud-demo
```
```bash
kubectl get service cloud-demo-service
```

If they do not already exist, Kubernetes will report `NotFound`. This is expected after a dry run.

---

# Exercise 11 — Find YAML and JSON files in a project

From the repository root, find JSON files:

```bash
find . -type f -name "*.json"
```

Find YAML files:

```bash
find . -type f \( -name "*.yaml" -o -name "*.yml" \)
```

Search for Kubernetes Deployment definitions:

```bash
grep -rn "kind: Deployment" --include="*.yaml" --include="*.yml" .
```

These commands are useful when exploring an unfamiliar project.

---

# Exercise 12 — Parsing, linting and Kubernetes validation

This exercise uses an intentionally incorrect Kubernetes Deployment.

View the file:

```bash
cat validation.yaml
```

The replica value is deliberately written as:

```yaml
replicas: three
```

Kubernetes expects this value to be an integer.

## Step 1 — Check YAML parsing

Run:

```bash
python3 -c "import yaml; print(yaml.safe_load(open('validation.yaml')))"
```

PyYAML can read the file because `three` is a valid YAML string.

Notice that the replica value is a string, not an integer.

## Step 2 — Check YAML formatting

Run:

```bash
yamllint validation.yaml
```

The original file may show a document-start warning.

Open the file:

```bash
nano validation.yaml
```

Add this marker at the beginning:

```yaml
---
```

Keep `replicas: three` unchanged.

Save and run:

```bash
yamllint validation.yaml
```

If there are no linting issues under the active rules, the command produces no output.

## Step 3 — Test with server-side dry run

Make sure your Kubernetes cluster is running and accessible.

Run:

```bash
kubectl apply --dry-run=server -f validation.yaml
```

The API server should reject the incorrect replica value because Kubernetes expects an integer.

## Step 4 — Test an incomplete Deployment

Open the file:

```bash
nano validation.yaml
```

Replace its content with:

```yaml
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: shop-web
spec:
  replicas: 3
```

Run:

```bash
kubectl apply --dry-run=server -f validation.yaml
```

The API server should report missing Deployment fields, including the selector, matching Pod template labels and container definition.

## Step 5 — Correct the Deployment

Open the file:

```bash
nano validation.yaml
```

Replace the content with:

```yaml
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: shop-web
spec:
  replicas: 3
  selector:
    matchLabels:
      app: shop
  template:
    metadata:
      labels:
        app: shop
    spec:
      containers:
        - name: web
          image: nginx:1.27
          ports:
            - containerPort: 80
```

Run:

```bash
kubectl apply --dry-run=server -f validation.yaml
```

Expected output:

```text
deployment.apps/shop-web created (server dry run)
```

The API server has accepted the proposed Deployment in dry-run mode. It has not saved the resource.

## Step 6 — Compare client-side and server-side dry runs

Change:

```yaml
replicas: 3
```

to:

```yaml
replicas: three
```

Run the client-side dry run:

```bash
kubectl apply --dry-run=client -f validation.yaml
```

In the lab environment used for this demonstration, client-side dry run processed this manifest without catching the incorrect replica type.

Now run:

```bash
kubectl apply --dry-run=server -f validation.yaml
```

The API server should reject the incorrect replica type.

Restore the correct value:

```yaml
replicas: 3
```

Run both commands again:

```bash
kubectl apply --dry-run=client -f validation.yaml
```

```bash
kubectl apply --dry-run=server -f validation.yaml
```

Both should now complete successfully in dry-run mode.

The exact behaviour of client-side checks can vary with kubectl versions and environment configuration.

## Step 7 — Confirm that the Deployment was not created

Run:

```bash
kubectl get deployment shop-web
```

If the Deployment did not exist before the exercise, Kubernetes should report:

```text
Error from server (NotFound): deployments.apps "shop-web" not found
```

This confirms that the dry-run commands did not create the Deployment.

---

# Important concepts to remember

| Check | What it tells us |
|---|---|
| Parsing | Can the YAML or JSON reader understand the file? |
| Linting | Does the file follow formatting and style rules? |
| Schema or platform validation | Does the configuration meet the requirements of the platform? |
| Dry run | Can we test a proposed operation without persisting the change? |

A file that passes parsing or linting does not automatically mean that Kubernetes or another application will accept it.

Choose the validation method based on the tool that will consume the configuration.

---

# Repository structure

Some files are generated when you run the conversion scripts. They may not be present in the repository before the exercises.

| File | Purpose |
|---|---|
| `servers.json` | Sample JSON server configuration |
| `wrong.json` | JSON syntax-error example |
| `app.yaml` | Sample Kubernetes Deployment |
| `read_yaml.py` | Reads YAML using PyYAML |
| `yaml_to_json.py` | Converts YAML to JSON |
| `json_to_yaml.py` | Converts JSON to YAML |
| `wrong-indentation.yaml` | Demonstrates YAML indentation |
| `inspect_indent.py` | Reads and inspects indentation structure |
| `tab-error.yaml` | Demonstrates a tab indentation error |
| `quotes.yaml` | Demonstrates quotation marks and data types |
| `multi-document.yaml` | Contains multiple YAML documents |
| `read_multiple_yaml.py` | Reads multiple YAML documents |
| `kubernetes-multi.yaml` | Contains a Deployment and Service |
| `validation.yaml` | Intentionally incorrect Kubernetes Deployment |

## Clean up

The exercises modify some sample files and generate output files.

If you want to return the tracked files to their original repository versions after practising, run:

```bash
git restore wrong.json wrong-indentation.yaml tab-error.yaml quotes.yaml validation.yaml
```

Remove generated files if they are no longer needed:

```bash
rm -f app.json servers.yaml
```

Only run these cleanup commands if you want to discard your practice edits.

---

## Learning resources

- GitHub repository: https://github.com/withmalathi/yaml-json-for-devops
- Hands-on blog: https://www.careerbytecode.in/byteblog/yaml-and-json-for-aws-cloud-engineers
- Original CareerByteCode Team article: https://www.careerbytecode.in/byteblog/yaml-and-json-for-cloud-engineers-read-any-config-file

Happy learning and happy exploring!
