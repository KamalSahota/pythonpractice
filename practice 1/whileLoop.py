inputGrade=int(input('Please input number of grades: '))
Grades=[]
j=0

while(j<inputGrade):
    grade=float(input('Please Enter the Grade: '))
    Grades.append(grade)
    j=j+1

j=0  

while(j<inputGrade):
    print(Grades[j])
    j=j+1


