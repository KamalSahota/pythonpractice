"""
Create a class SecureExpense with:

A private variable __expenses (a dictionary)

Methods:

add_expense(name, amount)

get_summary() → prints total

get_expenses() → returns a copy (not direct reference)
"""
class SecureExpense:
    def __init__(self):
        self.__expenses={}

    def add_expense(self,name, amount):
        self.__expenses[name]=amount

    
    def get_summary(self):
        total=sum(self.__expenses.values())
        print(f"Total is {total}")

    def get_expenses(self):
        return self.__expenses.copy()

tracker=SecureExpense()

user1=tracker.add_expense("Fanta",25)
user1=tracker.add_expense("Cola",35)

total=tracker.get_summary()

Expenses=tracker.get_expenses()
print(Expenses)



    

