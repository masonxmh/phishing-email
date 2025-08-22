### 5b ii Urgency of the attack email

import json
import sys

file_input = sys.argv[1]
file_output = sys.argv[2]


with open(file_input) as f:
    email = json.load(f)



urgency = []
# since the metadata contains list object
# convert list items in dictionary values to string
for i in email['metadata']:
    for key,value in i.items():
        if type(value) == list:
            i[key] = ' '.join([str(elem) for elem in value]) 

# search for keyword match
for i in email['metadata']:
    # change all values in metadata to lower
    temp_dict = dict((k, v.lower()) for k, v in i.items())
    ind = email['metadata'].index(i)
    #for metadata
    for value in temp_dict.values():
        if 'urgent' in value or 'now' in value:
            urgency.append('y')
            break 
    # if keyword not in metadata check the content instead
    if len(urgency)-1 < ind:
        if ' urgent ' in email['content'][ind] or ' now ' in email['content'][ind]:
            urgency.append('y')
        else: urgency.append('n')


#define a dict and dump the json file 
urgency_dict = {}
urgency_dict['urgency_list'] = urgency

with open(file_output, "w") as outfile:  
    json.dump(urgency_dict, outfile)