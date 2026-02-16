import turtle as t
import random

t.colormode(255)
bob = t.Turtle()
bob.shape("arrow")
bob.pensize(8)
bob.speed(10)

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return r, g, b

directions = [0, 90, 180, 270]

for _ in range(300):
    bob.color(random_color())
    bob.setheading(random.choice(directions))
    bob.forward(20)