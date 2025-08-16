import random
value=random.randint(0,100)
j=0
tries=10
maxvalue=100

while(j<tries):
    number=int(input('Please Enter your number: '))
    if(number>value):
        print('Entered Value is high')
    if(number<value):
        print('entered value is low')
    elif(number>maxvalue):
        print('Please input valid value and try again')
    
    j=j+1
    if(j==tries):
        print('Game Over Please Try again')
    if(number==value):
        print('Voila you guessed in ',j, 'tries')
        break
