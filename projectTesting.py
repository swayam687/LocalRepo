'''
1 for snake
-1 for water
0 for gun

'''
import random
computer = random.choice([1,-1,0])
b = input("Enter your choice (s/w/g):").lower()

aDict = {"s":1,"w":-1,"g":0}
fuldict = {1:"Sanke" , -1:"Water" , 0:"Gun" } 

if b not in aDict:
    print("Invalid choice!")
    exit()
    
you = aDict[b]

print(f"You chose {fuldict[you]}\nComputer chose {fuldict[computer]}")

if(computer == you):
    print("Its a draw")

else:
    if(computer ==-1 and you ==1):
        print("YOu  Win ")
        
    elif(computer ==-1 and you ==0):
        print("You LOOse ")
        
    elif(computer ==1 and you ==-1):
        print("YOu loose ")

    elif(computer ==1 and you ==0):
        print("you WIn")

    elif(computer ==0 and you ==1):
        print("You LOOse ")

    elif(computer ==0 and you ==-1):
        print("YOU WIn")
        