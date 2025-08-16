class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age        
    
    def introduce(self):
        print(f"Hi, I'm {self.name} and I'm {self.age} years old.")

name=input("Please enter your name: ")
age=input("Please Enter your age: ")

mydetails=Person(name,age)
mydetails.introduce()