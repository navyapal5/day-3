# treasure island 
print(''' _                                     _     _                 _ 
| |                                   (_)   | |               | |
| |_ _ __ ___  __ _ ___ _   _ _ __ ___ _ ___| | __ _ _ __   __| |
| __| '__/ _ \/ _` / __| | | | '__/ _ \ / __| |/ _` | '_ \ / _` |
| |_| | |  __/ (_| \__ \ |_| | | |  __/ \__ \ | (_| | | | | (_| |
 \__|_|  \___|\__,_|___/\__,_|_|  \___|_|___/_|\__,_|_| |_|\__,_|
                                                                 \n''')

print("WELCOME TO TEASURE ISLAND!")
print("Your mission is to find the treasure.")
print("YOu're at a cross road.\nWhere do you want to go?")
go = input("Typre 'left' or 'right' ?\n").lower()
if go == "left":
    print("You're come to a lake. There is an island in the middle of the lake.")
    print("\tType \"wait\" to wait for a boat. Type \"swim\" to across.")
    lake = input("swim or wait\n").lower()
    if lake == "swim":
        print("Game over!!\nYou are attacked by crocodile.")
    elif lake == "wait":
        print("you arrive at the island unharmed. There is a house with 3 doors.")
        print("\t \"Red\", \"blue\", \"Yellow\".")
        door = input("Choose the door\n").lower()
        if door == "red":
            print("Game over!!\nHere is fire.")
        elif door == "blue":
            print("Game over!\nHere is wind.")
        elif door == "yellow":
            print("You Won!!\nou")
        else:
            print("Please restart the game and choose correct option!")
    else:
        print("Please restart the game and  choose correct option!")
elif go == "right":
    print("Game over!!\nHere is devil.")
else :
    print("please restart the game and choose correct option!")
    
 