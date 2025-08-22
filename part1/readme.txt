Instructions:

Note:
The following order is based on the project guidline. If any code has issue and generates a wrong json file. You can find the pre-generated backup json files in json_doc directory/backup
I also provide my jupyter notebook version codes in backup folder, just in case anything does not work
#################################################################################################################################################################################
Tasks:
4. Start with converting the original dataset into JSON format, use tika-1.25-app.jar follow the instruction provide on "https://tika.apache.org/1.25/gettingstarted.html"

Step 1: preprocess the original fraudulent_emails.text dataset by using tika command line method:

By using java -jar tika-app-1.25.jar -J  -i <inputDir> -o <outputDir> (This is just for reference)
The generated json file name is fradulent_emails.txt.json, you can find it in json_doc directory.

Step 2: covert_json.py: This code takes care of the preparsed json file from command line and convert it email_v5.json automatically
email_v5.json is a file contains all splited email metadata and content

The required python libraries are:

tika1.24
json

run: python 4convert_json.py

It will generate a json file named 'email_v5.json' and store in json_doc directory
(Note: 1. this code is written for this specific dataset only so no input option
2. This code may take more than 5 minutes to run)


###############################################################################################################################################################################
5. Add and expand the dataset with the following features
a. Attack Type (aka ¡°Ask¡±) ¨C may contain more than one
i. Reconnaissance
ii. Social Engineering
iii. Malware
iv. Credential Phishing


It will generate four json files contain each of the attack type of each email. If output is 1, this means that this email satisfies as such attack type. If output is 0, this means that this email satisfies as such attack type.

The required python libraries are:
spacy
nltk
json
re
string
pandas
sklearn.feature)extraction.stop_words
WordNetLemmatizer
nltk.corpus 

run: python 5a.py 
My case: python  5a.py 

(Note: 1. you`d better not change any doc name and dir name, just in case future run fails. )fo

###############################################################################################################################################################################
b. Attacker Stylometrics
i. Attacker title (e.g., Prince, Colonel, Nonprofit worker)

The required python libraries are:

re
json
stanza
find-job-titles
nameparser

Step 1:       Get all names, organizations,money and product from email contents. It will output 4 files.
run: python 5bi_find_names.py <inputfile>
My case: python 5bii.py ../json_doc/email_v5.json
(Note this part will take 3 hours)

Step 2:       Find titles from emails. This will generate an output file called 'attacker_title4'.
run: python 5bi.py <inputfile1> <inputfile2>
My case: python 5bi.py ../json_doc/email_v5.json ../json_doc/5b/names2.json
(Note this part will take 3 minutes)

###############################################################################################################################################################################
ii. Urgency of the attack email (word strength, ¡°urgent¡±, ¡°now¡±)

It will generate a json file contains urgency value(y/n) for each email
The required python libraries are:

json

run: python 5bii.py <inputfile> <outputfile>
My case: python 5bii.py ../json_doc/email_v5.json ../json_doc/5b/urgency_list.json

(Note: 1. you`d better not change any doc name and dir name, just in case future run fails. 
2. you have to have both input and output files to run)
###############################################################################################################################################################################
iii. Date/time of the email attack
It will generate 2 json files contain localtime and utctime for each email
The required python libraries are:

json

run: python 5biii.py <inputfile> <outputfile1> <outputfile2>
My case: python 5biii.py ../json_doc/email_v5.json ../json_doc/5b/local_time_list_list.json ../json_doc/5b/utc_time_list.json

(Note: 1. you`d better not change any doc name and dir name, just in case future run fails. 
2. you have to have both input and output files to run)
###############################################################################################################################################################################
iv. Attacker offering (Money? Services?)
It will generate 1 json file contains localtime and utctime for each email
The required python libraries are:

json

run: python 5biv.py <inputfile> <outputfile>
My case: python 5biv.py ../json_doc/email_v5.json ../json_doc/5b/offer_list.json

(Note: 1. you`d better not change any doc name and dir name, just in case future run fails. 
2. you have to have both input and output files to run)
################################################################################################################################################################################
v. Attacker location
1. Resolve the location using the geoNames.txt dataset and
compare the location referenced of the attacker either in the
text, or via the Attacker¡¯s IP
2. Add relevant geoNames.txt features including information
about the locality


For this part, I split this part into two parts. Since I use the ip address of the attacker to address
the attacker`s location, therefore an API was invloved. In order to decrease the request from API to get the attacker
ip location. Part 1 will generate a list of unique IP location information(json format). Part 2 will match these location
to the original ip list.
(Note: In order to run part 2 you need to run part 1 first)

Part 1:
It will generate a unique IP information list in json format
The required python libraries are:

json
re
requests

run: python 5bvP1.py <inputfile> <outputfile>
My case: python 5biv.py ../json_doc/email_v5.json ../json_doc/5b/attack_ip_unique.json

Part 2:
Note: This part need to run lucene-geo-gazetteer -server in back ground !!!
Match the original IPs with the unique IP address, then send the location to the lucene-geo-gazetteer local REST API
to retrive the location information

The required python libraries are:

json
re
requests


run: python 5bvP2.py <inputfile1> <inputfile2> <outputfile>
My case: python 5bvP2.py ../json_doc/email_v5.json ../json_doc/5b/attack_ip_unique.json ../json_doc/5b/attack_location_info_list.json

##############################################################################################################################################################################
vi. Attacker relationship (how do they claim to know the victim, 1)
met online? 2) friend of a friend?, 3) met the victim in person
before)

The required python libraries are:

json


run: python 5bvi.py <inputfile> <outputfile>
My case: python 5bvi.py ../json_doc/email_v5.json ../json_doc/5b/attack_relationship_list.json

##############################################################################################################################################################################
vii. Attacker email sentiment
1. You will use the USC Data Science Sentiment analyzer
capability to perform this, see here:
https://github.com/USCDataScience/SentimentAnalysisParser

For this part, I dont think the USC sentiment analysis parser works
I use nltk library pretrained sentimentIntensityAnalyser instead.

The required python libraries are:

json
nltk

run: python 5bvii.py <inputfile> <outputfile>
My case: python 5bvii.py ../json_doc/email_v5.json ../json_doc/5b/attack_email_sentiment_list.json

###############################################################################################################################################################################
viii. Attacker language style
1. Many misspellings (test different thresholds)
Note: This part may take more than 5 hours to run !!!

The required python libraries are:

json
spellchecker

run: python 5bviiiP1.py <inputfile> <outputfile>
My case: python 5bviiiP1.py ../json_doc/email_v5.json ../json_doc/5b/miss_spelling.json

This part will take 8 hours to run
2. Random capitalization (test different thresholds)

The required python libraries are:

json
re

run: python 5bviiiP2.py <inputfile> <outputfile>
My case: python 5bviiiP2.py ../json_doc/email_v5.json ../json_doc/5b/random_capitalization_ratio_list.json

##############################################################################################################################################################################
ix. Attacker estimated age
1. You will use the USC Data Science AgePredictor, here:
https://github.com/USCDataScience/AgePredictor

This part includes four parts:

Part 1: Training data preprocessing(blog data) This one does not revelant to the email dataset which you can skip
Note: this part is preprocessing the training data for AgeClassifyTrainer model !!!

The required python libraries are:

pandas
re
nltk
codecs
sklearn

models:
tokenizers/punkt/english.pickle

run: python 5bixP1.py <inputfile> <outputfile1> <outputfile2>
My case: python 5bixP1.py ../data/blogtext.csv ../data/blog_processed_train.txt ../data/blog_processed_test.txt

Then:

Using 'https://github.com/USCDataScience/AgePredictor.git'

copy the training data to the path
In linux or mac zsh shell:
run: bin/authorage AgeClassifyTrainer -model model/en-ageClassify.bin -lang en -data data/blog_processed_train.txt -encoding UTF-8

Note: I attached the 'en-ageClassify.bin' model in the code dir


Part 2: Preprocess the email age prediction data
This part will conver the email content in to the required trainning format

The required python libraries are:

re
codecs

models:
tokenizers/punkt/english.pickle


run: python 5bixP2.py <inputfile> <outputDir>
My case: python 5bixP2.py ../json_doc/email_v5.json ../data/email_content_split

Part 3:

Transfer the output dir to linux or mac (in my case is linux)
perform the age prediction process:
1. Add the output dir from last step to linux system
2 .use the test126.sh : After changing the dir name and path do chmod + x test126.sh or chmod 777 test126.sh and then type ./test126.sh
3. The prediction process starts, need 23 hours at least
4. The output file will generate in linux, transfer the output data to data dir and then rename it as 'agePrediction_output' 

Note: This part takes 23 hours to run!!!
Part 4:
This part will process the results generated from age prediction tool
The required python libraries are:

re
codecs
json


run: python 5bixP4.py <inputDir> <outputFile>
My case: python 5bixP4.py ../data/agePrediction_output ../json_doc/5b/age_prediction_list.json
#####################################################################################################################################################################
x. Attacker IP known as Phisher?
1. See: https://scamalytics.com/ip as an example of how to
look this up
Part 1: This part will generate the unique IP phisher info
Note: This API has 5000 times limites

The required python libraries are:

json
requests

run: python 5bxP1.py <inputfile> <outputfile>
My case: python 5bxP1.py ../json_doc/5b/attack_ip_unique.json ../json_doc/5b/ip_unique_phisher_dict

Note: you can skip this part, since it requires API
Part 2:

run: python 5bxP2.py <inputfile1> <inputfile2> <outputfile>
My case: python 5bxP2.py ../json_doc/email_v5.json ../json_doc/5b/ip_unique_phisher_dict.json ../json_doc/5b/attack_ip_phisher_info_list.json
######################################################################################################################################################################
End of this part: Combine Features

The required python libraries are:

json

use jupyter notebook file "5_json_comebine_v2.ipynb"
run each cell and generate email_v5_feature_v2.json will store under data/json_coc
###############################################################################################################################################################################
6. Find following datasets and join those datasets into above dataset.
a. Occupational_Employment_Statistics.json
The required python libraries are:

pandas
numpy
json
request
nltk
nltk.stem
nltk.corpus
sklearn.feature_extraction.stop_words

run: python occupation_dataset.py 
My case: python  occupation_dataset.py


b. GDP.xlsx
The required python libraries are:

json
pandas
tika.parser
numpy
Csv
Scipy.stats
chi2_contingency 

File name:
6_GDP_and_some_analysis.ipynb

For necessary files locations:
GDP.xlsx : data/dataset2_GDP/GDP.xlsx
Email_v5_feature_v2.json : json_doc/final/email_v5_feature_v2.json
Email_v5_feature : data/dataset2_GDP/email_v5_feature.json

c. overall-rankings-2020.pdf
The required python libraries are:

json
re

Step 1:        This is to convert pdf datset into csv file
run: python dataset3.py 
My case: python dataset3.py
Step 2:        This will generate 4 json files, each represeting a feature
run: python countres_ranking.py 
My case: python countres_ranking.py


###############################################################################################################################################################################
7. Tika Similarity

Using 'https://github.com/chrismattmann/tika-similarity.git' 

Step 1:   similarity computing 
Note: we modified original python scripts, please run new versions stored under code folder
(Jaccard Similarity)
copy paste the code in code dir to tika-img-sim then run it.

python3 edit-value-similarity_v2.py --jsonDir features_final --outCSV edit_distance.csv
Cosine Distance Comparison:
python3 cosine_similarity_v2.py --jsonDir features_final --outCSV cosine_distance.csv
Edit Distance Comparison:
python3 jaccard_similarity_v2.py --jsonDir features_final --outCSV jaccard_similarity.csv

This part takes 15 minutes to run
These csv stores in data/4000x4000 already

This part will enerate 3 json files regarding different distance metrics, they are stored under data/output/
then copy paste to these data to my final folder.

Note: you can use the above method to generate 23x23 features using data/single_feature
then the output is in data/single_feature_csv

Step 2: D3 visualization 
use the csv from privious step
Note: we modified original python scripts, please run new versions stored under code folder
1. Cluster viz:         
Run:
Jaccard Similarity:
python edit-cosine-cluster_r.py --inputCSV data/4000x4000/jaccard_similarity.csv --cluster 2
Cosine Similarity:
python edit-cosine-cluster_r.py --inputCSV data/4000x4000/cosine_distance.csv --cluster 2
Edit Distance:
python edit-cosine-cluster_r.py --inputCSV data/4000x4000/edit_distance.csv --cluster 2

2. Circle Packing viz:
Run:
Jaccard Similarity:
python edit-cosine-circle-packing_r.py --inputCSV data/4000x4000/jaccard_similarity.csv --cluster 2
Cosine Similarity:
python edit-cosine-circle-packing_r.py --inputCSV data/4000x4000/cosine_distance.csv --cluster 2
Edit Distance:
python edit-cosine-circle-packing_r.py --inputCSV data/4000x4000/edit_distance.csv --cluster 2

Two kind of viz will enerate 3 same json files, they are stored under json_doc/clusters/

In order to see the actual image of clusters visualization, you might need to use python's simplehttpserver to open up a localhost in the directory and go to http://localhost:8000/circlepacking.html (if using default port) 

###############################################################################################################################################################################
8. Package those data and combine those into a TSV file and some features formats are changed.
The required python libraries are:

json
csv
pandas
datetime.date
calendar
Math

File name:
7_combine_files_to_tsv.ipynb

For necessary files locations:
email_v5_feature_v2.json : json_doc/final/email_v5_feature_v2.json
title_feature.json:  json_doc/6/dataset1_occupational/title_feature.json
GDP.json £º  json_doc/6/dataset2_GDP/GDP.json
ranking.json: json_doc/6/dataset2_GDP/ranking.json
Attacker_title_v4.json:  json_doc/6/dataset1_occupational/Attacker_title_v4.json
email_v5.json : json_doc/email_v5.json

The output tsv will be store under json_doc/final!!!


Note: The tsv files are final combine tsv. I made a copy and place it in the main folder already
