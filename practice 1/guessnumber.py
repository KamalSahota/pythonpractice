value=55
maxvalue=100
j=0
tries=3

while(j<tries):
    number=int(input('Please Enter your number: '))
    if(number>value):
        print('Entered Value is high')
    if(number<value):
        print('entered value is low')
    if(number>maxvalue):
        print('Please input valid value and try again')
    if(number==value):
        print('your guess is correct')
        break
    j=j+1
    if(j==tries):
        print('Game Over Please Try again')




