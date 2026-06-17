import random

print("Welcome to the dice roller")
dice=[1,2,3,4,5,6]
while True:
    user_choice=int(input("0 to exit 1 to roll: "))
    if user_choice==0:
        print("Thanks for using our dice roller")
        break
    elif user_choice==1:
        print(random.choice(dice))
    else:
        print("Invalid choice")

# it is a simple program that show how to use the random module in the python thier is an other method we can use the radient to print from 1 to 6 without the need of making set