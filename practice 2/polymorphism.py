#NOT CORRECT POLYMORPHISM
import json
class ExpenseLogger:
    def __init__(self):
        self.expenses={}
    
    def log(self,name,expenses):
        self.expenses[name]=int(expenses)
    
    def view(self):
        return self.expenses.copy()
    
class TextExpenseLogger(ExpenseLogger):
    def __init__(self):
        super().__init__()
    
    def log(self,name):
        try:
            with open("polymorphism.txt","w") as file:
                for data,amt in name.items():    
                    file.write(data)                    
                    file.write("")
                    file.write(str(amt))
                print("successful")
        except FileNotFoundError:
            print("error in text")

class JSONExpenseLogger(ExpenseLogger):
    def __init__(self):
        super().__init__()

    def log(self,name):
        try:
            with open("polymorphism.json","w") as file:
                json.dump(name,file)
                print("sucessful json")
        except FileNotFoundError:
            print("error in json")

tracker=ExpenseLogger()
add=tracker.log("cola","25")
expense=tracker.view()
loggers=(JSONExpenseLogger(),TextExpenseLogger())
for logger in loggers:
    logger.log(expense)
            


