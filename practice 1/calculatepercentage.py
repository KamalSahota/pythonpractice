numberofsubjects=int(input('Please Enter Number of Total Subjects: '))
maxmarks=[]
obtainedmarks=[]

for i in range(0,numberofsubjects,1):
    max=float(input('Please Enter Maximum marks for each subjects one by one: '))
    maxmarks.append(max)

for i in range(0,numberofsubjects,1):
    obtained=float(input('Please enter obtained marks one by one: '))
    obtainedmarks.append(obtained)

for i in range(0,1,1):
    totalmaxmarks=sum(maxmarks)
    totalobtainedmarks=sum(obtainedmarks)
    percentage=totalobtainedmarks/totalmaxmarks*100

for i in range(0,1,1):
    print('Your Percentage is: ',percentage)