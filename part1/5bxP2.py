# 5bx Part2
import json
import os
import requests
import sys

file_input1 = sys.argv[1]
file_input2 = sys.argv[2]
file_output = sys.argv[3]

# load email_v5.json file
with open(file_input1) as f:
    email = json.load(f)

#convert list items in dictionary values to string so 
for i in email['metadata']:
    for key,value in i.items():
        if type(value) == list:
            i[key] = ' '.join([str(elem) for elem in value]) 


# search for ip mathch
ip_list = []
regex = re.compile(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}')
for i in email['metadata']:
    
    temp_dict = dict((k, v.lower()) for k, v in i.items())
    ip = ''
    for value in temp_dict.values():
    
        matches = regex.finditer(value)
        idx =[]
        for match in matches:
            idx.append([match.start(), match.end()])
            ip = value[idx[0][0]:idx[0][1]]
    
    if len(ip) != 0:
        ip_list.append(ip)
    else: ip_list.append("None")

# load attack unique ip info dict
with open(file_input2) as f:
    attack_unique_ip_info = json.load(f)


# match the ip info to the original attach ip list
attack_ip_phisher_info_list = []
for i in ip_list:
    if i in attack_unique_ip_info.keys():
        attack_ip_phisher_info_list.append(attack_unique_ip_info[i])
    else:
        attack_ip_phisher_info_list.append({})


# define a dict and dump the json file 
temp_dict={}
temp_dict['attack_ip_phisher_info_list'] = attack_ip_phisher_info_list

with open(file_output, "w") as outfile:  
    json.dump(temp_dict, outfile)