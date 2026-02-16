import turtle as t
import random

t.colormode(255)
bob = t.Turtle()
bob.shape("arrow")
bob.speed(0)

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return r, g, b

heading = bob.setheading()

for _ in range(360):
    bob.color(random_color())
    
    bob.circle(100)