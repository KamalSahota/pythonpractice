def inputgrades(numberofgrades):
    grades=[]
    for i in range(0,numberofgrades,1):
        grade=float(input('Please Enter Student Grade: '))
        grades.append(grade)
    return grades

def printgrades(grades2,numberofgrades,avrg,low,high):
    for i in range(0,numberofgrades,1):
        print('Your Grades are: ',grades2[i])
    print('Your Average is: ',avrg)
    print('Your Lowest grade is: ',low)
    print('Your Highest grade is: ',high)

def averagegrades(grades,numberofgrades):
    totalgrade=0
    for i in range(0,numberofgrades,1):
        totalgrade=totalgrade+grades[i]
    avrggrade=totalgrade/numberofgrades
    return avrggrade

def lowgrade(grades,numberofgrades):
    lowgrde=100
    for i in range(0,numberofgrades,1):
        if(lowgrde>grades[i]):
            lowgrde=grades[i]
    return lowgrde

def highgrade(grades,numberofgrades):
    highgrd=0
    for i in range(0,numberofgrades,1):
        if(highgrd<grades[i]):
            highgrd=grades[i]
    return highgrd 


numbergrades=int(input('Please Enter Number of Grades: '))
a=inputgrades(numbergrades)
c=averagegrades(a,numbergrades)
low=lowgrade(a,numbergrades)
high=highgrade(a,numbergrades)
printg=printgrades(a,numbergrades,c,low,high)




