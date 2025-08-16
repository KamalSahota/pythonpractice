expense_names = []
expense_amounts = []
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
            expense_names.append(name)
            expense_amounts.append(price)
            print("")

def view_expenses():
    for i in range(len(expense_names)):
            print(expense_names[i], "-", expense_amounts[i])

def showsummary():
    total=0
    for i in range(len(expense_names)):
        total=total+expense_amounts[i]
    average=total/len(expense_names)
    print("Total Expenses is: ",total) 
    print("Average Expenses is: ",average)
    print("Most Expensive is: ", max(expense_amounts))
    print("Least Expensive is: ", min(expense_amounts))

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
            


