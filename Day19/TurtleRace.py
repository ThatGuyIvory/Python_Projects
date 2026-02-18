from turtle import Turtle, Screen
import random

race = False
screen = Screen()
screen.setup(width=500, height=400)
screen.bgpic("Day19/racebg.png")
user_bet = screen.textinput("Make your bet!", "Which turtle will win the race? Enter a color: ").lower()

colors = ["red", "cyan", "purple", "blue", "green", "orange"]
turtles = []

for color in colors:
    new_turtle = Turtle()
    new_turtle.color(color)
    new_turtle.penup()
    new_turtle.shape("turtle")
    new_turtle.speed(4)
    turtles.append(new_turtle)

x = -230
y = -100
for i in range(6):    
    turtles[i].goto(x, y)
    y += 40

if user_bet:
    race = True

while race:
    for racer in turtles:
        if racer.xcor() > 230:
            winner = racer.pencolor()
            race = False
            if user_bet == winner:
                print(f"Congratulations! The winner is {user_bet}.")
            else:
                print(f"The winner is {winner}. Better luck next time!")
        distance = random.randint(0, 10)
        racer.forward(distance)

screen.exitonclick()
