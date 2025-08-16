#to check whether number is even or odd and they are psoitive or not
number=float(input('Please Enter a Number: '))
remainder=number%2
#if(remainder==0 and number!=0 and number>0):
#above code does work but number!=0 is not needed
if(remainder==0 and number>0):
    print('Your Number is Even Positive')
if(remainder==1 and number>0):
    print('Your Number is Odd Positive')
#if(remainder==0 and number!=0 and number<0):
#same as above
if(remainder==0 and number<0):
    print('Your number is Even Negative')
if(remainder==1 and number<0):
    print('Your Number is Odd Negative')
if(number==0):
    print('Your number is zero')
#if statements end here
#feels good when you figure out on your own