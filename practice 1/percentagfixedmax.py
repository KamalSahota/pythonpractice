numberofsubjects=int(input('Please Enter Number of Total Subjects: '))
maxmarks=100*numberofsubjects
obtainedmarks=[]

for i in range(0,numberofsubjects,1):
    obtained=float(input('Please enter obtained marks one by one: '))
    obtainedmarks.append(obtained)

for i in range(0,1,1):
    totalmaxmarks=maxmarks
    totalobtainedmarks=sum(obtainedmarks)
    percentage=totalobtainedmarks/totalmaxmarks*100

for i in range(0,1,1):
    print('Your Percentage is: ',percentage)