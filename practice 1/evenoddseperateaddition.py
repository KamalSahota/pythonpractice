num=1
even=0
odd=0
totalnum=10

for i in range(0,totalnum,1):
    if(num%2==0):
        even=even+num
    elif(num%2!=0):
        odd=odd+num
    else:
        print("error")
    num=num+1

print(even)
print(odd)