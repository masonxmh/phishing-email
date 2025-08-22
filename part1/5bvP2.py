#### get the fraud ip location infomation and its attribute
# Attacker`s IP Unique Info Dictionary
import json
import sys
import re
import requests

file_input1 = sys.argv[1]
file_input2 = sys.argv[2]
file_output = sys.argv[3]


# load json file
with open(file_input1) as f:
    email = json.load(f)


#convert list items in dictionary values to string so 
for i in email['metadata']:
    for key,value in i.items():
        if type(value) == list:
            i[key] = ' '.join([str(elem) for elem in value]) 


# search for ip match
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

# load attack_ip_unique.json
with open(file_input2) as f:
    attack_unique_ip = json.load(f)



# append the ip location to a list
attack_ip_info_list = []

for i in ip_list:
    if i in attack_unique_ip.keys() and attack_unique_ip[i]['country_code'] != "Not found":
        attack_ip_info_list.append(attack_unique_ip[i])
    else:
        attack_ip_info_list.append("None")

# modify the empty info
temp_list = []
for i in attack_ip_info_list:
    search = ''
    if i == 'None':
        search = 'None'
    elif i['city'] == 'None':
        search = i['city']
    else:
        search = i['country_name']
    temp_list.append(search)



# needs to run lucene-geo-gazetteer -server in background
# loop thru content to get the attackers location information
# Then return the location and their attributes as a list of jsons
location_info_list = []
for j in temp_list:
    if j != 'None':
        try:
            res = requests.get('http://localhost:8765/api/search?s={}'.format(j), verify=False)
            location_info_list.append(json.loads(res.text.replace('\r\n','')))
        except requests.exceptions.ConnectionError:
            print('connection error')
    else:
        location_info_list.append('None')


# define a dict and dump the json file 
attack_location_info_dict = {}
attack_location_info_dict['attack_location_info_list'] = location_info_list

with open(file_output, "w") as outfile:  
    json.dump(attack_location_info_dict, outfile) 