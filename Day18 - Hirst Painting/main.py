from color_palette import color_palette
import turtle as t
import random

t.colormode(255)
bob = t.Turtle()
screen = t.Screen()
bob.penup()
bob.teleport(-200, -200)

y = -200

for _ in range(10):
    x = -200
    for _ in range(10):
        color = random.choice(color_palette)
        bob.teleport(x, y)
        bob.dot(20, color)
        x += 50
    bob.teleport(x, y)
    y += 50
bob.hideturtle()
screen.exitonclick()
