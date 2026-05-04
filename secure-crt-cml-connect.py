# $language = "python3"
# $interface = "1.0"

import json
import os

def Main():
    RESULT_PATH = "/home/rodzina/lab-scripts"
    ENV_FILE = "/home/rodzina/lab-scripts/cml_data.env"

    crt.Screen.Synchronous = True
    crt.Screen.IgnoreEscape = True

    with open(f'{RESULT_PATH}/nodes.json', 'r') as f:
        node_data = json.load(f)

    with open(ENV_FILE, 'r') as f:
        cml_data = f.read()
    cml_user = cml_data.split(",")[0]
    cml_pass = cml_data.split(",")[1]
    cml_host = cml_data.split(",")[2]

  # Display SecureCRT's version
    target_raw = crt.Dialog.Prompt("target node to connect", "Login", "",  False)
    target = target_raw.upper()
    if target not in node_data.keys():
        crt.Dialog.MessageBox(f"{target} not found on nodes.json file")
    else:    
        cmd = f"/SSH2 /L {cml_user} /PASSWORD {cml_pass} {cml_host}"
        objTab = crt.Session.ConnectInTab(cmd) 
        objTab.Caption = target
        objTab.Screen.WaitForString("consoles>")
        line = f"connect {node_data[target]}"
        objTab.Screen.Send(line + '\r' + '\r' + '\r' + '\r')   

Main()