# 5b iv Attacker offering(Money? Services?)

import json
import sys

file_input = sys.argv[1]
file_output = sys.argv[2]

# Load json file
with open(file_input) as f:
    email = json.load(f)

offering = []
# define key words
money_keywords = ['usd', '$', 'dollars', 'invest', 'us$']
for i in email['content']:
    ind = email['content'].index(i)
    
    for keyword in money_keywords:
        if keyword in i.lower():
            offering.append('Money')
            break
    if len(offering)-1 < ind:
        offering.append('Service')

#define a dict and dump the json file 
offer_dict = {}
offer_dict['offering_list'] = offering

with open(file_output, "w") as outfile:  
    json.dump(offer_dict, outfile)

