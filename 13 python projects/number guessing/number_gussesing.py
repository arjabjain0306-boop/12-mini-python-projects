import random
top_of_range = input("Enter a number that decide range : ")
if top_of_range.isdigit():
    top_of_range = int(top_of_range)
    if top_of_range <= 0:
        print("Type a number greater then zero")
        quit()
else:
    print("Please type a number next time !")
    quit()
random_number = random.randint(0, top_of_range)
guessess = 0
while True: 
    guessess +=1
    your_guess = input("Enter your guess :")
    if your_guess.isdigit():
        your_guess = int(your_guess)
    else:
        print("Guess a number next time ")
        continue
    if your_guess == random_number: 
        print("you got it !")
        break
    else:
        print("Ooops! Not a correct guess!")
        continue
print(f"You guessess it in {guessess} guessess ")
