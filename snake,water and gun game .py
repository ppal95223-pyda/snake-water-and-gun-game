# this is project no 1
# '''1 for snake 
# -1 for water
# 0 for gun'''
import random
computer = random.choice([-1,0,1])
youstr = input("Enter your choices: ")
youdic = {"s":1,"w":-1,"g":0}
reversedic = {1:"s",-1:"w",0:"g"}
you = youdic[youstr]
print(f"your choice {reversedic[you]} \n computer choice   {reversedic[computer]}")

if(computer==you):
    print("point is draw")
else:
    if(computer==1 and you==-1):
        print("you lose!")
    elif(computer==-1 and you==1):
        print("you win")   
    elif(computer==0 and you==1):
        print("you lose")  
    elif(computer==1 and you==0):
        print("you win")
    elif(computer==0 and you==-1):
        print("you lose") 
    elif(computer==-1 and you==0):
        print("you win")  
    else:
        print("something went wrong")                     
 
          
    

    
    
        
