import random 
print("Welcome to Rock paper and scissor !") 
user_wins = 0
computer_win = 0 
 
listt = ["rock", "paper","scissor"]
# rock = 0 , paper = 1, scissor = 2
while True: 
    
    user_input = input("enter rock, papaer , scissor or Q to quit :").strip().lower()
    if user_input =="q" :
        break

    if user_input  not in listt:
        continue
    random_number = random.randint(0,2)
    computer_takes = listt[random_number]
    print(computer_takes)
    if user_input == "rock" and computer_takes == "scissor":
        print("you wins")
        user_wins += 1
    elif user_input =="paper" and computer_takes == "rock":
        print("you wins")
        user_wins += 1

    elif user_input =="scissor" and computer_takes == "paper":
        print("you win")
        user_wins += 1

    else:
        print("computer_wins")
        computer_win +=1
print(user_wins)
print(computer_win)


