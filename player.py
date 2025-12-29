
from turtle import Turtle

PLAYER_LENGTH = 8

LEFT_PLAYER_POS = [(-700, (i * -20) + PLAYER_LENGTH * 10) for i in range(PLAYER_LENGTH)]
RIGHT_PLAYER_POS = [(700, i * -20 + PLAYER_LENGTH * 10) for i in range(PLAYER_LENGTH)]


class Player(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.color("red")
        self.shapesize(stretch_len=1, stretch_wid=5)
        self.penup()
        self.goto(position)


    def go_up(self):
        new_y = self.ycor() + 20
        self.goto(self.xcor(), new_y)


    def go_down(self):
        new_y = self.ycor() - 20
        self.goto(self.xcor(), new_y)






