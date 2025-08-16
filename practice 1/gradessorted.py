numbergrades=int(input('Please input number of grades: '))
grades=[]
total=0
maxgrade=0
mingrade=100
sortgrade=[]

for i in range(0,numbergrades,1):
    grade=float(input('Please Enter Your Grades: '))
    grades.append(grade)

for i in range(0,numbergrades,1):
    total=total+grades[i]

average=total/numbergrades
print('Your average is: ',average)

for i in range(0,numbergrades,1):
    if(maxgrade<grades[i]):
        maxgrade=grades[i]


print('Your Highest Grade is: ',maxgrade)

for i in range(0,numbergrades,1):
    if(mingrade>grades[i]):
        mingrade=grades[i]
print('Your Lowest grade is: ',mingrade)

for i in range(0,numbergrades,1):
    maxgrade=maxgrade<grades[i]
    sortgrade.append(maxgrade)

for i in range(0,numbergrades,1):
    print(sortgrade)