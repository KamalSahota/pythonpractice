class ExpenseTracker:
    #defined an expense tracker class    
    #defined main initfunction stored self.expenses
    def __init__(self):
        self.expenses={}
                              

    #initializing welcome method that prints menu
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
        
    #intialized the addexpense method or function
    def add_expense(self):
        #asking for number of items to be stored in expenses
        numofitems=int(input("Please tell me number of items: "))
        #variable yes is defined to skip duplicates
        yes="y"
        #Here's the main code starts that will store items     
        for i in range(numofitems):
            name=input("Please Enter the item name: ")
            #Here it checks for name whether it exists or not
            #and will replace it when y is given as input
            if name in self.expenses:
                replace=input("Item already exists replace it with new one then press Y. ")
                if(replace!=yes):
                    print("skipped")
                    continue
            #programme continues if no duplicate is found
            price=int(input("Please Enter the items price: "))
            #here its storing values to expenses
            self.expenses[name]=price
                #expense_names.append(name)
                #expense_amounts.append(price)
            print("")
            pass

    #defined a viewexpenses method to view stored data    
    def view_expenses(self):
        for item, price in self.expenses.items():
            print(item, "-", price)

    #show summary method
    def showsummary(self):
        #if(len(expenses()==0)):
        #     print("no expenses to summarise yet")
        #else:
        if len(self.expenses) == 0:
            print("No expenses to summarize yet.")
            return
            
        total=sum(self.expenses.values())
        average=total/len(self.expenses.values())
        max_price = max(self.expenses.values())
        min_price = min(self.expenses.values())
        for name,price in self.expenses.items():
            if price == max_price:
                max_item = name
            if price == min_price:
                min_item = name
            
        print("Total Expenses is: ",total) 
        print("Average Expenses is: ",average)
        #print("Most Expensive is: ", max(expenses.values()))
        #print("Least Expensive is: ", min(expenses.values()))
        print("Most Expensive:", max_item, "-", max_price)
        print("Least Expensive:", min_item, "-", min_price)

    #to delete the data from expenses
    def removeexpense(self):
        if not self.expenses:
            print("No Expenses to remove") 
            return
        name=input("Please Enter the name of item to be removed: ")
        if name in self.expenses:
            del self.expenses[name]
            print("Expense deleted successfully.")
        else:
            print("No item to be deleted.")
class FileExpenseTracker(ExpenseTracker):
    def __init__(self):
        #self.tracker=tracker
        super().__init__()
                     

    def loadfile(self):
        try:
            with open("expensesdata.txt", "r") as file:
                for line in file:
                    load = line.strip()
                    item, price = load.split("-")
                    self.expenses[item] = int(price)
            print("Expenses loaded successfully.")
        except FileNotFoundError:
            print("No saved file found.")

    #to savefile
    def filesave(self):
        with open("expensesdata.txt", "w") as file:
            for item, price in self.expenses.items():
                file.write(f"{item}-{price}\n")
                print("Expenses saved successfully.")
                pass

    #to remove data
    def fileremove(self):
        file=open("expensesdata.txt","w")
        file.write("")
        file.close()

tracker=FileExpenseTracker()

while True:
    tracker.welcome()
    choice=int(input("Please input your Choice: "))
    
    if(choice==1):
        tracker.add_expense()
    elif(choice==2):
        tracker.view_expenses()
    elif(choice==3):
        tracker.showsummary()
    elif(choice==4):
        tracker.removeexpense()
    elif(choice==5):
        tracker.loadfile()
    elif(choice==6):
        tracker.filesave()
    elif(choice==7):
        tracker.fileremove()
    else:
        print("Bye")
        break
    