# Attacker`s IP Unique Info Dictionary
import json
import sys
import re
import requests

file_input = sys.argv[1]
file_output = sys.argv[2]

# load json file
with open(file_input) as f:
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


# Since we need to visit an API for this part so we get the unique list
# to incrcrease the efficency 
ip_uniqe_list =[]
for i in ip_list:
    if i != 'None' and i not in ip_uniqe_list:
        
        ip_uniqe_list.append(i)
        


# This part takes more than 5 mins to run
ip_unique_dict = {}

for j in ip_uniqe_list:
    # print(j)
    try:

        url = "https://geolocation-db.com/json/"  + j + "&position=true"
        # print(url)
        res = requests.get(url)
        
        
        response = json.loads(res.text)
        ip_unique_dict[j] = response
        
    except:
        ip_unique_dict[j] = {}
    print('working on {}'.format(ip_uniqe_list.index(j)), end='\r')



# define a dict and dump the json file 
with open(file_output, "w") as outfile:  
    json.dump(ip_unique_dict, outfile) 