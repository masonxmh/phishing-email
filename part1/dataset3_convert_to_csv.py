#!/usr/bin/env python
# coding: utf-8

# In[3]:


import tika
tika.initVM()
from tika import parser
import json


# In[14]:


import re


# In[4]:


parsed_pdf = parser.from_file("overall-rankings-2020.pdf")


# In[5]:


data = parsed_pdf['content']


# In[38]:


rank_list = []
rank_list.append(['OverallRank',  'Country Name', 'Entrepreneurship','Adventure','Citizenship', 'Cultural Infuence', 'Heritage','Movers', 'Open for Business','Power', 'Quality of Life'])
for line in data.strip().split('\n'):
    if line[0:1].isdigit():
        new_list = re.findall(r"\d+\.?\d*",line)
        country = line.split()[1:-9]
        country_name =''
        for i in country:
            country_name = country_name+' '+i
        country_name = country_name.strip()
        if country_name != '':
            
            add_list = line.split()[0:1]+[country_name] + line.split()[-9:]
            rank_list.append(add_list)


# In[39]:


#rank_list


# In[40]:


import csv


# In[41]:


with open("countries_ranking.csv","w") as csvfile: 
    writer = csv.writer(csvfile)
    writer.writerows(rank_list)


# In[ ]:




