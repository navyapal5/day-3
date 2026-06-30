
# multiple if use for multiple conditions and independent conditions
# means all conditions are checked 

# multiple if stmt.
bill = 0
height = int(input("What is your height?_"))
if height >= 140:
    print("Your can buy this ticket.")
    
    age = int(input("What is your age?_"))
    
    if age <= 12 :
        print("your ticket is $5(child)")
        bill +=5
    elif age <= 18 :
        print("your ticket payment is $8(Youth)")
        bill +=8
    else:
        print("your ticket payment is $12(adult)")
        bill += 12
        
    photo = (input("Do you want photo ?\nType yes /no for your answer__"))
    
    if photo == "yes":
        print("Add 3$ to the bill for photo_")
        bill += 3
    else:
        print ("No charge added.")
        
else:
    print("Your can not buy this ticket.")

print(f"Your total bill is {bill}$.\n") 
print("THANKYOU!!")   
    