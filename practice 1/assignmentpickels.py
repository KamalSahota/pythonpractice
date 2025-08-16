import pickle
studentnum=int(input('Please Enter Number of Students you have:'))
names=[]
average=[]


for i in range(0,studentnum,1):
    name=input('Please Enter Students Name: ')
    names.append(name)
    grade=float(input('Please Enter Students Grade '))
    average.append(grade)

with open('assignmentpickels.pkl','wb') as f:
    pickle.dump(names,f)
    pickle.dump(average,f)
    pickle.dump(studentnum,f)

with open('assignmentpickels.pkl','rb') as r:
    a=pickle.load(r)
    b=pickle.load(r)

print(a)
print(b)

enteredname=input('please enter student name: ')
for i in range(0,studentnum,1):
    if(enteredname==a[i]):
        print(a[i],'grades are',b[i])
   
