import turtle 
import time 
import random 

WIDTH, HEIGHT  = 700 , 600
COLORS = ["red", "blue", "green", "yellow", "white","black", "pink", "purple","orangae","brown"]


def get_number_of_racers():
    racers = 0
    while True:
        racers = input("Enter number of racers (1-10): ")
        if racers.isdigit():
            racers = int(racers)
        else:
            print("Racers must be an integer!")
            continue
        if 2 <= racers <=10:
            return racers
        else:
            print("Racers is not in range ! , Plese enter valid number of racers !")
def race(colors):
    turtles = create_turtle(colors)

    while True:
        for racer in turtles:
            distance = random.randrange(1,20)
            racer.forward(distance)

            x, y = racer.pos()
            if y  >= HEIGHT//2 -10:
                return colors[turtles.index(racer)]

def create_turtle(colors):
    turtles = []
    spacing = WIDTH//(len(colors)+1)
    for i ,color in enumerate(colors):
        racer = turtle.Turtle()
        racer.color(color)
        racer.shape("turtle")
        racer.left(90)
        racer.penup()
        racer.setpos(-WIDTH//2 +(i+1)* spacing, -HEIGHT//2 + 20)
        racer.pendown()
        turtles.append(racer)
    return turtles

def init_turtle():
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title("Turtle Racing!")

racers = get_number_of_racers()
init_turtle()

random.shuffle(COLORS)
colors = COLORS[:racers]
winner = race(colors)
print("the winner of the race  =", winner)
time.sleep(50)