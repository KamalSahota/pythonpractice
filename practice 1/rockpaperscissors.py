import random
mylist=['rock','paper','scissor']
randomchoice=random.choice(mylist)
j=0
tries=5

while(j<tries):
    userchoice=input('please enter your choice as rock, paper, scissor ')
    if(randomchoice=='rock' and userchoice=='paper'):
        print('You have won')
        randomchoice=random.choice(mylist)
    elif(randomchoice=='paper' and userchoice=='rock'):
        print('You lost')
        
    elif(randomchoice=='paper'and userchoice=='scissor'):
        print('you have won')
        randomchoice=random.choice(mylist)
    elif(randomchoice=='scissor' and userchoice=='paper'):
        print('you lost')
        randomchoice=random.choice(mylist)
    elif(randomchoice=='scissor' and userchoice=='rock'):
        print('you have won ')
        randomchoice=random.choice(mylist)
    elif(randomchoice=='rock' and userchoice=='scissor'):
        print(' you lost ')
        randomchoice=random.choice(mylist)
    elif(randomchoice==userchoice):
        print('Its a tie try again')
        randomchoice=random.choice(mylist)
    

    
