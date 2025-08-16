grades=int(input('Please Enter Number of grades you want to enter '))
marks=[]
for num in range(0,grades,1):
    grade=int(input('Please Enter grade Value: '))
    marks.append(grade) #append is used to store value in array called marks from grade
for num in marks:
    print(num)

