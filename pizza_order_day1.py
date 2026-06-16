print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ").lower()
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ").lower()
extra_cheese = input("Do you want extra cheese? Y or N: ").lower()

total=0

if size=="s":
    total=15
    if pepperoni=="y":
        total +=2
    if extra_cheese=="y":
        total +=2
    print(f"your total bill ${total}")

elif size=="m":
    total=20
    if pepperoni=="y":
        total +=2
    if extra_cheese=="y":
        total +=2
    print(f"your total bill ${total}")
elif size=="l":
    total=25
    if pepperoni=="y":
        total +=2
    if extra_cheese=="y":
        total +=2
    print(f"your total bill ${total}")

print("-----Thanks for your purchase------")





