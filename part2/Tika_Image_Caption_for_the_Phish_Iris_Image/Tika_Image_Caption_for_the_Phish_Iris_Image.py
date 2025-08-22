#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# Step 1. Run Docker
# git clone https://github.com/USCDataScience/tika-dockers.git && cd tika-dockers
# docker build -f Im2txtRestDockerfile -t uscdatascience/im2txt-rest-tika .
# docker run -p 8764:8764 -it uscdatascience/im2txt-rest-tika
#
# Step 2. Run tika server with the config.xml file
# java -jar tika-server-1.25.jar -c tika-config.xml


# In[ ]:


import tika
tika.initVM()
from tika import parser
import json
import os
import re


# In[ ]:


# Define caption generation function
def caption_generator(file):
    
    parsed = parser.from_file(file)
    caption = parsed['metadata']['CAPTION']
    caption = re.sub("[\(\[].*?[\)\]]", "", caption)
    caption = caption.rstrip(' ')
    
    return caption


# In[ ]:


# Define image generation function
def dict_generator(path, subdir):
    temp_dict={}
    i=0
    for i in range(200):
        filename = subdir.split('_')[0]+'_'+str(i)+'.png'
        temp_dict[filename]=caption_generator(path + filename)
        print('working on file :{}'.format(filename), end='\r')
        i+=1
    return temp_dict


# In[ ]:


# Define file path
INPUT_DATA_DIR = '../../new_attacks/Phish_Iris_image/'
subdir1 = 'adobe_samples'
subdir2 = 'yahoo_samples'
subdir3 = 'chase_samples'
subdir4 = 'paypal_samples'

path1 = INPUT_DATA_DIR + subdir1 + '/'
path2 = INPUT_DATA_DIR + subdir2 + '/'
path3 = INPUT_DATA_DIR + subdir3 + '/'
path4 = INPUT_DATA_DIR + subdir4 + '/'


# In[ ]:


adobe_dict = dict_generator(path1,subdir1)
with open("output/adobe.json", "w") as outfile: 
    json.dump(adobe_dict, outfile) #write the list into a json file


# In[ ]:


yahoo_dict = dict_generator(path2,subdir2)
with open("output/yahoo.json", "w") as outfile: 
    json.dump(yahoo_dict, outfile) #write the list into a json file


# In[ ]:


chase_dict = dict_generator(path3,subdir3)
with open("output/chase.json", "w") as outfile: 
    json.dump(chase_dict, outfile) #write the list into a json file


# In[ ]:


paypal_dict = dict_generator(path4,subdir4)
with open("output/paypal.json", "w") as outfile: 
    json.dump(paypal_dict, outfile) #write the list into a json file

