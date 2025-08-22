# 5bx Part1
import json
import os
import requests
import sys

file_input = sys.argv[1]
 
file_output = sys.argv[2]


# use the unique_ip_json_list here
with open(file_input) as f:
    attack_unique_ip = json.load(f)

# get the information from the API
ip_unique_phisher_dict = {}
for key in attack_unique_ip.keys():
    
    url = 'https://api11.scamalytics.com//uscedu5/?ip=' + key + '&key=d46e9b98955a58fbbb8a30e55d05f776'
    res = requests.get(url)
    response = json.loads(res.text)
    ip_unique_phisher_dict[key] = response


# define a dict and dump the json file 
temp_dict={}
temp_dict['ip_unique_phisher_info'] = ip_unique_phisher_dict

with open(file_output, "w") as outfile:  
    json.dump(temp_dict, outfile)