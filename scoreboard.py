
from turtle import Turtle


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.score = 0
        self.hideturtle()
        self.l_score = 0
        self.r_score = 0
        self.show_scoreboard()


    def show_scoreboard(self):
        self.goto(-100, 190)
        self.write(self.l_score, align="center", font=("courier", 80, "normal"))
        self.goto(100, 190)
        self.write(self.r_score, align="center", font=("courier", 80, "normal"))

    def increase_score(self, winner):
        self.clear()
        if winner == "l":
            self.l_score += 1
        else:
            self.r_score += 1

        self.show_scoreboard()




