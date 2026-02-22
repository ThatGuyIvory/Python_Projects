from turtle import Screen
from snake import Snake
import time


screen = Screen()
screen.setup(600, 600)
screen.bgcolor("black")
screen.title("Snake")
screen.tracer(0)

snake = Snake()

screen.listen()
screen.onkey(key="a", fun=snake.left)
screen.onkey(key="d", fun=snake.right)
screen.onkey(key="s", fun=snake.down)
screen.onkey(key="w", fun=snake.up)

game = True
while game:
    screen.update()
    time.sleep(0.1)

    snake.move()

screen.exitonclick()