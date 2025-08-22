# 5bvi Attacker Relationship
import json
import sys

file_input = sys.argv[1]
file_output = sys.argv[2]

# load json file
with open(file_input) as f:
    email = json.load(f)


# define key words of to search
met_online_relation = ['online', 'virtually', 'virtual', 'zoom']
friend_relation = ['friend', 'person I know']
in_person_relation = ['in person', 'meet', 'meeting', 'appointment']

attack_relationship_list = []

for x in email['content']:
    if any(i in x for i in met_online_relation):
        attack_relationship_list.append('met online')
    elif any(j in x for j in friend_relation):
        attack_relationship_list.append('friend of friend')
    elif any(k in x for k in in_person_relation):
        attack_relationship_list.append('in person')
    else:
        attack_relationship_list.append('unknown')

# define a dict and dump the json file 
attack_relationship_dict = {}
attack_relationship_dict['attack_relationship_list'] = attack_relationship_list

with open(file_output, "w") as outfile:  
    json.dump(attack_relationship_dict, outfile) 