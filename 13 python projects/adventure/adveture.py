name = input("enter your name here : ")
print(f"Hello! {name} welcome to adventure game ")
while True:
    answer = input("You are going to mountain , there is raod come to end now you have to go left and right , where you are going? left?right : ").strip().lower() 
    if answer == "left":
        answer = input("Now you  have two option to go ahead bike or truck, which one you take , bike/truck ? ").strip().lower()
        if answer == "bike":
            print("your bike crashes ,  you die !") 
        elif answer == "truck":
            print("you reached your destination ,you win !")
        else:
            print("Not a suitable option , you lost! ")
            break


    elif answer == "right":
        answer = input("there is another two to way to go ahead by truck or aeroplane ,which one you take , truck/ aeroplane? ").strip().lower()
        if answer == "aeroplane":
            print("your aeroplane got hijacked and you killed by terrorist , you die, you lost!")
        elif answer == "truck":
            print("you reached your destination , you win !")
        else:
            print("Not a suitable option , you lost! ")
            break

    else:
        print("Not a suitable option , you lost! ")
        break
print(f"Thank you for trying! {name}") 




