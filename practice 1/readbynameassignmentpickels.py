import pickle

with open('assignmentpickels.pkl','rb') as r:
    a=pickle.load(r)
    b=pickle.load(r)
    c=pickle.load(r)


while(1==1):
    enteredname=input('please enter student name: ')
    for i in range(0,c,1):
        if(enteredname==a[i]):
            print(a[i],'grades are',b[i])
    