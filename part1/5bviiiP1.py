# 5b viii Attacker language style
# Misspelling (This will return the fraction of misspelling)
# This code may take more than 5 hours to run
import json
import sys
from spellchecker import SpellChecker


file_input = sys.argv[1]
file_output = sys.argv[2]

# load json file
with open(file_input) as f:
    email = json.load(f)

# correct the misspelling and calculate the fraction of miss spelling
spell = SpellChecker()
miss_spelling =[]
for content in email['content']:
    i=0
    for word in word_tokenize(content):
        if word.lower() != spell.correction(word).lower():
            i=i+1
    missSpelling = i/len(word_tokenize(content))
    miss_spelling.append(missSpelling)
    print('working on {}'.format(email['content'].index(content)), end='\r')


# define a dict and dump the json file 
temp_dict={}
temp_dict['miss_spelling'] = miss_spelling

with open(file_output, "w") as outfile:  
    json.dump(temp_dict, outfile)


