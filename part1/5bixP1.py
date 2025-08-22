import pandas as pd
import re
import nltk
import nltk.data
import codecs
import sys
# nltk.download('punkt')
# from numba import jit, cuda 
from sklearn.model_selection import train_test_split

file_input = sys.argv[1]
file_output1 = sys.argv[2]
file_output2 = sys.argv[3]

# load blog data in csv format
blog = pd.read_csv(file_input)

# cleaning the data remove extra white space and tokenize it
age_list = []

for i in blog.index:
    m = re.sub(' +', ' ', blog['text'][i])
    m = m.lstrip(' ')
    m = m.rstrip(' ')
    
    tokenizer = nltk.data.load('tokenizers/punkt/english.pickle')
    content_split = tokenizer.tokenize(m)
    for j in content_split:
        j=re.sub(r'[\W+]', ' ', j)
        if len(j) > 5:
            age_list.append('{}\t{}\n'.format(blog.age[i], j))

# convert list to data frame
df = pd.DataFrame(age_list,columns=['age'])
df[['age','text']] = df['age'].str.split('\t',expand=True)

# Split training and testing data
X = df[["text"]]
y = df["age"].values.reshape(-1, 1)

# Use train_test_split to create training and testing data

### BEGIN SOLUTION
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42)

# convert the y_train to a list
y_train_list = []
y_train_list = y_train.tolist()

# covert the X_train to a list
X_train_list =[]
X_train_list = list(X_train['text'])

# generate a training data list
i=0
train_list =[]
for x in X_train_list:
    y=y_train_list[i][0]
    i=i+1
    train_list.append('{}\t{}'.format(y, x))

# save the trainning data
with codecs.open(file_output1, 'w', 'utf-8') as out:
    for item in train_list:
        out.write(item)

# convert the y_test data to a list
y_test_list = []
y_test_list = y_test.tolist()

# convert the X_test data to a list
X_test_list =[]
X_test_list = list(X_test['text'])

# append test data list
i=0
test_list =[]
for x in X_test_list:
    y=y_test_list[i][0]
    i=i+1
    test_list.append('{}\t{}'.format(y, x))

# save the test data
with codecs.open(file_output2, 'w', 'utf-8') as out:
    for item in test_list:
        out.write(item)