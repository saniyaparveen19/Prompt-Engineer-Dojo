#!/bin/bash

# Create a timestamp
TIMESTAMP=$(date +"%Y-%m-%d_%H-%M-%S")
OUTPUT_FILE="project_dump_$TIMESTAMP.txt"

echo "Dumping project files to $OUTPUT_FILE..."

echo "==========================================" >> $OUTPUT_FILE
echo "FILE: app.py" >> $OUTPUT_FILE
echo "==========================================" >> $OUTPUT_FILE
cat app.py >> $OUTPUT_FILE
echo -e "\n\n" >> $OUTPUT_FILE

echo "==========================================" >> $OUTPUT_FILE
echo "FILE: problem_generator.py" >> $OUTPUT_FILE
echo "==========================================" >> $OUTPUT_FILE
cat problem_generator.py >> $OUTPUT_FILE
echo -e "\n\n" >> $OUTPUT_FILE

echo "==========================================" >> $OUTPUT_FILE
echo "FILE: evaluator.py" >> $OUTPUT_FILE
echo "==========================================" >> $OUTPUT_FILE
cat evaluator.py >> $OUTPUT_FILE
echo -e "\n\n" >> $OUTPUT_FILE

echo "==========================================" >> $OUTPUT_FILE
echo "FILE: pro_writer.py" >> $OUTPUT_FILE
echo "==========================================" >> $OUTPUT_FILE
cat pro_writer.py >> $OUTPUT_FILE
echo -e "\n\n" >> $OUTPUT_FILE

echo "Done! Open $OUTPUT_FILE to see the code."