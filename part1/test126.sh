#!/bin/bash

# test
# echo "Hello World!"
DIR=/home/mason/AgePredictor/data/email_content_split/*.txt

for f in $DIR
do
	echo "Processing $f file..."
	bin/authorage AgePredict ./model/classify-unigram.bin ./model/regression-global.bin $f < $f
	bin/authorage AgePredict ./model/classify-unigram.bin ./model/regression-global.bin $f < $f 2>&1 | grep "Prediction" >> output/${f##*/}
	# take action on each file. $f store current file name
done
