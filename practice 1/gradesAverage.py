inputgrades=int(input('Please Enter Number of grades to input: '))
grades=[]
result=0
for i in range(0,inputgrades,1):
    grade=float(input('Please Enter Grades: '))
    grades.append(grade)
   
#for i in range(0,1,1):
    #result=sum(grades)
    #another way to do it is following:
for i in range(0,inputgrades,1):
    result=result+grades[i]
    #print(result)
average=result/inputgrades
    #print(average)
print('Average of the class is: ',average)
#following loop is working but not needed
#for i in range(0,1,1):
    #print('Average of the class is: ',average)
