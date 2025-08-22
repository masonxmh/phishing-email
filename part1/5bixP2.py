# 5bix part 2 Age Prediction data cleaning
import json
import os
import codecs
import re
import sys

file_input = sys.argv[1]
file_output = sys.argv[2]

#load json files
with open(file_input) as f:
    email = json.load(f)

# Define output dir
outputDir = file_output
os.makedirs(outputDir)

content_list = []
i=0
for e in email['content']:
    m = re.sub('\n',' ', e)
    m = re.sub(' +',' ', m)
    m = m.lstrip(' +')
    m = m.rstrip(' +')
    sentence_list = []
    tokenizer = nltk.data.load('tokenizers/punkt/english.pickle')
    content_split = tokenizer.tokenize(m)
    for j in content_split:
        j=re.sub(r'[\W+]',' ', j)
        j = re.sub(' +',' ', j)
        j = j.lstrip(' +')
        j = j.rstrip(' +')
        if len(j) > 5:
            sentence_list.append('{}\n\n'.format(j))
    filename = outputDir + '/' +'{}'.format(i)+'.txt'
    i=i+1        
    with codecs.open(filename, 'w', 'utf-8') as out:
        for sentence in sentence_list:
            out.write(sentence)

