
# elif use for dependent conditions 
# means conditions checked one by one 

# nested if stmt./ elif 

height = int(input("What is your height?_"))
if height >= 140:
    print("Your can buy this ticket.")
    age = int(input("What is your age?_"))
    if age < 12 :
        print("your ticket is $5")
    elif age >= 12:
        print("your ticket payment is $8")
    elif age > 18:
        print("your ticket payment is $12")
else:
    print("Your can not buy this ticket.")
    
    