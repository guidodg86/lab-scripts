import requests
import os
import json

RESULT_PATH = "/home/rodzina/lab-scripts"


cml_user = os.environ.get('cml_user')
cml_data = os.environ.get('CML_USER_DATA')
cml_ip = os.environ.get('CML_IP')
base_cml = f'https://{cml_ip}/api/v0'

auth_data = dict(
    username = cml_user,
    password = cml_data
)

auth_endpoint = "/authenticate"
response = requests.post(base_cml + auth_endpoint, data = json.dumps(auth_data), verify=False)
token = response.json()

headers = {'accept': 'application/json',
           'Authorization': f'Bearer {token}'}

labs_endpoint = "/labs?show_all=true"
response = requests.get(base_cml + labs_endpoint, headers=headers, verify=False)
list_of_labs = response.json()

target_lab = "not_found"
for lab in list_of_labs:
    response = requests.get(f"{base_cml}/labs/{lab}", headers=headers, verify=False) 
    lab_data = response.json()
    if lab_data["state"] == "STARTED":
        target_lab = lab

response = requests.get(f"{base_cml}/labs/{target_lab}/nodes", headers=headers, verify=False)
lab_nodes = response.json()

node_results = {}
for node in lab_nodes:
    response = requests.get(f"{base_cml}/labs/{target_lab}/nodes/{node}", headers=headers, verify=False)
    node_data = response.json()
    if len(node_data["serial_consoles"]) > 0:
        node_results[node_data["label"]] = node_data["serial_consoles"][0]["console_key"]

with open(f'{RESULT_PATH}/nodes.json', 'w') as f:
    json.dump(node_results, f)

print("Nodes updated")


