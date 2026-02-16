from turtle import Turtle, Screen
import random

bob = Turtle()
screen = Screen()
bob.shape("turtle")
bob.color("red")

colors = ["pale green", "light green", "spring green", "lime green", "green", "forest green"]

def draw_shape(num_sides):
    for _ in range(num_sides):
        angle = 360 / num_sides
        bob.forward(100)
        bob.right(angle)


for shape_side_n in range(3, 11):
    bob.color(random.choice(colors))
    draw_shape(shape_side_n)

screen.exitonclick()
