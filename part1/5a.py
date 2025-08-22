#!/usr/bin/env python
# coding: utf-8

#pip install tika
#pip install install-jdk
#pip install https://github.com/explosion/spacy-models/releases/download/en_core_web_lg-3.0.0/en_core_web_lg-3.0.0.tar.gz
import spacy
nlp = spacy.load("en_core_web_lg")
from spacy.matcher import Matcher
import nltk
from tika import parser
import json
import re
import string
import pandas as pd
from sklearn.feature_extraction.stop_words import ENGLISH_STOP_WORDS
from nltk.stem import WordNetLemmatizer
wnl = WordNetLemmatizer()
from nltk import pos_tag
from nltk.corpus import wordnet as wn
nltk.download('stopwords')
nltk.download('punkt')
nltk.download(['averaged_perceptron_tagger',
               'universal_tagset',
               'wordnet'])


file=open('../json_doc/email_v5.json','r')
file=json.load(file)

contraction_mapping={"ain't": 'is not',
 "aren't": 'are not',
 "can't": 'cannot',
 "can't've": 'cannot have',
 "'cause": 'because',
 "could've": 'could have',
 "couldn't": 'could not',
 "couldn't've": 'could not have',
 "didn't": 'did not',
 "doesn't": 'does not',
 "don't": 'do not',
 "hadn't": 'had not',
 "hadn't've": 'had not have',
 "hasn't": 'has not',
 "haven't": 'have not',
 "he'd": 'he would',
 "he'd've": 'he would have',
 "he'll": 'he will',
 "he'll've": 'he he will have',
 "he's": 'he is',
 "how'd": 'how did',
 "how'd'y": 'how do you',
 "how'll": 'how will',
 "how's": 'how is',
 "I'd": 'I would',
 "I'd've": 'I would have',
 "I'll": 'I will',
 "I'll've": 'I will have',
 "I'm": 'I am',
 "I've": 'I have',
 "i'd": 'i would',
 "i'd've": 'i would have',
 "i'll": 'i will',
 "i'll've": 'i will have',
 "i'm": 'i am',
 "i've": 'i have',
 "isn't": 'is not',
 "it'd": 'it would',
 "it'd've": 'it would have',
 "it'll": 'it will',
 "it'll've": 'it will have',
 "it's": 'it is',
 "let's": 'let us',
 "ma'am": 'madam',
 "mayn't": 'may not',
 "might've": 'might have',
 "mightn't": 'might not',
 "mightn't've": 'might not have',
 "must've": 'must have',
 "mustn't": 'must not',
 "mustn't've": 'must not have',
 "needn't": 'need not',
 "needn't've": 'need not have',
 "o'clock": 'of the clock',
 "oughtn't": 'ought not',
 "oughtn't've": 'ought not have',
 "shan't": 'shall not',
 "sha'n't": 'shall not',
 "shan't've": 'shall not have',
 "she'd": 'she would',
 "she'd've": 'she would have',
 "she'll": 'she will',
 "she'll've": 'she will have',
 "she's": 'she is',
 "should've": 'should have',
 "shouldn't": 'should not',
 "shouldn't've": 'should not have',
 "so've": 'so have',
 "so's": 'so as',
 "that'd": 'that would',
 "that'd've": 'that would have',
 "that's": 'that is',
 "there'd": 'there would',
 "there'd've": 'there would have',
 "there's": 'there is',
 "they'd": 'they would',
 "they'd've": 'they would have',
 "they'll": 'they will',
 "they'll've": 'they will have',
 "they're": 'they are',
 "they've": 'they have',
 "to've": 'to have',
 "wasn't": 'was not',
 "we'd": 'we would',
 "we'd've": 'we would have',
 "we'll": 'we will',
 "we'll've": 'we will have',
 "we're": 'we are',
 "we've": 'we have',
 "weren't": 'were not',
 "what'll": 'what will',
 "what'll've": 'what will have',
 "what're": 'what are',
 "what's": 'what is',
 "what've": 'what have',
 "when's": 'when is',
 "when've": 'when have',
 "where'd": 'where did',
 "where's": 'where is',
 "where've": 'where have',
 "who'll": 'who will',
 "who'll've": 'who will have',
 "who's": 'who is',
 "who've": 'who have',
 "why's": 'why is',
 "why've": 'why have',
 "will've": 'will have',
 "won't": 'will not',
 "won't've": 'will not have',
 "would've": 'would have',
 "wouldn't": 'would not',
 "wouldn't've": 'would not have',
 "y'all": 'you all',
 "y'all'd": 'you all would',
 "y'all'd've": 'you all would have',
 "y'all're": 'you all are',
 "y'all've": 'you all have',
 "you'd": 'you would',
 "you'd've": 'you would have',
 "you'll": 'you will',
 "you'll've": 'you will have',
 "you're": 'you are',
 "you've": 'you have'}


def expand_contractions(text, contraction_mapping):
    contractions_pattern = re.compile('({})'.format('|'.join(contraction_mapping.keys())),
                                      flags=re.IGNORECASE | re.DOTALL)

    def expand_match(contraction):
        match = contraction.group(0)
        first_char = match[0]
        expanded_contraction = contraction_mapping.get(match)             if contraction_mapping.get(match)             else contraction_mapping.get(match.lower())
        return expanded_contraction

    expanded_text = contractions_pattern.sub(expand_match, text)
    expanded_text = re.sub("'", "", expanded_text)
    return expanded_text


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

# Tokenizing Text
def tokenize_text(text):
    tokens = nltk.word_tokenize(text)
    tokens = [token.strip() for token in tokens]
    return tokens

def keep_text_characters(text):
    filtered_tokens = []
    tokens = tokenize_text(text)
    for token in tokens:
        if re.search('[a-zA-Z]', token):
            filtered_tokens.append(token)
    filtered_text = ' '.join(filtered_tokens)
    return filtered_text


def remove_special_characters(text):
    tokens = tokenize_text(text)
    pattern = re.compile('[{}]'.format(re.escape(string.punctuation)))
    filtered_tokens = filter(None, [pattern.sub('', token) for token in tokens])
    filtered_text = ' '.join(filtered_tokens)
    return filtered_text

def get_term(text,tokenize=False):
    text = text.lower()
    text = expand_contractions(text, contraction_mapping)
    text = lemmatize_text(text)
    text = remove_special_characters(text)
    text = keep_text_characters(text)
    return text

#email_metadata=file['metadata'][0]
def reconnaissance(email_metadata):
    reconnaissance_list={}

    status=email_metadata['Message:Raw-Header:Status']
    if  status == 'RO' or status=='ROr':
        reconnaissance_list['reconnaissance']=1
    else:
        reconnaissance_list['reconnaissance']=0
    return(reconnaissance_list)


def social_engineering(email_content):
    social_eng_list={}
    
    doc=nlp(email_content)
    identity=0
    for ent in doc.ents:
        if ent.label_=='MONEY':
            identity=1
            social_eng_list['social engineering']=1
            break
    if identity==0:
        if re.search('\w+'+'[\$]'+'\w+',email_content):
            identity=1  
            social_eng_list['social engineering']=1
    if identity==0:
        keywords=['urgent','friend','need help','seek assistance','threat','threaten','money']
        text=get_term(email_content)
        text = remove_stopwords(text,ENGLISH_STOP_WORDS)
        for word in keywords:
            if re.search('\w+ ('+word+') \w+',text):
                identity=1
                social_eng_list['social engineering']=1
                break
    if identity==0:
        social_eng_list['social engineering']=0
    return social_eng_list

def malware(email_content):
    malware_list={}
    #initialize the matcher with the shared vocab
    matcher = Matcher(nlp.vocab)
    #add the pattern to the matcher
    pattern = [[{"LIKE_URL":True}]]
    matcher.add("url_pattern",pattern)
    #process the text
    doc = nlp(email_content)
    #call the matcher on the doc
    matches = matcher(doc)
    if matches !=[]: 
        malware_list['malware']=1
    else:
        malware_list['malware']=0
    return malware_list

def credential_phishing(email_content):
    cp_list={}
    identity=0
    keywords=['your \w+ telephone','your telephone','of birth','full name','bank account','banking account',
              'account number','SSN','social scurity']
    text=get_term(email_content)
    for word in keywords:
        if re.search('\w+ ('+word+') \w+',text):
            identity=1
            cp_list['credential_phishing']=1
            break
    if identity==0:
        cp_list['credential_phishing']=0
    return(cp_list)

attack_type=[]
for i in range(len(file['metadata'])):
    ident_type={}
    email_metadata=file['metadata'][i]
    email_content=file['content'][i]
    ident_type.update(reconnaissance(email_metadata))
    ident_type.update(social_engineering(email_content))
    ident_type.update(malware(email_content))
    ident_type.update(credential_phishing(email_content))
    attack_type.append(ident_type)

attack_type_list=[]


attack_type={'Attack Type':attack_type}

with open("../json_doc/5a/attacker_type.json", "w") as outfile:
    json.dump(attack_type, outfile)


#separate attack type into four json
r=[]
for i in range(len(attack_type['Attack Type'])):
    r.append(attack_type["Attack Type"][i]['reconnaissance'])
r={'Reconnaissance':r}
with open("../json_doc/5a/Reconnaissance.json", "w") as outfile:
    json.dump(r, outfile)

se=[]
for i in range(len(attack_type['Attack Type'])):
    se.append(attack_type["Attack Type"][i]['social engineering'])
se={'Social Engineering':se}
with open("../json_doc/5a/social_engineering.json", "w") as outfile:
    json.dump(se, outfile)


m=[]
for i in range(len(attack_type['Attack Type'])):
    m.append(attack_type["Attack Type"][i]['malware'])
m={'Malware':m}
with open("../json_doc/5a/malware.json", "w") as outfile:
    json.dump(m, outfile)


cp=[]
for i in range(len(attack_type['Attack Type'])):
    cp.append(attack_type["Attack Type"][i]['credential_phishing'])
cp={'Credential_Phishing':cp}
with open("../json_doc/5a/credential_phishing.json", "w") as outfile:
    json.dump(cp, outfile)


