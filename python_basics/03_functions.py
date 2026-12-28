#lesson 3 : functions
#run me with : python python_basics/03_functions.py

#a function is a reusable block of code."def" defines it.
def greet(name):
    """return a greeting . ( this text in trile quotes is a 'docstring.)"""
    return f"hello,{name}!"

print(greet("meera"))

#default values: used when you do not pass that argument 
def maketea(sugar=1, milk=True):
    milktea = "with milk" if milk else "without milk"
    return f"tea { milktea}, {sugar} spoon(s) of sugar"

print(maketea())
print(maketea(sugar=0,milk=False)) #"keyword arguments": name=value

#type hints(: str, -> int) describe what goes in and out .
#python does not enforce them, but they make code easier to read.
#mcp uses them to tell the ai what each tool expects!
def add(a: int,b: int ) -> int:
    return a+b

print(add(2,3))

#a function can return more than one value (as a "tuple")
def min_and_max(numbers: list[float]) -> tuple[float,float]:
    return min(numbers), max(numbers)

low, high = min_and_max([4,9,1,7])
print("lowest:", low , "highest: " , high)

#function can call other functions
def average(numbers: list[float]) -> float:
    return sum(numbers)/len (numbers)

def report(numbers: list[float]) -> str:
    low, high = min_and_max(numbers)
    return f"avg={average(numbers):.2f}, min={low}, max={high}" # .2f = 2 decimals

print(report([70, 85,90,64]))

#variables made inside a function stay inside it("scope")
def demo_scope():
    secret = 42
    return secret

print(demo_scope())
#print(secret) # <- would fail: secret only exists inside demo_scope