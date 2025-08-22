#!/usr/bin/env python
# coding: utf-8

import pandas as pd
import numpy as np
np.set_printoptions(precision=3)
import json
import requests
import nltk
from nltk import pos_tag
from nltk.stem import WordNetLemmatizer
wnl = WordNetLemmatizer()
from nltk.corpus import wordnet as wn
from sklearn.feature_extraction.stop_words import ENGLISH_STOP_WORDS
nltk.download('stopwords')

# Tokenizing Text
def tokenize_text(text):
    tokens = nltk.word_tokenize(text)
    tokens = [token.strip() for token in tokens]
    return tokens

# Annotate text tokens with POS tags (adj. verb. noun. adv.)
def pos_tag_text(text):
    def penn_to_wn_tags(pos_tag):
        if pos_tag.startswith('J'):
            return wn.ADJ
        elif pos_tag.startswith('V'):
            return wn.VERB
        elif pos_tag.startswith('N'):
            return wn.NOUN
        elif pos_tag.startswith('R'):
            return wn.ADV
        else:
            return None

    tagged_text = pos_tag(text)
    tagged_lower_text = [(word.lower(), penn_to_wn_tags(pos_tag))
                         for word, pos_tag in
                         tagged_text]
    return tagged_lower_text

# lemmatize text based on POS tags 
def lemmatize_text(text):
    text = tokenize_text(text)
    pos_tagged_text = pos_tag_text(text)
    wnl = WordNetLemmatizer()
    lemmatized_tokens = [wnl.lemmatize(word, pos_tag) if pos_tag
                         else word
                         for word, pos_tag in pos_tagged_text]
    lemmatized_text = ' '.join(lemmatized_tokens)
    return lemmatized_text

def remove_stopwords(text,stopword_list):
    tokens = tokenize_text(text)
    filtered_tokens = [token for token in tokens if token not in stopword_list]
    filtered_text = ' '.join(filtered_tokens)    
    return filtered_text

file=requests.get('https://data.ny.gov/api/views/gkgz-nw24/rows.json?accessType=DOWNLOAD')

data=json.loads(file.content)

data=pd.DataFrame(data['data']).loc[:,10:]
data = data.fillna(value=np.nan)

data.columns=[ "Area_Name","Standard_Occupational_Code", "Occupational_Title", "Employment","Mean_Wage", "Median_Wage","Entry_Wage","Experienced_Wage"]

data=data.dropna()
data=data.reset_index()

data.Occupational_Title=data.Occupational_Title.map(lambda x:lemmatize_text(x))
data.Occupational_Title=data.Occupational_Title.map(lambda x:remove_stopwords(x, ENGLISH_STOP_WORDS))

occupation=list(set(data['Occupational_Title']))

data.Mean_Wage=data.Mean_Wage.astype('float')
data.Entry_Wage=data.Entry_Wage.astype('float')
data.Experienced_Wage=data.Experienced_Wage.astype('float')
data.Employment=data.Employment.astype('float')

summary=pd.DataFrame()
a=0
for job in occupation:
    summary.loc[a,'job_title']=job
    df=data.loc[data.Occupational_Title==job]
    indx=df.index
    sum_wage=0
    sum_entry=0
    sum_exp=0
    for i in range(len(indx)):
        sum_wage=sum_wage+df.loc[df.index[i],'Mean_Wage']*df.loc[df.index[i],'Employment']
        sum_entry=sum_wage+df.loc[df.index[i],'Entry_Wage']*df.loc[df.index[i],'Employment']
        sum_exp=sum_wage+df.loc[df.index[i],'Experienced_Wage']*df.loc[df.index[i],'Employment']
    summary.loc[a,'employment']=sum(data.loc[data.Occupational_Title==job].Employment)
    summary.loc[a,'mean_wage']=sum_wage/summary.loc[a,'employment']
    summary.loc[a,'entry_wage']=sum_entry/summary.loc[a,'employment']
    summary.loc[a,'exp_wage']=sum_exp/summary.loc[a,'employment']
    
    a=a+1


at=open('../json_doc/6/dataset1_occupational/Attacker_title_v3.json','r')
at=json.load(at)

title=list(set(at['Attacker Title']))

for i in range(len(title)):
    try:
        title[i]=lemmatize_text(title[i]).lower()
        title[i]=remove_stopwords(title[i],ENGLISH_STOP_WORDS)
    except:
        print(i)
        pass
    
estimate_wage=pd.DataFrame()

title=set(title)

a=0
for i in title:
    
    if i in list(summary.job_title):
        print(i)
        estimate_wage.loc[a,'title']=i
        estimate_wage.loc[a,'estimate_wage']=float(summary.loc[summary.job_title==i,].mean_wage)
        estimate_wage.loc[a,'estimate_entry_wage']=float(summary.loc[summary.job_title==i,].entry_wage)
        estimate_wage.loc[a,'estimate_exp_wage']=float(summary.loc[summary.job_title==i,].exp_wage)
        estimate_wage.loc[a,'estimate_employment']=float(summary.loc[summary.job_title==i,].employment)
    else:
        estimate_wage.loc[a,'title']=i
        if i !=None:
            i_split=i.split()
            sum_wage=0
            sum_entry=0
            sum_exp=0
            sum_emply=0
            count=0
            for j in occupation:
                for k in i_split:
                    if k in j:
                        sum_wage=sum_wage+float(summary.loc[summary.job_title==j,].mean_wage)
                        sum_entry=sum_entry+float(summary.loc[summary.job_title==j,].entry_wage)
                        sum_exp=sum_exp+float(summary.loc[summary.job_title==j,].exp_wage)
                        sum_emply=sum_emply+float(summary.loc[summary.job_title==j,].employment)
                        count=count+1
                        break
        try:
            estimate_wage.loc[a,'estimate_employment']=sum_emply/count
            estimate_wage.loc[a,'estimate_wage']=sum_wage/count
            estimate_wage.loc[a,'estimate_entry_wage']=sum_entry/count
            estimate_wage.loc[a,'estimate_exp_wage']=sum_exp/count
            
        except:
            pass


    a=a+1

estimate_wage=estimate_wage.fillna(value=0)

population=sum(estimate_wage.estimate_employment)
estimate_wage['popularity']=(estimate_wage.estimate_employment/population)

estimate_wage['potential_increase']=(estimate_wage['estimate_exp_wage']-estimate_wage['estimate_entry_wage'])/estimate_wage['estimate_entry_wage']

feature=estimate_wage.loc[:,['title','estimate_wage','popularity','potential_increase']]

attack_title=at['Attacker Title']
a=0
for i in range(len(attack_title)) :
    if attack_title[i]!= None:
        attack_title[i]=lemmatize_text(attack_title[i])
        attack_title[i]=remove_stopwords(attack_title[i],ENGLISH_STOP_WORDS)
        i=i+1
attack_title 


title_feature=[]
for i in attack_title:
    temp={}
    if i == None:
        temp.update({'estimate wage':None})
        temp.update({'popularity':None})
        temp.update({'potential increase':None})
    else:
        row=feature.loc[feature.title==i]
        temp.update({'estimate wage':round(float(row.estimate_wage),3)})
        temp.update({'popularity':round(float(row.popularity),3)})
        temp.update({'potential increase':round(float(row.potential_increase),3)})
    title_feature.append(temp)


feature={'Title Feature':title_feature}


with open("../json_doc/6/dataset1_occupational/title_feature.json", "w") as outfile:
    json.dump(feature, outfile)



