from turtle import Turtle, Screen

bob = Turtle()
screen = Screen()

def pen_up():
    bob.penup()
def pen_down():
    bob.pendown()
def move_forwards():
    bob.forward(10)
def move_backwards():
    bob.backward(10)
def left():
    bob.left(5)
def right():
    bob.right(5)
def clear():
    bob.penup()
    bob.home()
    bob.clear()
    bob.pendown()

screen.listen()
screen.onkey(key="q", fun=pen_up)
screen.onkey(key="e", fun=pen_down)
screen.onkeypress(key="w", fun=move_forwards)
screen.onkeypress(key="s", fun=move_backwards)
screen.onkeypress(key="a", fun=left)
screen.onkeypress(key="d", fun=right)
screen.onkey(key="space", fun=clear)

screen.exitonclick()