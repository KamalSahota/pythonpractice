#expense_names = []
#expense_amounts = []
#replaced both with one expenses for dictionary 
expenses={}
def welcome():
    print("Welcome to Kamal's Expense Tracker!")
    print("1. Add an expense")
    print("2. View all expenses")
    print("3. Show summary (total, average, max, min)")
    print("4. Exit")

def add_expense():
        numofitems=int(input("Please tell me number of items: "))
        for i in range(numofitems):
            name=input("Please Enter the item name: ")
            price=int(input("Please Enter the items price: "))
            expenses[name]=price
            #expense_names.append(name)
            #expense_amounts.append(price)
            print("")

def view_expenses():
    for item, price in expenses.items():
            print(item, "-", price)

def showsummary():
    #if(len(expenses()==0)):
    #     print("no expenses to summarise yet")
    #else:
    if len(expenses) == 0:
        print("No expenses to summarize yet.")
        return
    total=0
    for i in range(len(expenses)):
        total=sum(expenses.values())
    average=total/len(expenses.values())
    print("Total Expenses is: ",total) 
    print("Average Expenses is: ",average)
    print("Most Expensive is: ", max(expenses.values()))
    print("Least Expensive is: ", min(expenses.values()))

while True:
    welcome()
    choice=int(input("Please input your Choice: "))
    
    if(choice==1):
         add_expense()

    elif(choice==2):
        view_expenses()
    elif(choice==3):
        showsummary()
    else:
        print("Bye")
        break
            


