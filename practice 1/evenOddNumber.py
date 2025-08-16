#programme to find even and odd number
number=float(input('Please Input a Number: '))
# % is the sign to check remainder of the dividend solution
if(number%2==0):
    print("Entered Number Is Even")
if(number%2==1):
    print("Entered Number Is Odd")
#basically to check even or odd number you need to check remainder by dividing to 2
#if the remainder is 0 then it is even
#otherwise if remainder is 1 then its odd