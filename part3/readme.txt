Note:
This file is divided into the following parts: Task 1 to 6.

Task 1 :

Step 1:  git clone https://github.com/Anthonyive/etllib install etlib, follow the instructions in github, use tsvtojson application to convert ‘tsv_v5.tsv’ to json format.
Step 2: command line:  tsvtojson -t tsv_v5.tsv -c header.csv -j tsv.json -s 1 -o object

Note: 
1. the tsv_v4.tsv is from assignment 2, since it does not have index column then use readtsv.ipynb to convert tsv_v4.tsv to tsv_v5.tsv to match the above application requirement
2. tsv.json is the generated json document, header.csv is the header file

#################################################################################################################################################################################
Task 2: 
Step 1: using terminal go to the doc directory and use “python -m http.server” to start the live server and go to localhost: 8000 to view all the web pages. You can start from team_azeotrope_landing.html which is the landing page.

Note: The data is extracted from tsv.json, so for each chart data, you can use readtsv.ipynb to see the detailed data selection.

#################################################################################################################################################################################
Task 3:
Uploading Method:
Step 1: Download elasticsearch and start it in the backend.
Step 2: Check localhost:9200 to see if elasticsearch is running in the backend
Step 3: curl -H "Content-Type: application/json" -XPOST 'localhost:9200/emaildata/_bulk?pretty' --data-binary @emaildata.json 
Where emaildata is index name,  emaildata.json is the file name
Use above command to upload emaildata.json to elasticsearch. 
Step 4:Use the similar method to upload other chart data one by one
Example:
curl -H "Content-Type: application/json" -XPOST 'localhost:9200/chart1/_bulk?pretty' --data-binary @chart1_line.json 

Note: the upload file has to use json line format detail input generation can find in p3.ipynb, the original file is in original folder, the output is the elasticsearch feed.
#################################################################################################################################################################################
Task 4:
Step 1: cd IMAGE_SPACE/imagespace_smqtk && ./smqtk_services.run_images.sh --docker-network deploy_imagespace-network --images /Users/DSCI550/HW3/Fake_faces
Step 2: cd IMAGE_SPACE/scripts/deploy && IMAGE_DIR=/Users/DSCI550/HW3/Fake_faces
 docker-compose up -d
Step 3: ./solr/import-images.sh deply_imagespace-solr_1 imagespace /Users/DSCI550/HW3/Fake_faces
Step 4: sh ./imagespace/enable-imagespace.sh




#################################################################################################################################################################################
Task 5:
Image Space Index:
Step 1: docker cp deply_imagespace-solr_1 /opt/solr/server/solr/mycores/imagespace /Users/DSCI550/HW3/solr-index_data

Elasticsearch Index:
Step 1: Follow instructions on https://github.com/elasticsearch-dump/elasticsearch-dump
Step 2: dump elastic search index from localhost
Example :
Method 1
Gzip directly:
elasticdump --input=http://127.0.0.1:9200/emaildata --output=$ | gzip> es_emaildata.json.gz 
Method 2
Download json file:
elasticdump --input=http://127.0.0.1:9200/chart5 --output=ec_chart5.json --type data


#################################################################################################################################################################################
Task 6:
Install MEMEX GeoParser and run it against our csv file
Step1: Follow steps from https://github.com/nasa-jpl-memex/GeoParser/wiki  (make sure Docker installed)
Step2: Open jupyter notebook and run Ingest EMAIL data.ipynb under source directory
Step3: Visit http://localhost:8000 on your browser


 

