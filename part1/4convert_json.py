import os
# set up tika environment
os.environ["TIKA_SERVER_JAR"] = "file:tika-server-1.25.jar"
import tika
# tika.initVM()
from tika import parser
from tika import unpack
import json
import sys


# load the preparsed json file from commandline
parsed_list =[]
with open('../json_doc/fradulent_emails.txt.json',encoding="utf8") as f:
    parsed_list = json.load(f)


# loop thru the list but skip the 1st element 
# since it is the metadata for the combined json
string_parsed ={}
metadata_list = []
content_list = []
# X-TIKA:content contains the HTML format of the entire email(include metadata)
# parsed again here
for i in range(1, len(parsed_list)):
    try:
        string_parsed ={}
        string_parsed = parser.from_buffer(parsed_list[i]['X-TIKA:content'])
        # since every email starts with 'From r  ' remove the element without this feature
        # the removed email is either a duplicate of the following email or some random stuff
        if 'MboxParser-from' in string_parsed['metadata'].keys():
            metadata_list.append(string_parsed["metadata"])
            content_list.append(string_parsed["content"])
        else:
            pass
        
        print('working on {}'.format(i), end='\r')
       
    except:
        pass
   
# Define a dictionary to store the parsed results
email_dict={}
email_dict['metadata'] = metadata_list
email_dict['content'] = content_list
#
with open("../json_doc/email_v5.json", "w") as outfile: 
    json.dump(email_dict, outfile) #write the list into a json file