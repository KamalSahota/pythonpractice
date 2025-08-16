import json
import os
class main:
    def __init__(self):
        self.__todo=[]

    def welcome(self):
        print("Welcome to Kamal's to do list")
        print("1. Please enter 1 to view todo list.")
        print("2. Please enter 2 to add tasks to todo list.")
        print("3. Please enter 3 to remove task from todo list.")
        print("4. Please enter 4 to load saved file.")
        print("5. Please enter 5 to save file.")
        print("6. Please enter 6 to delete saved file.")
        print("7. Exit.")
        

    def add_todo(self,name):
        self.__todo.append(name)

    def view_todo(self):
        return self.__todo.copy()
    
    def remove_todo(self,name):
        #removed=[]
        #removed=name
        data=int(name)
        del self.__todo[data]
        return self.__todo.copy()
    
    def loadtodo(self,data):
        self.__todo=data

class FileSave(main):
    def __init__(self):
        super().__init__()

    def loadfile(self):
        try:
            with open("todolist.json","r") as file:
                data=json.load(file)
                self.loadtodo(data)
                print("File loaded successfully.")
        except:
            print("No file to load.")
    
    def savefile(self):
        try:
            with open("todolist.json","w") as file:
                data=self.view_todo()
                print(data)
                json.dump(data, file)
                print("file saved sucessfully.")
        except:
            print("error occured while saving data")

    def deletefile(self):
        try:
            os.remove("todolist.json")
            print("file deleted sucessfully.")
        except:
            print("error no file to delete.")

tracker=FileSave()

while True:
    tracker.welcome()
    choice=int(input("Please Enter Your Choice: "))
    if(choice==1):
        #todolist=[]
        todolist=tracker.view_todo()
        indexno=1
        for name in todolist:
            print(f"{indexno}. {name}")
            indexno=indexno+1

    elif(choice==2):
        num=int(input("Please Enter Number of tasks to be stored: "))
        for i in range(0,num):
            tasks=input("Please Enter tasks description: ")
            tracker.add_todo(tasks)

    elif(choice==3):
        todolist=tracker.view_todo()
        """
        delete=input("Please Enter the name you want to remove: ")
        if name in todolist:
            tracker.remove_todo(delete)
        else:
            print("Task not found!")
        """
        indexno=1
        for name in todolist:
            print(f"{indexno}. {name}")
            indexno+=1
        #for loop for manually displaying index numbernot used predifined     
        deleteindex=int(input("Please Enter the number of task you want to delete: "))
        delete=deleteindex-1
        #add a condition to check whether typed index exists or not using len
        data=tracker.remove_todo(delete)
        indexno2=1
        for name in data:
            print(f"{indexno}. {name}")
            indexno2+=1
            continue
        #above loop show data and will continue operation goes to start of whileloop

    elif(choice==4):
        tracker.loadfile()

    elif(choice==5):
        tracker.savefile()

    elif(choice==6):
        tracker.deletefile()        

    elif(choice==7):
        print("Bye\n ")
        break
    else:
        print("Please input valid option\n ")