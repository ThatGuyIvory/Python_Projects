import turtle as t
import random

t.colormode(255)
bob = t.Turtle()
bob.shape("arrow")
bob.speed(0)
screen = t.Screen()

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return r, g, b

for i in range(0, 360, 5):
    bob.color(random_color())
    bob.setheading(i)
    bob.circle(100)

screen.exitonclick()
