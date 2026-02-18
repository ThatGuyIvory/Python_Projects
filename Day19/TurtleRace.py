from turtle import Turtle, Screen

bob = Turtle()
screen = Screen()
screen.setup(500, 400)
user_bet = screen.textinput("Make your bet!", "Which turtle will win the race? Enter a color: ")

print(user_bet)


screen.exitonclick()
