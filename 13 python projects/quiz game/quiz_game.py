name = input("Enter your name here : ")
print(f" hello, {name}! welcome to my computer quiz !") 


answer = input("do you want to play ? , yes/no").strip().lower()
if answer!= "yes":
    exit()

print("welcome to my quiz!")
score = 0
count = 0
print("Important Notice ! if you want to quit after any question just press (q)")
while True:
    answer = input("what is cpu stand for ? ").strip().lower()

    if answer == "central processing unit":
        print("correct answer!")
        score = score + 1
        count +=1
    elif answer == "q":
        break
    else:
        print("incorrect answer")
        count +=1
        
    answer = input("what is gpu stand for ? ").strip().lower()
    if answer == "graphical processing unit":
        print("correct answer!")
        score = score + 1
        count += 1
    elif answer == "q":
        break
    else: 
        print("incorrect answer !")
        count += 1   
    answer = input("what is RAM stand for ? ").strip().lower()
    if answer.lower() == "random access memory":
        print("correct answer!")
        score = score + 1
        count += 1
    elif answer == "q":
        break
    else: 
        print("incorrect answer !")
        count += 1


    answer = input("what is ROM stand for ? ").strip().lower()
    if answer == "read only memory":
        print("correct answer!")
        score = score + 1
        count += 1
    elif answer == "q":
        break
    else: 
        print("incorrect answer !")
        count += 1
        
    answer = input("what is CID stand for ? ").strip().lower()
    if answer == "criminal investigation department":
        print("correct answer!")
        score = score + 1
        count += 1
    elif answer == "q":
        break
    else: 
        print("incorrect answer !")
        count += 1
        
    answer = input("what is TMU stand for ? ").strip().lower()
    if answer == "teerthanker mahaveer university":
        print("correct answer!")
        score = score + 1
        count += 1
    elif answer == "q":
        break
    else: 
        print("incorrect answer !")
        count += 1 
    answer = input("what is CBSE stand for ? ").strip().lower()
    if answer == "central boards of secondary education ":
        print("correct answer!")
        score = score + 1
        count += 1 
    elif answer == "q":
        break
    else: 
        print("incorrect answer !")
        count += 1
print("you have total score ", score, "out of ", count)
print(f"you get {(score/count) *100 }percentage ")