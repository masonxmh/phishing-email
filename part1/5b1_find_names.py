#!/usr/bin/env python
# coding: utf-8

# In[1]:


import json
import re
import sys


# In[ ]:


input_file = sys.argv[1]


# In[2]:


f = open(input_file)  
data2 = json.load(f)  #get all emails


# In[8]:


import stanza
en_nlp = stanza.Pipeline('en')
j = 1218
name_dict = dict()
org_dict = dict()
gpe_dict = dict()
money_dict = dict()
product_dict = dict()
for i in data2['content'][1218:]:
    name_list = []
    org_list = []
    gpe_list = []
    money_list = []
    product_list = []
    en_doc = en_nlp(i)
    for ent in en_doc.ents:
        if ent.type == 'PERSON':
            name_list.append(ent.text)
        if ent.type == 'ORG':
            org_list.append(ent.text)
        if ent.type == 'GPE':
            gpe_list.append(ent.text)
        if ent.type == 'MONEY':
            money_list.append(ent.text)
        if ent.type == 'PRODUCT':
            product_list.append(ent.text)
    name_dict[j] = name_list
    org_dict[j] = org_list
    gpe_dict[j] = gpe_list
    money_dict[j] = money_list
    product_dict[j] = product_list

    j = j+1


# In[10]:


with open("names2.json", "w") as outfile:
    json.dump(name_dict, outfile) 
with open("org.json", "w") as outfile:
    json.dump(org_dict, outfile) 
with open("gpe.json", "w") as outfile:
    json.dump(gpe_dict, outfile) 
with open("money.json", "w") as outfile:
    json.dump(money_dict, outfile) 
with open("product.json", "w") as outfile:
    json.dump(product_dict, outfile) 


# In[ ]:





# In[ ]:




