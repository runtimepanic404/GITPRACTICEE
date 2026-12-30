#quiz game
sr=0
print("Welcome to the quiz game!")
optio=input("Enter the option you want to play ? ")
if optio.lower() != 'yes':
    quit()
else:
    print("Let's start the quiz!")
    q1=input("what dose CPU  stands for ? ") 
    if q1.lower() == "central processing unit":
        print("correct")
        sr+=1
    else:
        print("wrong")
    q2=input("what dose GPU  stands for ? ") 
    if q2.lower() == "graphics processing unit":
        print("correct")
        sr+=1
    else:
        print("wrong")
    q3=input("what dose RAM  stands for ? ") 
    if q3.lower() == "random access memory":
        print("correct")
        sr+=1
    else:
        print("wrong")
    q4=input("what dose ROM  stands for ? ") 
    if q4.lower() == "read reaonly memory":
        print("correct")
        sr+=1
    else:
        print("wrong")
    q5=input("what dose USB  stands for ? ")
    if q5.lower() == "universal serial bus":
        print("correct")
        sr+=1
    else:      
        print("wrong")
    print("Thanks for playing the quiz game!")
    print("u got: ",sr,"out of 5")
    print((sr/5)*100," % of questions correct")


