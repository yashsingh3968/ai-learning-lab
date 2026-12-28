""" lesson  4 reading and writing files (text,csv,json)
run me from the project folder with : python python_basics/04_files_json.py """

import csv      # "import" loads a module (a file of ready- made code )
import json
from pathlib import Path # path makes the file paths work on windows , mac and linux
#path (__file__).parent = thefolder this script lives in 
HERE = Path(__file__).parent 

#------------------------write and read a plain text file-----------------
notes_file = HERE/ "notes.txt"
with open(notes_file, "w", encoding="utf-8") as f:  #"w" = write (replaces the file)
    f.write("Line one\n")           #\n = new line
    f.write("Line two\n")

with open(notes_file, "r", encoding="utf-8") as f: #"r"= read
    text = f.read()
print("notes.txt contains:\n" + text)
# "with" closes the file for you automatically ,even if an error happens.

#----------------- read a csv file (comma separated values, like a mini spreadsheet)------------------
students = []
with open(HERE / "students.csv","r", encoding="utf-8") as f:
    reader = csv.DictReader(f) # each row becomes a dictionary
    for row in reader:
        row["score"] = int(row["score"])  #csv gives text, so convert to number
        students.append(row)

print("first student: ", students[0])

#work with the data : average score per subject 
totals = {} #subject -> lists of scores 
for s in students:
    totals.setdefault(s["subject"], []). append(s["score"])

summary = {}
for subject, scores in totals.items():
    summary[subject] = round(sum(scores)/len(scores), 1)
print("Average by subject:", summary)

#------------------write and read JSON (the format AI APIs use everywhere)---------
output_file = HERE / "summary.json"
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(summary,f,indent=2)         #python dict -> JSON file 
print ("saved", output_file.name)

with open(output_file, "r", encoding="utf-8") as f:
    loaded=json.load(f)  #JSON file -> Python dict
print("Loaded back:", loaded)

#json.dumps/ json.loads do the same with srings instead of files 
as_text =json.dumps({"model": "qwen2.5:1.5b" , "stream": False})
print("as JSON text:", as_text)
print("back to dict:", json.loads(as_text)["model"])
