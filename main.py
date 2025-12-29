
import time
from turtle import Screen
from player import Player
from ball import Ball
from scoreboard import Scoreboard

# screen adjust
screen = Screen()
screen.bgcolor("black")
screen.title("Pong Game")
screen.tracer(0)
screen.setup(width=800, height=600)

player1 = Player((-350, 30))
player2 = Player((350, 30))

ball = Ball()

scoreboard = Scoreboard()


screen.listen()

screen.onkey(player1.go_up, "w")
screen.onkey(player1.go_down, "s")

screen.onkey(player2.go_up, "Up")
screen.onkey(player2.go_down, "Down")


game_on = True
while game_on:
    screen.update()
    time.sleep(ball.move_speed)
    ball.move()


    # detect wall collision
    if (ball.ycor() > 280) or (ball.ycor() < -280):
        # needs to bounce
        ball.bounce_y()

    # detect collision with the paddles
    if (ball.distance(player2) < 50 and ball.xcor() > 330) or (ball.distance(player1) < 50 and ball.xcor() < -330):
        # needs to bounce back from the paddle
        ball.bounce_x()


    # detect the bounds (first player gets a point)
    if ball.xcor() > 450:
        # restart the ball
        ball.restart()
        scoreboard.increase_score("l")

    if ball.xcor() < -450:
        # restart the ball and give a new point
        ball.restart()
        scoreboard.increase_score("r")














screen.exitonclick()










