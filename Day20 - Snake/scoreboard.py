from turtle import Turtle

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.color("white")
        self.hideturtle()
        self.penup()
        self.speed("fastest")
        self.goto(x=0, y=280)
        self.write(arg="Score = 0", move=False, align="center", font=("Arial", 12, "normal"))
        self.score = 0
    
    def score_up(self):
        self.score += 1
        self.clear()
        self.write(arg=f"Score = {self.score}", move=False, align="center", font=("Arial", 12, "normal"))

    def game_over(self):
        self.goto(0, 0)
        self.write(arg="GAME OVER", move=False, align="center", font=("Arial", 12, "normal"))