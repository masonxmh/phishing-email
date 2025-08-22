#!/usr/bin/env python
# coding: utf-8

# In[1]:


#pip install nameparser


# In[2]:


#pip install find-job-titles==0.7.0 # This is use to find job titles
#pip install stanza #This is Standford natural language processing package
#pip install nameparser
import sys

# In[2]:


from find_job_titles import FinderAcora
finder=FinderAcora()


# In[3]:


import json
import re


# In[4]:


from nameparser import HumanName
from nameparser.config import CONSTANTS
CONSTANTS.titles.remove('the','miss','ms','his','lady','mr','mrs','dr','mlle','sir','first','family','right','DR','mme','chief','her','madam','united','UK','Security')
CONSTANTS.titles.add('official','auditor','bank','manager','trust')
CONSTANTS.titles.remove('Right','group','computer','kingdom')


# In[5]:


input_file1 = sys.argv[1]
f = open(input_file1) 
# f = open('email_v5.json',)  
data = json.load(f)  #get all emails


# In[6]:


name_with_title_dict = dict() #store attacker names with titles


# In[7]:


#this block tries to find attacker names in metadata
#not all names are found in metadata, some emails do not have attacer names in metadata, 
#some do not have attacer names in emails
#even names are found, they may not be what we want

j = 0
for i in data['metadata']:
    try:
        name_with_title = i['Message:From-Name']
        name_with_title_dict[j] = name_with_title
    except:
        try:
            name_with_title = i['Author'][0].split("\"")[1]
            name_with_title_dict[j] = name_with_title
        except:
            try:
                name_with_title = i['Author'][0].split("\"")[0]
                name_with_title_dict[j] = name_with_title
            except:
                try:
                    name_with_title = i['creator'][0].split("\"")[1]
                    name_with_title_dict[j] = name_with_title
                except:
                    try:
                        name_with_title = i['creator'][0].split("\"")[0]
                        name_with_title_dict[j] = name_with_title
                    except:
                        pass
        

    j = j+1


# In[9]:


name_dict = dict() #This is the dictionary used to store attacker names


# In[10]:

input_file2 = sys.argv[2]
g = open(input_file2)
#g = open('names2.json',)  
name_dict= json.load(g) 


# The following cells find titles in metadata

# In[11]:


#r='[’!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~\n。！，]+'

title_list_all = dict()
for i in name_with_title_dict:
    title_list = []
    for j in name_dict[str(i)]:
        if j.lower() in name_with_title_dict[i].lower() and (len(name_with_title_dict[i])-len(j))<35 :
            title =name_with_title_dict[i].lower().replace(j.lower()+'.', '', 1).strip()
            title = title.replace(j.lower(), '', 1).strip()
            title = title.title()
            title=title.replace('Mrs.', '', 1).replace('MRS.', '', 1).strip()
            title=title.replace('Dr.', '', 1).replace('DR.', '', 1).strip()
            title=title.replace('Dr', '', 1).replace('DR', '', 1).strip()
            title=title.replace('Dr .', '', 1).replace('DR .', '', 1).strip()
            title =title.replace('Mrs', '', 1).replace('MRS', '', 1).strip()
            title =title.replace('mrs', '', 1).replace('mrs.', '', 1).strip()
            title =title.replace('Mr.', '', 1).replace('MR.', '', 1).strip()
            title =title.replace('Mr', '', 1).replace('MR', '', 1).strip()
            title =title.replace('mr', '', 1).replace('mr.', '', 1).strip()
            title =title.replace('MS.', '', 1).replace('Ms.', '', 1).strip()
            title =title.replace('MS', '', 1).replace('Ms', '', 1).strip()
            title =title.replace('MISS.', '', 1).replace('Miss.', '', 1).strip()
            title =title.replace('MISS', '', 1).replace('Miss', '', 1).strip()
            title = title.replace('FROM:', '', 1).replace('FROM', '', 1).strip()
            title = title.replace('From:', '', 1).replace('From', '', 1).strip()
            title = title.replace('from:', '', 1).replace('from', '', 1).strip()
            title = title.replace('Lady', '', 1).replace('lady', '', 1).strip()
            title = title.replace('Madam', '', 1).replace('madam', '', 1).strip()
            title = title.replace('Sir', '', 1).replace('sir', '', 1).strip()
            title = title.strip('&').strip().strip(',').strip().strip('.').strip()
            title_list.append(title)

    if title_list != []:
        title_str = min(title_list, key=len)
        if title_str != '' and len(title_str.strip())>1:
            title_list_all[i] = title_str


# In[13]:


title_list_all2 = dict()
for i in title_list_all:
    name=title_list_all[i].lower()
    if 'prince' in name:
        title_list_all2[i]='Prince'
    elif 'princess' in name:
        title_list_all2[i]='Princess'
    elif 'col' in name:
        title_list_all2[i]='Colonel'
    elif ('barrister' in name) or ('barr' in name):
        title_list_all2[i]='Barrister'
    elif 'chief' in name:
        title_list_all2[i]='Chief'
    elif ('prof' in name) or ('professor' in name):
        title_list_all2[i]='Professor'
    elif ('engr' in name) or ('engineer' in name):
        title_list_all2[i]='Engineer'
#     else:
#         title_list[i]=None


# In[ ]:





# The following cells find titles in content using find_job_title

# In[15]:


#This cell separates the content by block
job_title_dict = dict() #This dictionary is used to store job titles found
j = 0
for i in data['content']:
    content = i.strip().lower().title().split('\n')
    
    for line in content:  
        first_w = ''
        title_str = "AA"
        CH_A = False
        try: 
            first_w = re.sub(u"([^\u4e00-\u9fa5\u0030-\u0039\u0041-\u005a\u0061-\u007a])","",line.split()[0])
        except:
            pass
        try: 
            for item in name_with_title_dict[j].split():
                if item in line:
                    CH_A = True
        except:
            pass
        
                        
        if CH_A or ('I Am ' in line) or first_w == 'From':
            try:
                job_title = finder.findall(line) #Sometimes it can find job titles, sometimes it cannot.
                job_title_dict[j] = job_title       #The successful rate is around 0.35
                
            except:
                pass

    j = j+1


# In[17]:


#This cell separates the content by sentence


j = 0
for i in data['content']:
    content = i.strip().lower().title().split('.')
    
    for line in content:  
        first_w = ''
        title_str = "AA"
        CH_A = False
        try: 
            first_w = re.sub(u"([^\u4e00-\u9fa5\u0030-\u0039\u0041-\u005a\u0061-\u007a])","",line.split()[0])
        except:
            pass
        try: 
            for item in name_with_title_dict[j].split():
                if item in line:
                    CH_A = True
                    
        except:
            pass
        
                        
        if CH_A or ('I Am ' in line) or first_w == 'From':
            try:
                job_title = finder.findall(line) #Sometimes it can find job titles, sometimes it cannot.
                job_title_dict[j] = job_title      #The successful rate is around 0.28 
                                                    #and we combine these two
            except:
                pass

    j = j+1


# In[ ]:





# The following cells find titles in content using nameparser

# In[19]:


#This cell separates the content by line
job_title_dict2 = dict()
j = 0
for i in data['content']:
    content = i.strip().lower().title().split('\n')

    for line in content:  
        first_w = ''
        title_str = "AA"
        CH_A = False
        try: 
            first_w = re.sub(u"([^\u4e00-\u9fa5\u0030-\u0039\u0041-\u005a\u0061-\u007a])","",line.split()[0])
        except:
            pass
        try:
            for item in name_with_title_dict[j].split():
                if item in line:
                    CH_A = True

        except:
            pass
        
                        
        if CH_A or ('I Am ' in line) or first_w == 'From':
            name = HumanName(line)
            if name.title != '':
                job_title_dict2[j] = name.title
                


    j = j+1


# In[22]:


title_dict = dict()
for k in range(len(data['content'])):
    if k in title_list_all2:
        title_dict[k] = title_list_all2[k] 
    elif k in job_title_dict:
        if job_title_dict[k][0][2] != 'Partner':
            title_dict[k] = job_title_dict[k][0][2]
           
    else:
        content = data['content'][k].strip().lower().title()
        try:
            job_title = finder.findall(content) #Sometimes it can find job titles, sometimes it cannot.
            job_title_dict[k] = job_title
            if job_title_dict[k][0][2] != 'Partner':
                title_dict[k] = job_title_dict[k][0][2]
        except:
            try:
                title_dict[k] = job_title_dict2[k]
            except:
                pass


# In[23]:


len(title_dict)


# In[24]:


len(data['content'])


# The successful rate of finding titles is 0.685. Some emails may not contain a title, and some titles we find may not be accurate.

# In[ ]:


result_list = []


# In[ ]:


for i in range(len(data['content'])):
    if i not in title_dict:
        result_list.append('')
    elif i in title_dict:
        result_list.append(title_dict[i])


# In[ ]:


result_dict = dict()


# In[ ]:


result_dict['Attacker_Title'] = result_list


# In[81]:


with open("attacker_title4.json", "w") as outfile:
    json.dump(result_dict, outfile) #write the data into a json file


# In[ ]:





# In[ ]:




