#lesson 5 classes (objects) and handling errors
# run me with : python python_basics/05_classes_error.py

#a class is a blueprint. an object is one thing build from that blueprint.
class BankAccount:
    def __init__(self,owner: str,balance: float = 0):
        #__init__ runs when you create an object. "self" means " this object".
        self.owner = owner
        self.balance = balance 

    def deposite(self,amount: float):
        self.balance +=amount #same me : self.balance = self.balance + amount

    def withdraw(self, amount:float):
        if amount > self.balance:
            #"raise" creates an error on purpose
            raise ValueError(f"Not enough money : balance is {self. balance}")
        self.balance -= amount

    def __str__(self):
        #controles what print() shows for this objects
        return f"{self.owner}'s account : Rs {self.balance}"

account = BankAccount("Asha", 1000)
account.deposite(500)
print(account)

#try/except catches errors so your program does not crash 
try:
    account.withdraw(5000)
except ValueError as error:
    print("Could not withdraw:", error)

#Common errors you will meed
try:
    int("hello")
except ValueError:
    print("ValueError: 'hello' is not a number")

try:
    {"a": 1}["b"]
except KeyError as missing:
    print("KeyError: no key", missing)

try:
    open("file_that_does_not_exist.txt")
except FileNotFoundError:
    print("FileNotFoundError : check the file name and folder")

#finally always runs , error or not
try:
    result = 10/0
except ZeroDivisionError:
    print("You cannot divide by zero")
finally:
    print("Done with the division test")