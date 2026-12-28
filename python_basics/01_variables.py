#Lesson 1 : variables , data types and printing 
#Run me with : python python_basics/01_variables.py

# a variable is a name that stores a value .

name = "Asha"          #str <text>
age = 25               #int <whole number>
height = 5.4           #float < decimal number 
is_learning = True     #bool (Ture or Flase)
nothing = None         # None (no value yet)

print ("hello" , name)
print(type(name), type(age), type(height), type(is_learning),type(nothing))
# f-strings put variables inside text . note the f before the quote.
print(f"{name} is {age} years old and {height} feet tall.")

#maths
a = 10
b = 3
print("a+b=", a+b)
print("a-b=", a-b)
print("a*b=", a*b)
print("a/b=", a/b)          #normal division gives a float : 3.333333...
print("a//b=",a//b)         # whole-number division: 3
print("a % b = ", a%b)      #remainder : 1
print("a**b=", a**b)        # power: 1000

#strings have handy build-in "methods" (functions atteached to a value)
sentence =" pythos is Fun   "
print(sentence.strip())             # remove spaces at both ends 
print(sentence.lower())             #all lower case
print(sentence.upper())             #all uppercase
print(sentence.replace("Fun", "Easy"))
print(len(sentence))             #number of charaters

#converting betwen types 
agetext =" 30"
agenumber = int(agetext)           # "30" -> 30
print(agenumber + 1)
print(str(99) + "bootles")         # 99 -> "99"

#getting input from the keyboard (uncomment the two lines below to try )
# your_name = input("what is your name?")
# print (f"nice to meet you, {your_name}!")