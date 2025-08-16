number=float(input('Please Enter a number: '))
 #if statement logic starts here
if(number>=5 and number<=10):
    print('Your number is between 5 and 10')
#if(number!=5 and number>11 and number!=10 and number<4):
#above logic is not right although I am proud that I figured on my own
#following commented if statement does work as intended
#if(number!=5 and number>10 or number!=10 and number<5):
#following is easiest way to do it
if(number>5 or number<10):
    print('Your number is not between 5 and 10')
#if statement ends here