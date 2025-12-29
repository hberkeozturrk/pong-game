
from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        # self.goto(300, 200)
        self.x_move = 10
        self.y_move = 10
        self.speed_const = 1
        self.move_speed = 0.05

    def move(self, direction = 1):
        new_x = self.xcor() + self.x_move * direction
        new_y = self.ycor() + self.y_move * direction
        self.goto(new_x, new_y)


    def bounce_y(self):
        self.y_move *= -1

    def bounce_x(self):
        self.x_move *= -1
        self.move_speed *= 0.9

    def restart(self):
        self.home()
        self.bounce_x()
        self.move_speed = 0.05

    # def change_speed(self):
    #     self.speed_const += 1
    #     if self.speed_const >= 11:
    #         pass
    #     else:
    #         self.speed(self.speed_const % 10)



