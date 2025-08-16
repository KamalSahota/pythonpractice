#expense_names = []
#expense_amounts = []
#replaced both with one expenses for dictionary 
def loadfile():
    file=open("expensesdata.txt","r")
    for line in file:
        load=line.strip()
        item,price=load.split("-")
        expenses[item]=int(price)

expenses={}
def welcome():
    print("Welcome to Kamal's Expense Tracker!")
    print("1. Add an expense")
    print("2. View all expenses")
    print("3. Show summary (total, average, max, min)")
    print("4. Exit")
    print("5. Remove an Expense.")
    print("6. To Load File.")
    print("7. To Save File")
    print("8. To remove File Data.")

def add_expense():
    numofitems=int(input("Please tell me number of items: "))
    yes="y"
        
    for i in range(numofitems):
        name=input("Please Enter the item name: ")
        if name in expenses:
            replace=input("Item already exists replace it with new one then press Y. ")
            if(replace!=yes):
                print("skipped")
                continue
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
        
    total=sum(expenses.values())
    average=total/len(expenses.values())
    max_price = max(expenses.values())
    min_price = min(expenses.values())
    for name,price in expenses.items():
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

def removeexpense():
    if not expenses:
        print("No Expenses to remove") 
        return
    name=input("Please Enter the name of item to be removed: ")
    if name in expenses:
        del expenses[name]
        print("Expense deleted successfully.")
    else:
         print("No item to be deleted.")

def filesave():
    for item, price in expenses.items():
        file=open("expensesdata.txt","a")
        #file.write()
        file.write(item)
        file.write("-")
        #pricesave=str(print)
        file.write(str(price))
        file.write("\n")
        file.close()

def fileremove():
    file=open("expensesdata.txt","w")
    file.write("")
    file.close()
             
while True:
    welcome()
    choice=int(input("Please input your Choice: "))
    
    if(choice==1):
         add_expense()
    elif(choice==6):
        loadfile()
    elif(choice==2):
        view_expenses()
    elif(choice==3):
        showsummary()
    elif(choice==5):
        removeexpense()
    elif(choice==7):
        filesave()
    elif(choice==8):
        fileremove()
    else:
        print("Bye")
        break
            


