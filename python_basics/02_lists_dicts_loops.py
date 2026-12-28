# lesson 2 : lists, dictionaries , if/else and loops
#run me with : python python_basics/02_lists_dicts_loops.py

#-------------------LIST : an ordered collect , written with [] -----------
fruits = ["apple","banana","mango"]
print(fruits[0])           #first item ->apple (counting starts at 0)
print(fruits[-1])           #last item ->mango
fruits.append("grape")     #add to the end
print(fruits,"has", len(fruits), "items")
print(fruits[1:3])        #a "slice": items 1 and 2 -> ['banana' , 'mango']

#------------ Dictionary: key -> value pairs, written with {} ------------
student= {"name": "ravi", "age": 21, "city": "pune"}
print(student["name"])                #look uo the key
student["age"]=22                     #chnage a value
student["course"] = "AI basics"       # add a new key
print(student)
print(student.get("phone", "no phone")) #.get() gives a default if the key is missing 

#----------- if/elif/else: make decisions--------
score = 72
if score >=90:
    print("grade a")
elif score >= 70:
    print("grade b")
else:
    print("keep practicing")
#note : the 4- space indent is ho python knows which lines belong to the if 
#------------------for loop: repeat for each item---------
for fruit in fruits:
    print("i like", fruit)

for number in range(1,6): # 1,2,3,4,5(stops before 6)
    print(number, "squared is ", number * number)

for key, value in student.items(): #loops through a dictionary 
    print(f"{key} -> {value}")

#enumerate() gives you a counter too
for position, fruit in enumerate(fruits, start=1):
    print(position, fruit)

#-------------while loop : repeat while something is true-----------
count = 3
while count > 0:
    print("countdown:", count)
    count = count - 1
print("lift off!")

#------------------list comprehension: build a listin one line--------------
squares= [n*n for n in range (1,6)]
print(squares)
longfruits = [f for f in fruits if len(f) > 5]
print(longfruits)  #['banana']
#a list of dictionaries : you will see this shape a lot in AI code 
messages= [ 
    {"role": "system", "content" : "you are helpful."},
    {"role": "user", "content" : "hi!"},
]
for message in messages:
    print(message["role"], "said:", message["content"])
