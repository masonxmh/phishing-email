### 5b iii Date/Time
import json
import sys

file_input = sys.argv[1]
file_output1 = sys.argv[2]
file_output2 = sys.argv[3]


# load input file
with open(file_input) as f:
    email = json.load(f)

# search_local_time if did not find append None
local_time =[]
# Add local time to a list
for i in email['metadata']:
    try: 
        local_time.append(i['MboxParser-from'].lstrip('r '))
    except:
        local_time.append('None')

# search_UTC_time if there is none append None 
UTC_time =[]
for i in email['metadata']:
    
    try: 
        UTC_time.append(i['Creation-Date'])
    except:
        UTC_time.append('None')


#define a dict and dump the json file 
local_time_dict = {}
local_time_dict['local_time_list'] = local_time

with open(file_output1, "w") as outfile:  
    json.dump(local_time_dict, outfile)

#define a dict and dump the json file 
utc_time_dict = {}
utc_time_dict['utc_time_list'] = UTC_time

with open(file_output2, "w") as outfile:  
    json.dump(utc_time_dict, outfile)