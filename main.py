from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Score
import time                            # to import time

screen = Screen()
screen.setup(width = 800, height= 600)
screen.bgcolor("black")
screen.title("Pong Game")
screen.tracer(0)                            # in tracer writing 0 is very imp to show its working

r_paddle = Paddle((360,0))
l_paddle = Paddle((-360,0))
ball = Ball()
score = Score()



screen.listen()
screen.onkey(r_paddle.go_up, "Up")
screen.onkey(r_paddle.go_down, "Down")
screen.onkey(l_paddle.go_up, "w")
screen.onkey(l_paddle.go_down, "s")

game_is_on = True
while game_is_on:
    time.sleep(0.1)                             # to activate time module
    screen.update()
    ball.move()

    # ball collision to up or down
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    # collision with paddle
    if ball.distance(r_paddle) < 50 and ball.xcor() > 360 or ball.distance(l_paddle) < 50 and ball.xcor() > -360:
        ball.bounce_x()             # ball.distance(r_paddle) means distance of ball from paddle
                                    # here ball.xcor means if its positive means it is in right and if its > -360 it is in left

    # reset phase for right paddle
    if ball.xcor() > 380:
        ball.reset_position()
        score.l_point()

    # reset phase for right paddle
    if ball.xcor() < -380:
        ball.reset_position()
        score.r_point()

screen.exitonclick()