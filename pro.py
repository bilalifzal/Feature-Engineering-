import random
com=random.randint(1,100)

while True: 
    
    hum=int(input("Please guess your number"))
 
    if hum==com:
        print("congratulations you have won the game")
    elif hum>com:
        print("You have to guess  lower")
    elif hum<com:
        print("you have to go a much higher")


        
