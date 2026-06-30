# pizza deliveries 

bill=0
print("WELCOME TO PIZZA DELIVERIES!!")
size = input("what size you want ? s(small), m(medium), l(large):-\t")
pepporoni = input("Do you want pepporoni ? y/n:-\t")
extra_cheese = input("Do you want extra cheese? y/n:-\t")

if size == "s":
    print("you order small size pizza_")
    bill += 15
elif size == "m":
    print("You order medium size pizza_")
    bill += 20
elif size == "l":
    print("You order large size pizza_")  
    bill += 25
else:
    print("You choose wrong option!!")
    
if pepporoni == "y":
    print("You want to add pepporoni")
    if size == "s":
        bill += 2
    else:
        bill += 3
else:
    print("You do not choose pepporoni!!")
        
if extra_cheese == 'y':
    print("You add extra cheese")
    bill += 1
else:
    print("You do not choose extra cheese!!")
    
print(f"Your final bill is {bill}$")
print("THANKYOU!")
