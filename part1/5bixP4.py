# 5bix part 4 Age Prediction data cleaning
import json
import os
import codecs
import sys

file_input = sys.argv[1]
file_output = sys.argv[2]
# 
inputDir =  'file_input'
# i = 0
age_prediction_list = []
for i in range(len(email['metadata'])):
# for file in os.listdir(inputDir):

    file1 = open(inputDir+'/'+'{}.txt'.format(i), 'r')
    lines = file1.readlines()
    line_list = []
    for line in lines:
        line = line.replace('Prediction: ', '')
        line = line[:10]
#         print(float(line))
        line_list.append(float(line))
    #take the average and round to 3 decimal place
    age_prediction_list.append(round(sum(line_list)/len(line_list), 3))


# define a dict and dump the json file 
temp_dict={}
temp_dict['age_prediction_list'] = age_prediction_list

with open(file_output, "w") as outfile:  
    json.dump(temp_dict, outfile)