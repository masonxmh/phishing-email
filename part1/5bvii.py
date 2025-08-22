# 5bvii Attacker Sentiment Analysis
import json
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
import sys

file_input = sys.argv[1]
file_output = sys.argv[2]

# load json file
with open(file_input) as f:
    email = json.load(f)


# generate an attack sentiment list based on SentimentIntensityAnalyzer
attack_sentiment_list =[]
sia = SentimentIntensityAnalyzer()
for x in email['content']:
    attack_sentiment_list.append(sia.polarity_scores(x))
    print('working on {}'.format(email['content'].index(x)), end='\r')


# define a dict and dump the json file 
temp_dict={}
temp_dict['attack_sentiment_list'] =attack_sentiment_list

with open(file_output, "w") as outfile:  
    json.dump(temp_dict, outfile)