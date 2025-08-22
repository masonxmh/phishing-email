# 5b viii Attacker language style
# Random Capitaliztion

import json
import sys
import re

file_input = sys.argv[1]
file_output = sys.argv[2]

# load json files
with open(file_input) as f:
    email = json.load(f)


random_capitalization_ratio = []


# use the regular pression to check the upper case letter
for content in email['content']:
    
    mod_cont = content.replace('\n','')
    test_list = re.split(r' *[\.\?!][\'"\)\]]* *', mod_cont)
    
    counter_cap = 0
    counter_letter = 0
    
    for sentence in test_list:
        temp_sentence = re.sub(r'[\W+|_]', '', sentence)
        
        for letter in temp_sentence[1:]:
            counter_letter+=1
            
            if letter.isupper():
                counter_cap+=1
    
    random_capitalization_ratio.append(round(counter_cap/counter_letter,3))


# define a dict and dump the json file 
temp_dict={}
temp_dict['random_capitalization_ratio'] = random_capitalization_ratio

with open(file_output, "w") as outfile:  
    json.dump(temp_dict, outfile)   