import random
won=0
cnt=0
options=['rock','paper','scissor']  
while True:
    cnt+=1
    gues=input('enter rock/paper/scissor , or if you want to quit enter QUIT : ').lower()
    #gues human input
    comp_pk=random.randint(0,2)
    comp_pi=options[comp_pk]
    print('your guess is ',gues,'and computer guess is ',comp_pi)
    if gues.strip()=='quit': 
        print("game over")
        break
    elif gues.strip() not in options:
        print('invalid input') 
        break
    elif gues.strip()=='rock' and comp_pi=='scissors':
        print('you won')
        won+=1
        continue
    elif gues.strip()=='scissors' and comp_pi=='paper':
        print('you won')
        won+=1
        continue
    elif gues=='paper' and comp_pi=='rock':
        print('you won')
        won+=1
        continue
    else:
        print("you lost")
    

print("your score is: ",won,"out of",cnt)
print('-----------------------------------------------------------------------------------------------------------------------')