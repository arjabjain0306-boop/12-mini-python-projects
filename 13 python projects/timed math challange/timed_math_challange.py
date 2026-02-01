import random 
import time 
min_operand = 3
max_operand = 12 
operators = ["+", "-", "*", "/"]
max_questions = int(input("Enter number of question do you want to solve :"))
start = time.time()
correct_answer = 0
wrong_answer = 0
def generate_problem():
    left= random.randint(min_operand, max_operand)
    right= random.randint(min_operand,max_operand)
    operator= random.choice(operators)
    expression=  str(left) + operator + str(right)
    result = eval(expression)
    return  expression , result
for i in range(max_questions):
    expression, result = generate_problem()  

    while True:
        answer = input("problem #" + str(i+1) + " =  " + expression  + " =  :" )
        if float(answer) == result:
            correct_answer+=1
            break    
        else:
            wrong_answer+=1
            break
    
ending = time.time()
difference=round( ending - start,2)


print("you complete ", max_questions , " qyestions in", difference, "seconds")
print("you have total correct answer ", correct_answer , "out of ", max_questions)


if correct_answer/max_questions <= 0.6:
    print("Good work but improve..for next time")
elif correct_answer/max_questions <= 0.8:
    print("Good work!")
elif correct_answer/max_questions ==1:
    print("Excellent work!")
else:
    print("keep trying .. and improve your accuracy !")
