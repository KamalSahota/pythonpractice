import json
class ExpenseTracker:
    def __init__(self):
        self.__expenses={}
        pass

    def welcome(self):
        print("Welcome to Kamal's Expense Tracker!")
        print("1. Add an expense")
        print("2. View all expenses")
        print("3. Show summary (total, average, max, min)")
        print("4. Remove an Expense.")
        print("5. To Load File.")
        print("6. To Save File")
        print("7. To remove File Data.")
        print("8. exit")

    def add_expense(self,name,amount):
        self.__expenses[name]=amount

    def remove_expense(self,name):
        if name in self.__expenses:
            del self.__expenses[name]
            return(f"Deleted Successfully.")

    def get_summary(self):
        total = sum(self.__expenses.values())
        avg = total / len(self.__expenses) if self.__expenses else 0
        max_price = max(self.__expenses.values())
        min_price = min(self.__expenses.values())
        for name,price in self.__expenses.items():
            if price == max_price:
                max_item = name
            if price == min_price:
                min_item = name
        return (f"Total is: {total} Average is: {avg} \nMost Expensive is: {max_item} - {max_price} Least Expensive is: {min_item} - {min_price}")
        
    
    def get_expenses(self):
        return self.__expenses.copy()

class FileExpenseTracker(ExpenseTracker):
    def __init__(self):
        super().__init__()

    def loadfile(self):
        try:
            with open("expenses.json", "r") as file:
                self._ExpenseTracker__expenses = json.load(file)
                print("Expenses loaded successfully.")
        except FileNotFoundError:
            print("No saved file found.")

    def filesave(self):
        with open("expenses.json", "w") as file:
            json.dump(self._ExpenseTracker__expenses, file)
        print("Expenses saved to expenses.json")

    def fileremove(self):
        with open("expenses.json","w") as file:
            json.dump("", file)
        print("Deleted Successfully.")
    
tracker=FileExpenseTracker()

while True:
    tracker.welcome()
    choice=int(input("Please input your Choice: "))
    
    if(choice==1):
        expenses=tracker.get_expenses()
        numofitems=int(input("Please tell me number of items: "))
        #variable yes is defined to skip duplicates
        yes="y"
        #Here's the main code starts that will store items     
        for i in range(numofitems):
            name=input("Please Enter the item name: ")
            #Here it checks for name whether it exists or not
            #and will replace it when y is given as input
            if name in expenses:
                replace=input("Item already exists replace it with new one then press Y. ")
                if(replace!=yes):
                    print("skipped")
                    continue
            #programme continues if no duplicate is found
            price=int(input("Please Enter the items price: "))
            #here its storing values to expenses
            tracker.add_expense(name,price)
                #expense_names.append(name)
                #expense_amounts.append(price)
            print("")

    elif(choice==2):
        expenses=tracker.get_expenses()
        for item, price in expenses.items():
            #print(item, "-", price)
            print(f"{item} - {price}")

    elif(choice==3):
        summary=tracker.get_summary()
        print(summary)

    elif(choice==4):
        expenses=tracker.get_expenses()
        if not expenses:
            print("No Expenses to remove") 
            tracker.welcome()
        name=input("Please Enter the name of item to be removed: ")
        if name in expenses:
            deletion=tracker.remove_expense()
            print(deletion)
        else:
            print("No item to be deleted.")
        
    elif(choice==5):
        tracker.loadfile()
    elif(choice==6):
        tracker.filesave()
    elif(choice==7):
        tracker.fileremove()
    else:
        print("Bye")
        break