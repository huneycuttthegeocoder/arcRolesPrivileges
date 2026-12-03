import requests
import json
import pandas as pd
from pathlib import Path

current_dir = Path(__file__).resolve(strict=True).parents[1]

connJson = json.load(open(str(current_dir) +"\\Script\\connInfo.json"))
connList = connJson["connections"]


for conn in connList:
    serverName = conn["ServerName"]
    tokeGen = conn["TokenGenURL"]
    dir = conn["DirURL"]
    username = conn["Username"]
    password = conn["Password"]

    client = "requestip"
    tokeDict = { 'username': username, 'password': password, 'client': client, 'f':'json' }
    tokePost = requests.post(url=tokeGen, data=tokeDict)
    tokeResp = json.loads(tokePost.text)
    token = tokeResp['token']

    roleurl = dir + "?f=json&token="+token
    rolePost = requests.post(url=roleurl)
    roleResp = json.loads(rolePost.text)
    print(roleResp)
    roles = roleResp['roles']


    columns = ['Role', 'Privilege']
    rolename = []
    priv = []
    for role in roles:
        roleId = role['id']
        # print(role['name'])
        # print(roleId)
        rolePrivURL = dir+"/"+roleId+"/privileges?f=json&token="+token
        rolePrivGet = requests.get(rolePrivURL)
        rolePrivResp = json.loads(rolePrivGet.text)
        print(rolePrivResp)
        for rp in rolePrivResp['privileges']:
            rolename.append(role['name'])
            priv.append(rp)
        
    df = pd.DataFrame(list(zip(rolename, priv)), columns=columns)
    df.to_csv(str(current_dir) + "\\Data\\"+serverName+"Roles.csv", index=False)